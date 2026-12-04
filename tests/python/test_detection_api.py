"""White box tests for scripts/detection_api/api.py.

Functions under test:
- classify_crop: confidence threshold branch.
- run_pipeline: empty detections, class filter, confidence filter, bbox mapping.
- predict: content type validation, image decoding, temp file lifecycle.
- root: service metadata.
"""

from __future__ import annotations

import importlib.util
import io
import os
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
import torch
from fastapi.testclient import TestClient
from PIL import Image


def _png_bytes() -> bytes:
    buffer = io.BytesIO()
    Image.new("RGB", (16, 16), "white").save(buffer, format="PNG")
    return buffer.getvalue()


def _set_classifier(module, monkeypatch, logits, class_names=None):
    if class_names is not None:
        monkeypatch.setattr(module, "class_names", class_names)

    classifier = MagicMock(name="classifier")
    classifier.return_value = torch.tensor(logits)
    monkeypatch.setattr(module, "classifier", classifier)
    monkeypatch.setattr(module, "classify_transform", lambda image: torch.zeros(3, 224, 224))
    monkeypatch.setattr(module, "device", torch.device("cpu"))
    return classifier


def _detections(xyxy, class_ids, confidences) -> SimpleNamespace:
    return SimpleNamespace(
        xyxy=xyxy,
        class_id=class_ids,
        confidence=confidences,
    )


def _set_detector(module, detections):
    detector = MagicMock(name="detection_model")
    detector.single_image_detection.return_value = {"detections": detections}
    module.detection_model = detector
    return detector


# ---------------------------------------------------------------------------
# classify_crop
# ---------------------------------------------------------------------------


def test_classify_crop_returns_class_when_confidence_above_threshold(
    detection_api, monkeypatch
):
    _set_classifier(detection_api, monkeypatch, [[0.0, 10.0]], ["kelas_a", "kelas_b"])

    label, confidence = detection_api.classify_crop(Image.new("RGB", (32, 32)))

    assert label == "kelas_b"
    assert confidence > 0.99


def test_classify_crop_returns_unknown_when_confidence_below_threshold(
    detection_api, monkeypatch
):
    _set_classifier(
        detection_api,
        monkeypatch,
        [[0.0, 0.0, 0.0]],
        ["kelas_a", "kelas_b", "kelas_c"],
    )

    label, confidence = detection_api.classify_crop(Image.new("RGB", (32, 32)))

    assert label == "tidak_teridentifikasi"
    assert confidence == pytest.approx(1 / 3, abs=1e-6)


def test_classify_crop_exact_threshold_is_not_treated_as_unknown(
    detection_api, monkeypatch
):
    _set_classifier(detection_api, monkeypatch, [[0.0, 0.0]], ["kelas_a", "kelas_b"])

    label, confidence = detection_api.classify_crop(Image.new("RGB", (32, 32)))

    assert confidence == pytest.approx(0.5, abs=1e-6)
    assert label == "kelas_a"


# ---------------------------------------------------------------------------
# run_pipeline
# ---------------------------------------------------------------------------


def test_run_pipeline_returns_empty_when_detections_is_none(
    detection_api, monkeypatch
):
    _set_detector(detection_api, None)
    classifier = _set_classifier(detection_api, monkeypatch, [[0.0, 10.0]])

    result = detection_api.run_pipeline(Image.new("RGB", (16, 16)), "temp.png")

    assert result == []
    classifier.assert_not_called()


def test_run_pipeline_returns_empty_when_no_bounding_box(
    detection_api, monkeypatch
):
    _set_detector(detection_api, _detections([], [], []))
    classifier = _set_classifier(detection_api, monkeypatch, [[0.0, 10.0]])

    result = detection_api.run_pipeline(Image.new("RGB", (16, 16)), "temp.png")

    assert result == []
    classifier.assert_not_called()


def test_run_pipeline_filters_non_animal_and_low_confidence_detections(
    detection_api, monkeypatch
):
    detections = _detections(
        xyxy=[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
        class_ids=[0, 1, 0],
        confidences=[0.9, 0.9, 0.05],
    )
    _set_detector(detection_api, detections)
    _set_classifier(detection_api, monkeypatch, [[0.0, 10.0]], ["kelas_a", "kelas_b"])

    result = detection_api.run_pipeline(Image.new("RGB", (16, 16)), "temp.png")

    assert len(result) == 1
    assert result[0]["bbox"] == [1, 2, 3, 4]


def test_run_pipeline_maps_bbox_and_rounds_confidences(
    detection_api, monkeypatch
):
    detections = _detections(
        xyxy=[[10.9, 20.2, 30.7, 40.1]],
        class_ids=[0],
        confidences=[0.123456],
    )
    _set_detector(detection_api, detections)
    _set_classifier(detection_api, monkeypatch, [[0.0, 10.0]], ["kelas_a", "kelas_b"])

    result = detection_api.run_pipeline(Image.new("RGB", (16, 16)), "temp.png")

    assert result == [
        {
            "bbox": [10, 20, 30, 40],
            "detection_confidence": 0.1235,
            "species": "kelas_b",
            "classification_confidence": 1.0,
        }
    ]


def test_run_pipeline_classifies_once_for_multiple_detections(
    detection_api, monkeypatch
):
    detections = _detections(
        xyxy=[[1, 2, 3, 4], [5, 6, 7, 8]],
        class_ids=[0, 0],
        confidences=[0.8, 0.7],
    )
    _set_detector(detection_api, detections)
    classifier = _set_classifier(
        detection_api, monkeypatch, [[0.0, 10.0]], ["kelas_a", "kelas_b"]
    )

    result = detection_api.run_pipeline(Image.new("RGB", (16, 16)), "temp.png")

    assert len(result) == 2
    classifier.assert_called_once()


# ---------------------------------------------------------------------------
# predict endpoint
# ---------------------------------------------------------------------------


def test_predict_rejects_non_image_content_type(detection_api, monkeypatch):
    run_pipeline = MagicMock()
    monkeypatch.setattr(detection_api, "run_pipeline", run_pipeline)

    client = TestClient(detection_api.app)
    response = client.post(
        "/predict",
        files={"file": ("catatan.txt", b"bukan gambar", "text/plain")},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "File yang diupload harus berupa gambar."
    run_pipeline.assert_not_called()


def test_predict_rejects_unreadable_image(detection_api, monkeypatch):
    run_pipeline = MagicMock()
    monkeypatch.setattr(detection_api, "run_pipeline", run_pipeline)

    client = TestClient(detection_api.app)
    response = client.post(
        "/predict",
        files={"file": ("rusak.png", b"bukan data png", "image/png")},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Gagal membaca file gambar."
    run_pipeline.assert_not_called()


def test_predict_returns_detections_and_removes_temp_file(
    detection_api, monkeypatch, tmp_path
):
    monkeypatch.chdir(tmp_path)
    payload = [
        {
            "bbox": [1, 2, 3, 4],
            "detection_confidence": 0.9,
            "species": "kelas_b",
            "classification_confidence": 0.95,
        }
    ]
    monkeypatch.setattr(detection_api, "run_pipeline", lambda image, path: payload)

    client = TestClient(detection_api.app)
    response = client.post(
        "/predict",
        files={"file": ("foto.png", _png_bytes(), "image/png")},
    )

    assert response.status_code == 200
    assert response.json() == {
        "filename": "foto.png",
        "num_detections": 1,
        "detections": payload,
    }
    assert not (tmp_path / "_temp_foto.png").exists()


def test_predict_tolerates_temp_file_removed_by_pipeline(
    detection_api, monkeypatch, tmp_path
):
    monkeypatch.chdir(tmp_path)

    def pipeline_that_removes_temp(image, path):
        os.remove(path)
        return []

    monkeypatch.setattr(
        detection_api, "run_pipeline", pipeline_that_removes_temp
    )

    client = TestClient(detection_api.app)
    response = client.post(
        "/predict",
        files={"file": ("foto.png", _png_bytes(), "image/png")},
    )

    assert response.status_code == 200
    assert response.json()["num_detections"] == 0
    assert not (tmp_path / "_temp_foto.png").exists()


def test_predict_removes_temp_file_when_pipeline_fails(
    detection_api, monkeypatch, tmp_path
):
    monkeypatch.chdir(tmp_path)

    def exploding_pipeline(image, path):
        raise RuntimeError("inference gagal")

    monkeypatch.setattr(detection_api, "run_pipeline", exploding_pipeline)

    client = TestClient(detection_api.app, raise_server_exceptions=False)
    response = client.post(
        "/predict",
        files={"file": ("foto.png", _png_bytes(), "image/png")},
    )

    assert response.status_code == 500
    assert not (tmp_path / "_temp_foto.png").exists()


def test_module_requires_classifier_checkpoint(detection_api, monkeypatch):
    monkeypatch.setattr("os.path.exists", lambda path: False)
    api_path = Path(__file__).resolve().parents[2] / "scripts" / "detection_api" / "api.py"
    spec = importlib.util.spec_from_file_location(
        "simaksi_detection_api_missing_checkpoint", api_path
    )

    with pytest.raises(FileNotFoundError, match="File model tidak ditemukan"):
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)


# ---------------------------------------------------------------------------
# root endpoint
# ---------------------------------------------------------------------------


def test_root_reports_status_and_classes(detection_api):
    client = TestClient(detection_api.app)

    response = client.get("/")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["classes"] == detection_api.class_names
