"""Shared fixtures for white box tests of the Python ML pipeline.

Heavy runtime dependencies (MegaDetector weights, Earth Engine credentials)
are stubbed so the tests only exercise the control flow of the project code.
"""

from __future__ import annotations

import importlib.util
import sys
import types
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = PROJECT_ROOT / "scripts"


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Tidak bisa memuat modul dari {path}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _install_pytorchwildlife_stub() -> None:
    """Replace PytorchWildlife with a stub so no detector weights are downloaded."""
    if "PytorchWildlife" in sys.modules:
        return

    package = types.ModuleType("PytorchWildlife")
    models = types.ModuleType("PytorchWildlife.models")
    detection = types.ModuleType("PytorchWildlife.models.detection")
    detection.MegaDetectorV6 = MagicMock(name="MegaDetectorV6")

    models.detection = detection
    package.models = models
    sys.modules["PytorchWildlife"] = package
    sys.modules["PytorchWildlife.models"] = models
    sys.modules["PytorchWildlife.models.detection"] = detection


@pytest.fixture(scope="session")
def detection_api():
    """Import scripts/detection_api/api.py without loading the 94 MB checkpoint."""
    _install_pytorchwildlife_stub()

    fake_model = MagicMock(name="resnet50")
    fake_model.fc.in_features = 2048
    fake_model.to.return_value = fake_model

    checkpoint = {
        "class_names": ["elephas_maximus", "panthera_tigris"],
        "model_state_dict": {},
    }

    with (
        patch("torch.load", return_value=checkpoint),
        patch("torchvision.models.resnet50", return_value=fake_model),
        patch("os.path.exists", return_value=True),
    ):
        module = _load_module(
            "simaksi_detection_api",
            SCRIPTS_DIR / "detection_api" / "api.py",
        )

    module.classifier = fake_model
    return module


@pytest.fixture(scope="session")
def gee_service():
    return _load_module(
        "simaksi_gee_service",
        SCRIPTS_DIR / "gee_service" / "main.py",
    )


@pytest.fixture(scope="session")
def classify_habitat():
    return _load_module(
        "simaksi_classify_habitat",
        SCRIPTS_DIR / "classify_habitat.py",
    )


@pytest.fixture(scope="session")
def cluster_conflicts():
    return _load_module(
        "simaksi_cluster_conflicts",
        SCRIPTS_DIR / "cluster_conflicts.py",
    )
