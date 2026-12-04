"""Validasi artefak model deteksi dan klasifikasi.

Test ini memuat checkpoint asli `scripts/detection_api/models/best_model.pth`
dan memastikan arsitektur ResNet-50, daftar kelas, serta konfigurasi
preprocessing sesuai dengan kode inference. Ditandai `integration` karena
membaca file bobot 90 MB dan menjalankan satu forward pass.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import torch
import torch.nn as nn
from PIL import Image
from torchvision import models, transforms

pytestmark = pytest.mark.integration

CHECKPOINT_PATH = (
    Path(__file__).resolve().parents[2]
    / "scripts"
    / "detection_api"
    / "models"
    / "best_model.pth"
)


@pytest.fixture(scope="module")
def checkpoint():
    if not CHECKPOINT_PATH.exists():
        pytest.skip(f"Checkpoint model tidak tersedia: {CHECKPOINT_PATH}")

    return torch.load(CHECKPOINT_PATH, map_location="cpu")


@pytest.fixture(scope="module")
def classifier(checkpoint):
    model = models.resnet50(weights=None)
    model.fc = nn.Linear(model.fc.in_features, len(checkpoint["class_names"]))
    model.load_state_dict(checkpoint["model_state_dict"], strict=True)
    model.eval()
    return model


def test_checkpoint_has_required_keys(checkpoint):
    assert "class_names" in checkpoint
    assert "model_state_dict" in checkpoint
    assert isinstance(checkpoint["class_names"], list)
    assert len(checkpoint["class_names"]) > 0


def test_checkpoint_contains_fourteen_unique_class_names(checkpoint):
    class_names = checkpoint["class_names"]

    assert len(class_names) == 14
    assert len(set(class_names)) == 14
    assert all(isinstance(name, str) and name.strip() for name in class_names)
    assert all("_" in name for name in class_names)


def test_checkpoint_records_validation_accuracy(checkpoint):
    assert "val_acc" in checkpoint
    assert 0.0 <= float(checkpoint["val_acc"]) <= 1.0


def test_state_dict_matches_resnet50_architecture(checkpoint, classifier):
    state_dict = checkpoint["model_state_dict"]

    assert len(state_dict) == 320
    assert all(not key.startswith("module.") for key in state_dict)
    assert classifier.fc.in_features == 2048
    assert classifier.fc.out_features == len(checkpoint["class_names"])
    assert isinstance(classifier.fc, nn.Linear)


def test_forward_pass_outputs_one_logit_per_class(checkpoint, classifier):
    tensor = torch.randn(1, 3, 224, 224)

    with torch.no_grad():
        logits = classifier(tensor)
        probabilities = torch.softmax(logits, dim=1)

    assert logits.shape == (1, len(checkpoint["class_names"]))
    assert torch.isfinite(logits).all()
    assert torch.isfinite(probabilities).all()
    assert probabilities.sum().item() == pytest.approx(1.0, abs=1e-5)


def test_classifier_is_in_eval_mode(classifier):
    assert classifier.training is False
    assert all(module.training is False for module in classifier.modules())


def test_preprocessing_produces_expected_tensor(detection_api):
    tensor = detection_api.classify_transform(Image.new("RGB", (300, 400)))

    assert tensor.shape == (3, 224, 224)
    assert tensor.dtype == torch.float32


def test_preprocessing_uses_imagenet_normalization(detection_api):
    steps = detection_api.classify_transform.transforms
    normalize = [step for step in steps if isinstance(step, transforms.Normalize)]

    assert len(normalize) == 1
    assert tuple(normalize[0].mean) == (0.485, 0.456, 0.406)
    assert tuple(normalize[0].std) == (0.229, 0.224, 0.225)


def test_inference_constants_match_artifact(detection_api):
    assert detection_api.CLASSIFIER_INPUT_SIZE == 224
    assert detection_api.UNKNOWN_CONFIDENCE_THRESHOLD == 0.5
    assert detection_api.DETECTION_CONFIDENCE_THRESHOLD == 0.1
    assert detection_api.DETECTION_VERSION == "MDV6-yolov9-e"
    assert isinstance(detection_api.class_names, list)
    assert detection_api.class_names
