"""Black box regression test untuk evaluasi dataset test WCS.

Test ini tidak menjalankan inference. Ia membaca artefak yang dihasilkan oleh
`tests/python/helpers/evaluate_dataset_split.py`, sehingga suite tetap cepat dan
hasil evaluasi dapat diaudit dari file JSON/CSV.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

import pytest

pytestmark = [pytest.mark.blackbox, pytest.mark.dataset]

PROJECT_ROOT = Path(__file__).resolve().parents[2]
EVAL_DIR = PROJECT_ROOT / "docs" / "assets" / "dataset-eval"
TEST_METRICS_PATH = EVAL_DIR / "metrics.json"
VAL_METRICS_PATH = EVAL_DIR / "val" / "metrics.json"
PREDICTIONS_PATH = EVAL_DIR / "predictions.csv"
SPLIT_AUDIT_PATH = EVAL_DIR / "split_audit.json"

EXPECTED_CLASS_COUNTS = {
    "argusianus_argus": 351,
    "capricornis_sumatraensis": 90,
    "elephas_maximus": 48,
    "helarctos_malayanus": 79,
    "hystrix_brachyura": 199,
    "macaca_fascicularis": 110,
    "macaca_nemestrina": 545,
    "martes_flavigula": 45,
    "muntiacus_muntjak": 509,
    "paguma_larvata": 36,
    "panthera_tigris": 45,
    "rusa_unicolor": 63,
    "sus_scrofa": 183,
    "tapirus_indicus": 44,
}


def _load(path: Path) -> dict:
    if not path.exists():
        pytest.skip(f"Artefak evaluasi belum tersedia: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def test_metrics():
    return _load(TEST_METRICS_PATH)


@pytest.fixture(scope="module")
def val_metrics():
    return _load(VAL_METRICS_PATH)


@pytest.fixture(scope="module")
def split_audit():
    return _load(SPLIT_AUDIT_PATH)


def test_metrics_artifact_is_complete(test_metrics):
    dataset = test_metrics["dataset"]
    model = test_metrics["model"]

    assert dataset["split"] == "test"
    assert dataset["samples"] == 2347
    assert dataset["load_errors"] == []
    assert len(test_metrics["class_names"]) == 14
    assert len(model["checkpoint_sha256"]) == 64
    assert model["device"] in {"cpu", "cuda"}


def test_test_set_class_support_matches_dataset(test_metrics):
    assert test_metrics["dataset"]["class_counts"] == EXPECTED_CLASS_COUNTS
    assert sum(EXPECTED_CLASS_COUNTS.values()) == 2347


def test_accuracy_meets_regression_baseline(test_metrics):
    overall = test_metrics["overall"]
    lower_bound = overall["accuracy_wilson_95"][0]

    assert overall["accuracy"] >= 0.85
    assert lower_bound >= 0.84


def test_macro_and_weighted_f1(test_metrics):
    overall = test_metrics["overall"]

    assert overall["macro_f1"] >= 0.80
    assert overall["weighted_f1"] >= 0.85
    assert overall["macro_f1_bootstrap_95"][0] >= 0.79


def test_top3_and_threshold_behavior(test_metrics):
    overall = test_metrics["overall"]

    assert overall["top3_accuracy"] >= 0.95
    assert overall["unknown_rate"] <= 0.15
    assert overall["selective_accuracy"] >= 0.90
    assert overall["selective_accuracy"] > overall["accuracy_at_threshold"]


def test_calibration_and_high_confidence_errors(test_metrics):
    overall = test_metrics["overall"]

    assert overall["expected_calibration_error_10bin"] <= 0.05
    assert overall["high_confidence_error_count"] <= 100


def test_confusion_matrix_is_consistent(test_metrics):
    matrix = test_metrics["confusion_matrix"]
    class_counts = test_metrics["dataset"]["class_counts"]
    overall = test_metrics["overall"]

    assert len(matrix) == 14
    assert all(len(row) == 14 for row in matrix)
    assert [sum(row) for row in matrix] == list(class_counts.values())
    assert sum(sum(row) for row in matrix) == 2347

    diagonal = sum(matrix[index][index] for index in range(14))
    assert diagonal == round(overall["accuracy"] * 2347)


def test_per_class_metrics_cover_every_class(test_metrics):
    per_class = test_metrics["per_class"]

    assert set(per_class) == set(EXPECTED_CLASS_COUNTS)
    for class_name, row in per_class.items():
        assert row["support"] == EXPECTED_CLASS_COUNTS[class_name]
        assert 0.0 <= row["precision"] <= 1.0
        assert 0.0 <= row["recall"] <= 1.0
        assert 0.0 <= row["f1"] <= 1.0
        assert len(row["recall_ci95"]) == 2


def test_predictions_artifact_matches_metrics(test_metrics):
    if not PREDICTIONS_PATH.exists():
        pytest.skip(f"Artefak prediksi belum tersedia: {PREDICTIONS_PATH}")

    with PREDICTIONS_PATH.open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    assert len(rows) == 2347
    correct = sum(row["correct"] == "True" for row in rows)
    assert correct == round(test_metrics["overall"]["accuracy"] * 2347)
    assert all(row["true_label"] in EXPECTED_CLASS_COUNTS for row in rows)


def test_validation_matches_checkpoint_metadata(test_metrics, val_metrics):
    metadata_accuracy = test_metrics["model"]["checkpoint_metadata"]["val_acc"]

    assert val_metrics["overall"]["accuracy"] == pytest.approx(
        metadata_accuracy, abs=1e-6
    )


def test_validation_and_test_accuracy_gap_is_small(test_metrics, val_metrics):
    gap = (
        test_metrics["overall"]["accuracy"]
        - val_metrics["overall"]["accuracy"]
    )

    assert abs(gap) <= 0.03


def test_split_audit_records_location_overlap(split_audit):
    provenance = split_audit["test_provenance"]

    assert provenance["site_overlap"] == provenance["test_sites"] == 5
    assert provenance["location_overlap"] == 534
    assert provenance["test_locations"] == 554
    assert provenance["test_rows_sharing_location_date_with_train"] == 1812
    assert provenance["test_rows"] == 2354


def test_split_audit_records_exact_duplicates(split_audit):
    duplicates = split_audit["exact_content_duplicates"]

    assert duplicates["duplicate_hash_groups_across_splits"] == 41
    assert duplicates["duplicate_files_across_splits"] == 89
    assert duplicates["conflicting_label_hash_groups"] == 25
    assert duplicates["test_files_duplicated_in_train"] == 18
    assert duplicates["test_files_duplicated_in_train_conflicting_label"] == 10


def test_unseen_location_subset_is_documented_as_exploratory(split_audit):
    subset = split_audit["prediction_subsets"]["unseen_location"]

    assert subset["samples"] == 22
    assert subset["classes_present"] == 9
    assert subset["correct"] == 18
    assert subset["accuracy"] == pytest.approx(18 / 22)
    assert subset["accuracy_wilson_95"][0] < 0.70
    assert subset["accuracy_wilson_95"][1] > 0.90
