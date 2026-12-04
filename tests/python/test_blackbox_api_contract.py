"""Black box testing kontrak API deteksi dan klasifikasi.

Pengujian memandang service `/predict` sebagai kotak hitam: hanya input HTTP
dan output JSON yang diperiksa. Pipeline dimock agar keluarannya deterministik,
sehingga yang diuji adalah validasi, skema response, dan efek samping yang
terlihat dari luar.
"""

from __future__ import annotations

import io
from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient
from PIL import Image

pytestmark = pytest.mark.blackbox


def _image_bytes(
    fmt: str = "PNG",
    size: tuple[int, int] = (64, 64),
    mode: str = "RGB",
    color: str = "white",
) -> bytes:
    buffer = io.BytesIO()
    Image.new(mode, size, color).save(buffer, format=fmt)
    return buffer.getvalue()


def _set_pipeline(detection_api, monkeypatch, payload) -> MagicMock:
    pipeline = MagicMock(return_value=payload)
    monkeypatch.setattr(detection_api, "run_pipeline", pipeline)
    return pipeline


@pytest.fixture
def client(detection_api):
    return TestClient(detection_api.app)


@pytest.mark.parametrize(
    "filename,mime,fmt",
    [
        ("foto.png", "image/png", "PNG"),
        ("foto.jpg", "image/jpeg", "JPEG"),
    ],
)
def test_predict_accepts_supported_image_formats(
    detection_api, client, monkeypatch, filename, mime, fmt
):
    _set_pipeline(detection_api, monkeypatch, [])

    response = client.post(
        "/predict",
        files={"file": (filename, _image_bytes(fmt=fmt), mime)},
    )

    assert response.status_code == 200
    assert response.json()["filename"] == filename
    assert response.json()["num_detections"] == 0


@pytest.mark.parametrize(
    "filename,mime",
    [
        ("catatan.txt", "text/plain"),
        ("dokumen.pdf", "application/pdf"),
    ],
)
def test_predict_rejects_non_image_content_types(
    detection_api, client, monkeypatch, filename, mime
):
    pipeline = _set_pipeline(detection_api, monkeypatch, [])

    response = client.post(
        "/predict",
        files={"file": (filename, b"bukan gambar", mime)},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "File yang diupload harus berupa gambar."
    pipeline.assert_not_called()


def test_predict_rejects_empty_file(detection_api, client, monkeypatch):
    pipeline = _set_pipeline(detection_api, monkeypatch, [])

    response = client.post(
        "/predict",
        files={"file": ("kosong.png", b"", "image/png")},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Gagal membaca file gambar."
    pipeline.assert_not_called()


def test_predict_rejects_corrupt_image(detection_api, client, monkeypatch):
    pipeline = _set_pipeline(detection_api, monkeypatch, [])

    response = client.post(
        "/predict",
        files={"file": ("rusak.png", b"\x89PNG\r\n\x1a\n bukan isi valid", "image/png")},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Gagal membaca file gambar."
    pipeline.assert_not_called()


def test_predict_accepts_rgba_png(detection_api, client, monkeypatch):
    _set_pipeline(detection_api, monkeypatch, [])

    response = client.post(
        "/predict",
        files={
            "file": (
                "transparan.png",
                _image_bytes(mode="RGBA", color=(255, 0, 0, 128)),
                "image/png",
            )
        },
    )

    assert response.status_code == 200


def test_predict_accepts_large_image(detection_api, client, monkeypatch):
    _set_pipeline(detection_api, monkeypatch, [])

    response = client.post(
        "/predict",
        files={
            "file": (
                "besar.png",
                _image_bytes(size=(3000, 2000), color="gray"),
                "image/png",
            )
        },
    )

    assert response.status_code == 200


def test_predict_returns_empty_detection_list(detection_api, client, monkeypatch):
    _set_pipeline(detection_api, monkeypatch, [])

    response = client.post(
        "/predict",
        files={"file": ("foto.png", _image_bytes(), "image/png")},
    )

    assert response.status_code == 200
    assert response.json()["num_detections"] == 0
    assert response.json()["detections"] == []


def test_predict_returns_multiple_detections(detection_api, client, monkeypatch):
    payload = [
        {
            "bbox": [10, 20, 30, 40],
            "detection_confidence": 0.9,
            "species": "panthera_tigris",
            "classification_confidence": 0.99,
        },
        {
            "bbox": [50, 60, 70, 80],
            "detection_confidence": 0.8,
            "species": "panthera_tigris",
            "classification_confidence": 0.99,
        },
    ]
    _set_pipeline(detection_api, monkeypatch, payload)

    response = client.post(
        "/predict",
        files={"file": ("foto.png", _image_bytes(), "image/png")},
    )

    assert response.status_code == 200
    assert response.json()["num_detections"] == 2
    assert response.json()["detections"] == payload


def test_predict_response_contract(detection_api, client, monkeypatch):
    _set_pipeline(
        detection_api,
        monkeypatch,
        [
            {
                "bbox": [1, 2, 3, 4],
                "detection_confidence": 0.75,
                "species": "elephas_maximus",
                "classification_confidence": 0.5,
            }
        ],
    )

    response = client.post(
        "/predict",
        files={"file": ("foto.png", _image_bytes(), "image/png")},
    )

    body = response.json()
    assert set(body.keys()) == {"filename", "num_detections", "detections"}
    detection = body["detections"][0]
    assert set(detection.keys()) == {
        "bbox",
        "detection_confidence",
        "species",
        "classification_confidence",
    }
    assert len(detection["bbox"]) == 4
    assert all(isinstance(value, int) for value in detection["bbox"])
    assert 0.0 <= detection["detection_confidence"] <= 1.0
    assert 0.0 <= detection["classification_confidence"] <= 1.0


def test_predict_num_detections_matches_list(detection_api, client, monkeypatch):
    payload = [
        {
            "bbox": [index, 0, index + 1, 1],
            "detection_confidence": 0.5,
            "species": "rusa_unicolor",
            "classification_confidence": 0.6,
        }
        for index in range(5)
    ]
    _set_pipeline(detection_api, monkeypatch, payload)

    response = client.post(
        "/predict",
        files={"file": ("foto.png", _image_bytes(), "image/png")},
    )

    body = response.json()
    assert body["num_detections"] == len(body["detections"]) == 5


def test_predict_preserves_filename(detection_api, client, monkeypatch):
    _set_pipeline(detection_api, monkeypatch, [])

    response = client.post(
        "/predict",
        files={"file": ("kamera_trap_001.png", _image_bytes(), "image/png")},
    )

    assert response.json()["filename"] == "kamera_trap_001.png"


def test_predict_requires_file_field(detection_api, client):
    response = client.post("/predict")

    assert response.status_code == 422


def test_predict_wraps_pipeline_error(detection_api, monkeypatch):
    def failing_pipeline(image, path):
        raise RuntimeError("inference gagal")

    monkeypatch.setattr(detection_api, "run_pipeline", failing_pipeline)
    client = TestClient(detection_api.app, raise_server_exceptions=False)

    response = client.post(
        "/predict",
        files={"file": ("foto.png", _image_bytes(), "image/png")},
    )

    assert response.status_code == 500


def test_predict_removes_temp_file_after_success(
    detection_api, monkeypatch, tmp_path
):
    monkeypatch.chdir(tmp_path)
    _set_pipeline(detection_api, monkeypatch, [])
    client = TestClient(detection_api.app)

    response = client.post(
        "/predict",
        files={"file": ("foto.png", _image_bytes(), "image/png")},
    )

    assert response.status_code == 200
    assert list(tmp_path.iterdir()) == []


def test_predict_removes_temp_file_after_failure(
    detection_api, monkeypatch, tmp_path
):
    monkeypatch.chdir(tmp_path)

    def failing_pipeline(image, path):
        raise RuntimeError("inference gagal")

    monkeypatch.setattr(detection_api, "run_pipeline", failing_pipeline)
    client = TestClient(detection_api.app, raise_server_exceptions=False)

    response = client.post(
        "/predict",
        files={"file": ("foto.png", _image_bytes(), "image/png")},
    )

    assert response.status_code == 500
    assert list(tmp_path.iterdir()) == []
