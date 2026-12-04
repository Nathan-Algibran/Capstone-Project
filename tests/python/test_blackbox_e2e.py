"""Black box end-to-end: MegaDetector dan ResNet-50 asli.

Pipeline dijalankan sebagai subprocess agar tidak memakai stub unit test.
Test memeriksa output yang terlihat dari luar saja: jumlah deteksi, bbox,
confidence, dan label spesies.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.e2e

PROJECT_ROOT = Path(__file__).resolve().parents[2]
IMAGE_DIR = PROJECT_ROOT / "public" / "images" / "species"
HELPER = Path(__file__).resolve().parent / "helpers" / "e2e_inference.py"

CASES = [
    ("harimau-sumatra.png", "panthera_tigris"),
    ("gajah-sumatra.png", "elephas_maximus"),
    ("beruk.jpg", "macaca_nemestrina"),
]


@pytest.fixture(scope="module")
def e2e_output():
    images = [
        {"slug": filename, "path": str(IMAGE_DIR / filename)}
        for filename, _ in CASES
    ]
    process = subprocess.run(
        [sys.executable, str(HELPER), json.dumps(images)],
        cwd=PROJECT_ROOT / "scripts" / "detection_api",
        capture_output=True,
        text=True,
        timeout=600,
    )

    if process.returncode != 0:
        pytest.fail(
            "Subprocess e2e gagal.\nSTDOUT:\n"
            f"{process.stdout}\nSTDERR:\n{process.stderr}"
        )

    marker = "RESULT_JSON:"
    lines = [
        line for line in process.stdout.splitlines() if line.startswith(marker)
    ]
    assert lines, f"Output JSON tidak ditemukan.\n{process.stdout}"

    return json.loads(lines[-1][len(marker):])


def test_e2e_runs_all_images(e2e_output):
    assert len(e2e_output["results"]) == len(CASES)
    assert set(e2e_output["classes"]) == {
        "argusianus_argus",
        "capricornis_sumatraensis",
        "elephas_maximus",
        "helarctos_malayanus",
        "hystrix_brachyura",
        "macaca_fascicularis",
        "macaca_nemestrina",
        "martes_flavigula",
        "muntiacus_muntjak",
        "paguma_larvata",
        "panthera_tigris",
        "rusa_unicolor",
        "sus_scrofa",
        "tapirus_indicus",
    }


def test_e2e_detects_animal_in_every_image(e2e_output):
    for result in e2e_output["results"]:
        assert result["detections"], f"Tidak ada deteksi pada {result['slug']}"


def test_e2e_detection_contract(e2e_output):
    classes = set(e2e_output["classes"])
    allowed_species = classes | {"tidak_teridentifikasi"}

    for result in e2e_output["results"]:
        for detection in result["detections"]:
            bbox = detection["bbox"]
            assert len(bbox) == 4
            assert all(isinstance(value, int) for value in bbox)
            assert 0 <= bbox[0] < bbox[2]
            assert 0 <= bbox[1] < bbox[3]
            assert 0.1 <= detection["detection_confidence"] <= 1.0
            assert 0.0 <= detection["classification_confidence"] <= 1.0
            assert detection["species"] in allowed_species


def test_e2e_known_correct_species(e2e_output):
    by_slug = {result["slug"]: result for result in e2e_output["results"]}

    for filename, expected in [
        ("harimau-sumatra.png", "panthera_tigris"),
        ("beruk.jpg", "macaca_nemestrina"),
    ]:
        species = {
            detection["species"]
            for detection in by_slug[filename]["detections"]
        }
        assert species == {expected}, filename
