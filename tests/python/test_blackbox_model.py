"""Black box testing perilaku classifier pada citra nyata.

Model diperlakukan sebagai kotak hitam. Test hanya mengamati output
probabilitas dan label untuk 14 citra spesies. Dataset ini adalah foto stok,
bukan camera trap, sehingga metrik dipakai sebagai penjaga regresi dan bahan
analisis domain, bukan target akurasi produksi.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import torch
import torch.nn as nn
from PIL import Image
from torchvision import models, transforms

pytestmark = pytest.mark.blackbox

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CHECKPOINT_PATH = (
    PROJECT_ROOT / "scripts" / "detection_api" / "models" / "best_model.pth"
)
IMAGE_DIR = PROJECT_ROOT / "public" / "images" / "species"

UNKNOWN_LABEL = "tidak_teridentifikasi"
UNKNOWN_THRESHOLD = 0.5
ACCURACY_BASELINE = 0.30
UNKNOWN_RATE_MAX = 0.50

SPECIES_IMAGES = {
    "argusianus_argus": "kuau-raja.jpg",
    "capricornis_sumatraensis": "kambing-hutan-sumatra.jpg",
    "elephas_maximus": "gajah-sumatra.png",
    "helarctos_malayanus": "beruang-madu.jpg",
    "hystrix_brachyura": "landak-raya.jpg",
    "macaca_fascicularis": "monyet-ekor-panjang.jpg",
    "macaca_nemestrina": "beruk.jpg",
    "martes_flavigula": "musang-leher-kuning.jpg",
    "muntiacus_muntjak": "kijang-muntjak.jpg",
    "paguma_larvata": "musang-akar.jpg",
    "panthera_tigris": "harimau-sumatra.png",
    "rusa_unicolor": "rusa-sambar.jpg",
    "sus_scrofa": "babi-hutan.jpg",
    "tapirus_indicus": "tapir-asia.png",
}


@pytest.fixture(scope="module")
def model_bundle():
    if not CHECKPOINT_PATH.exists():
        pytest.skip(f"Checkpoint tidak tersedia: {CHECKPOINT_PATH}")

    checkpoint = torch.load(CHECKPOINT_PATH, map_location="cpu")
    class_names = checkpoint["class_names"]

    model = models.resnet50(weights=None)
    model.fc = nn.Linear(model.fc.in_features, len(class_names))
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()

    transform = transforms.Compose(
        [
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225],
            ),
        ]
    )

    return model, class_names, transform


def _probabilities(bundle, image_path: Path) -> torch.Tensor:
    model, _, transform = bundle
    image = Image.open(image_path).convert("RGB")
    tensor = transform(image).unsqueeze(0)

    with torch.no_grad():
        logits = model(tensor)
        return torch.softmax(logits, dim=1)[0]


def _prediction(bundle, image_path: Path) -> dict:
    _, class_names, _ = bundle
    probabilities = _probabilities(bundle, image_path)
    confidence, index = torch.max(probabilities, dim=0)
    raw_label = class_names[index.item()]
    confidence_value = confidence.item()

    label = (
        raw_label
        if confidence_value >= UNKNOWN_THRESHOLD
        else UNKNOWN_LABEL
    )

    return {
        "raw_label": raw_label,
        "label": label,
        "confidence": confidence_value,
        "probabilities": probabilities,
    }


@pytest.fixture(scope="module")
def results(model_bundle):
    rows = []
    for true_label, filename in SPECIES_IMAGES.items():
        prediction = _prediction(model_bundle, IMAGE_DIR / filename)
        rows.append(
            {
                "true_label": true_label,
                "filename": filename,
                "predicted_label": prediction["label"],
                "raw_label": prediction["raw_label"],
                "confidence": prediction["confidence"],
                "correct": prediction["label"] == true_label,
            }
        )
    return rows


def test_dataset_mapping_covers_every_class(model_bundle):
    _, class_names, _ = model_bundle

    assert set(SPECIES_IMAGES.keys()) == set(class_names)
    missing = [
        filename
        for filename in SPECIES_IMAGES.values()
        if not (IMAGE_DIR / filename).exists()
    ]
    assert missing == []


@pytest.mark.parametrize(
    "true_label,filename",
    list(SPECIES_IMAGES.items()),
    ids=list(SPECIES_IMAGES.keys()),
)
def test_probabilities_form_valid_distribution(model_bundle, true_label, filename):
    probabilities = _probabilities(model_bundle, IMAGE_DIR / filename)
    _, class_names, _ = model_bundle

    assert probabilities.shape == (len(class_names),)
    assert torch.isfinite(probabilities).all()
    assert (probabilities >= 0).all()
    assert probabilities.sum().item() == pytest.approx(1.0, abs=1e-5)


def test_prediction_is_deterministic(model_bundle):
    first = _prediction(model_bundle, IMAGE_DIR / "harimau-sumatra.png")
    second = _prediction(model_bundle, IMAGE_DIR / "harimau-sumatra.png")

    assert first["label"] == second["label"]
    assert first["confidence"] == pytest.approx(second["confidence"], abs=1e-6)


def test_top1_accuracy_meets_regression_baseline(results):
    correct = sum(row["correct"] for row in results)
    accuracy = correct / len(results)

    assert len(results) == 14
    assert accuracy >= ACCURACY_BASELINE, (
        f"Accuracy {accuracy:.4f} ({correct}/14) di bawah baseline "
        f"{ACCURACY_BASELINE:.2f}"
    )


def test_unknown_rate_is_within_baseline(results):
    unknown = sum(row["predicted_label"] == UNKNOWN_LABEL for row in results)
    unknown_rate = unknown / len(results)

    assert unknown_rate <= UNKNOWN_RATE_MAX, (
        f"Unknown rate {unknown_rate:.4f} ({unknown}/14) di atas batas "
        f"{UNKNOWN_RATE_MAX:.2f}"
    )


def test_predictions_are_known_labels_or_unknown(model_bundle, results):
    _, class_names, _ = model_bundle
    allowed = set(class_names) | {UNKNOWN_LABEL}

    assert all(row["predicted_label"] in allowed for row in results)


def test_production_threshold_is_applied(model_bundle, results):
    _, class_names, _ = model_bundle
    allowed = set(class_names)

    for row in results:
        if row["confidence"] < UNKNOWN_THRESHOLD:
            assert row["predicted_label"] == UNKNOWN_LABEL
        else:
            assert row["predicted_label"] in allowed
            assert row["predicted_label"] == row["raw_label"]


def test_mean_confidence_is_above_half(results):
    mean_confidence = sum(row["confidence"] for row in results) / len(results)

    assert mean_confidence > 0.5


def test_correct_predictions_are_stable(model_bundle):
    """Subset yang benar pada baseline tidak boleh berubah tanpa sengaja."""
    stable_cases = {
        "harimau-sumatra.png": "panthera_tigris",
        "beruk.jpg": "macaca_nemestrina",
        "kambing-hutan-sumatra.jpg": "capricornis_sumatraensis",
        "kuau-raja.jpg": "argusianus_argus",
        "landak-raya.jpg": "hystrix_brachyura",
    }

    for filename, expected in stable_cases.items():
        prediction = _prediction(model_bundle, IMAGE_DIR / filename)
        assert prediction["label"] == expected, filename
