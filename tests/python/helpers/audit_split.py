"""Audit independensi split dataset camera trap.

Script ini membaca CSV split dan folder dataset, lalu melaporkan tumpang tindih
site, location, dan location+date antara train dan test. Hasilnya dipakai untuk
menilai apakah metrik test dapat diklaim sebagai generalisasi ke lokasi baru.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


def local_image_ids(split_root: Path) -> set[str]:
    ids = set()
    for path in split_root.rglob("*"):
        if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS:
            ids.add(path.name.split("_", 1)[0])
    return ids


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def exact_duplicate_audit(dataset_root: Path) -> dict:
    by_size = defaultdict(list)
    for split in ["train", "val", "test"]:
        for path in (dataset_root / split).rglob("*"):
            if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS:
                by_size[path.stat().st_size].append((split, path))

    candidates = [
        records
        for records in by_size.values()
        if len({split for split, _ in records}) > 1
    ]
    by_hash = defaultdict(list)
    for records in candidates:
        for split, path in records:
            by_hash[file_sha256(path)].append((split, path))

    duplicate_groups = [
        (digest, records)
        for digest, records in by_hash.items()
        if len({split for split, _ in records}) > 1
    ]
    conflicting_label_groups = [
        (digest, records)
        for digest, records in duplicate_groups
        if len({path.parent.name for _, path in records}) > 1
    ]
    test_duplicated_in_train = 0
    test_duplicated_in_train_conflicting_label = 0
    test_duplicates = []
    examples = []
    for digest, records in duplicate_groups:
        splits = {split for split, _ in records}
        if "train" in splits:
            test_duplicated_in_train += sum(
                split == "test" for split, _ in records
            )
            train_labels = {
                path.parent.name for split, path in records if split == "train"
            }
            test_duplicated_in_train_conflicting_label += sum(
                split == "test" and path.parent.name not in train_labels
                for split, path in records
            )
            for split, path in records:
                if split == "test":
                    test_duplicates.append(
                        {
                            "sha256": digest,
                            "path": str(path.relative_to(dataset_root)),
                            "test_class": path.parent.name,
                            "train_classes": sorted(train_labels),
                            "conflicting_label": (
                                path.parent.name not in train_labels
                            ),
                        }
                    )
        if len(examples) < 10:
            examples.append(
                {
                    "sha256": digest,
                    "files": [
                        {
                            "split": split,
                            "class_name": path.parent.name,
                            "path": str(path.relative_to(dataset_root)),
                        }
                        for split, path in records
                    ],
                }
            )

    return {
        "candidate_same_size_groups": len(candidates),
        "candidate_files_hashed": sum(len(records) for records in candidates),
        "duplicate_hash_groups_across_splits": len(duplicate_groups),
        "duplicate_files_across_splits": sum(
            len(records) for _, records in duplicate_groups
        ),
        "conflicting_label_hash_groups": len(conflicting_label_groups),
        "conflicting_label_files": sum(
            len(records) for _, records in conflicting_label_groups
        ),
        "test_files_duplicated_in_train": test_duplicated_in_train,
        "test_files_duplicated_in_train_conflicting_label": (
            test_duplicated_in_train_conflicting_label
        ),
        "test_duplicates_in_train": test_duplicates,
        "examples": examples,
    }


def wilson_interval(successes: int, total: int, z: float = 1.96):
    if total == 0:
        return [None, None]
    proportion = successes / total
    denominator = 1 + z * z / total
    centre = (proportion + z * z / (2 * total)) / denominator
    margin = (
        z
        * math.sqrt(
            proportion * (1 - proportion) / total
            + z * z / (4 * total * total)
        )
        / denominator
    )
    return [max(0.0, centre - margin), min(1.0, centre + margin)]


def prediction_subset_audit(
    predictions_path: Path, rows, duplicate_summary: dict
) -> dict | None:
    if not predictions_path.is_file():
        return None

    train_locations = {
        row["location"] for row in rows if row["split"] == "train"
    }
    test_metadata = {
        row["image_id"]: row for row in rows if row["split"] == "test"
    }
    with predictions_path.open(encoding="utf-8") as handle:
        predictions = list(csv.DictReader(handle))

    subsets = {"unseen_location": [], "seen_location": []}
    for prediction in predictions:
        image_id = Path(prediction["path"]).name.split("_", 1)[0]
        metadata = test_metadata.get(image_id)
        if metadata is None:
            continue
        key = (
            "seen_location"
            if metadata["location"] in train_locations
            else "unseen_location"
        )
        subsets[key].append(prediction)

    def summarize(subset, include_errors=False):
        total = len(subset)
        correct = sum(row["correct"] == "True" for row in subset)
        unknown = sum(row["unknown"] == "True" for row in subset)
        covered = total - unknown
        covered_correct = sum(
            row["correct"] == "True" and row["unknown"] != "True"
            for row in subset
        )
        result = {
            "samples": total,
            "classes_present": len({row["true_label"] for row in subset}),
            "class_counts": dict(
                sorted(Counter(row["true_label"] for row in subset).items())
            ),
            "correct": correct,
            "accuracy": correct / total if total else None,
            "accuracy_wilson_95": wilson_interval(correct, total),
            "unknown": unknown,
            "unknown_rate": unknown / total if total else None,
            "coverage": covered / total if total else None,
            "selective_accuracy": (
                covered_correct / covered if covered else None
            ),
        }
        if include_errors:
            result["errors"] = [
                {
                    "file": Path(row["path"]).name,
                    "true_label": row["true_label"],
                    "raw_label": row["raw_label"],
                    "predicted_label": row["predicted_label"],
                    "confidence": float(row["confidence"]),
                }
                for row in subset
                if row["correct"] != "True"
            ]
        return result

    result = {
        key: summarize(subset, include_errors=(key == "unseen_location"))
        for key, subset in subsets.items()
    }

    duplicate_details = {
        Path(item["path"]).name: item
        for item in duplicate_summary["test_duplicates_in_train"]
    }
    duplicate_predictions = [
        row
        for row in predictions
        if Path(row["path"]).name in duplicate_details
    ]
    conflicting_predictions = [
        row
        for row in duplicate_predictions
        if duplicate_details[Path(row["path"]).name]["conflicting_label"]
    ]
    conflicting_names = {Path(row["path"]).name for row in conflicting_predictions}
    same_label_predictions = [
        row
        for row in duplicate_predictions
        if Path(row["path"]).name not in conflicting_names
    ]
    duplicate_names = {Path(row["path"]).name for row in duplicate_predictions}
    nonduplicate_predictions = [
        row for row in predictions if Path(row["path"]).name not in duplicate_names
    ]
    result["exact_duplicate_impact"] = {
        "all_test": summarize(predictions),
        "duplicated_in_train": summarize(duplicate_predictions),
        "same_label_duplicates": summarize(same_label_predictions),
        "conflicting_label_duplicates": summarize(conflicting_predictions),
        "not_duplicated_in_train": summarize(nonduplicate_predictions),
    }
    return result


def audit(args):
    split_csv = Path(args.split_csv).resolve()
    dataset_root = Path(args.dataset_root).resolve()

    with split_csv.open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    by_split = defaultdict(list)
    for row in rows:
        by_split[row["split"]].append(row)

    summary = {
        "split_csv": str(split_csv),
        "dataset_root": str(dataset_root),
        "csv_rows": {split: len(items) for split, items in by_split.items()},
        "local_images": {},
        "sites": {},
        "locations": {},
        "location_date": {},
        "test_provenance": {},
        "duplicate_file_names_across_splits": 0,
        "exact_content_duplicates": {},
        "class_counts_csv": {},
        "class_counts_local": {},
    }

    for split in ["train", "val", "test"]:
        split_root = dataset_root / split
        ids = local_image_ids(split_root)
        summary["local_images"][split] = len(ids)
        missing = [
            row["image_id"]
            for row in by_split[split]
            if row["image_id"] not in ids
        ]
        summary.setdefault("missing_from_local", {})[split] = {
            "count": len(missing),
            "examples": missing[:10],
        }

        classes = Counter(row["species"] for row in by_split[split])
        summary["class_counts_csv"][split] = dict(sorted(classes.items()))
        local_classes = Counter()
        for class_dir in split_root.iterdir():
            if class_dir.is_dir():
                local_classes[class_dir.name] = sum(
                    1
                    for path in class_dir.rglob("*")
                    if path.is_file()
                    and path.suffix.lower() in IMAGE_EXTENSIONS
                )
        summary["class_counts_local"][split] = dict(
            sorted(local_classes.items())
        )

        summary["sites"][split] = sorted(
            {row["site_code"] for row in by_split[split]}
        )
        summary["locations"][split] = len(
            {row["location"] for row in by_split[split]}
        )
        summary["location_date"][split] = len(
            {
                (row["site_code"], row["location"], row["datetime"][:10])
                for row in by_split[split]
            }
        )

    train_sites = set(summary["sites"]["train"])
    test_sites = set(summary["sites"]["test"])
    train_locations = {row["location"] for row in by_split["train"]}
    test_locations = {row["location"] for row in by_split["test"]}
    train_location_dates = {
        (row["site_code"], row["location"], row["datetime"][:10])
        for row in by_split["train"]
    }
    test_rows = by_split["test"]
    test_location_date_overlap_rows = sum(
        1
        for row in test_rows
        if (row["site_code"], row["location"], row["datetime"][:10])
        in train_location_dates
    )
    unseen_location_rows = [
        row for row in test_rows if row["location"] not in train_locations
    ]

    summary["test_provenance"] = {
        "site_overlap": len(test_sites & train_sites),
        "test_sites": len(test_sites),
        "test_only_sites": sorted(test_sites - train_sites),
        "location_overlap": len(test_locations & train_locations),
        "test_locations": len(test_locations),
        "test_only_locations": len(test_locations - train_locations),
        "test_rows_sharing_location_date_with_train": test_location_date_overlap_rows,
        "test_rows": len(test_rows),
        "test_rows_sharing_location_date_pct": (
            round(100.0 * test_location_date_overlap_rows / len(test_rows), 2)
            if test_rows
            else 0.0
        ),
        "test_rows_unseen_location": len(unseen_location_rows),
        "test_rows_unseen_location_pct": (
            round(100.0 * len(unseen_location_rows) / len(test_rows), 2)
            if test_rows
            else 0.0
        ),
        "unseen_location_class_counts": dict(
            sorted(Counter(row["species"] for row in unseen_location_rows).items())
        ),
    }

    file_name_splits = defaultdict(set)
    for row in rows:
        file_name_splits[row["file_name"]].add(row["split"])
    summary["duplicate_file_names_across_splits"] = sum(
        1 for splits in file_name_splits.values() if len(splits) > 1
    )
    summary["exact_content_duplicates"] = exact_duplicate_audit(dataset_root)

    prediction_audit = prediction_subset_audit(
        Path(args.predictions).resolve(),
        rows,
        summary["exact_content_duplicates"],
    )
    if prediction_audit is not None:
        summary["prediction_subsets"] = prediction_audit

    output_path = Path(args.output).resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    print(json.dumps(summary["test_provenance"], indent=2, ensure_ascii=False))
    print(f"Audit: {output_path}")


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--split-csv",
        default=r"D:\kuliah\semester 5\Capstone\dataset\wcs_species_split.csv",
    )
    parser.add_argument(
        "--dataset-root",
        default=r"D:\kuliah\semester 5\Capstone\dataset\dataset_images",
    )
    parser.add_argument(
        "--output",
        default=r"D:\kuliah\semester 5\Capstone\system\SIMAKSI\docs\assets\dataset-eval\split_audit.json",
    )
    parser.add_argument(
        "--predictions",
        default=r"D:\kuliah\semester 5\Capstone\system\SIMAKSI\docs\assets\dataset-eval\predictions.csv",
    )
    return parser.parse_args()


if __name__ == "__main__":
    audit(parse_args())
