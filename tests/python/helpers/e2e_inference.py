"""Helper subprocess untuk black box end-to-end.

Dijalankan terpisah agar stub PytorchWildlife dari unit test tidak bocor dan
agar model besar tidak dimuat di dalam proses pytest.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

API_DIR = Path(__file__).resolve().parents[3] / "scripts" / "detection_api"

os.chdir(API_DIR)
sys.path.insert(0, str(API_DIR))

import torch  # noqa: E402

# Lingkungan Windows + Python 3.14 + torch CPU dapat mengalami access violation
# saat YOLO berjalan dengan banyak thread. Batasi thread hanya untuk helper uji.
torch.set_num_threads(1)

import api  # noqa: E402
from PIL import Image  # noqa: E402


def main() -> None:
    items = json.loads(sys.argv[1])
    results = []

    for item in items:
        image_path = Path(item["path"])
        image = Image.open(image_path).convert("RGB")
        detections = api.run_pipeline(image, str(image_path))
        results.append(
            {
                "slug": item["slug"],
                "detections": detections,
            }
        )

    payload = {"classes": api.class_names, "results": results}
    print("RESULT_JSON:" + json.dumps(payload))


if __name__ == "__main__":
    main()
