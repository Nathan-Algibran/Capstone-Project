"""Evaluasi black box classifier pada split dataset berlabel.

Script ini tidak mengimpor service API dan tidak memuat MegaDetector. Inputnya
adalah folder split berformat ImageFolder, checkpoint ResNet-50, dan output
metrik. Semua metrik dihitung dari prediksi mentah argmax dan dari keputusan
threshold produksi.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import platform
import time
from datetime import datetime, timezone
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import torch
import torch.nn as nn
from PIL import Image, UnidentifiedImageError
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    f1_score,
)
from torch.utils.data import DataLoader, Dataset
from torchvision import models, transforms

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
UNKNOWN_LABEL = "tidak_teridentifikasi"


class ImageListDataset(Dataset):
    def __init__(self, samples, transform):
        self.samples = samples
        self.transform = transform

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, index):
        path, label = self.samples[index]
        image = Image.open(path).convert("RGB")
        return self.transform(image), label, str(path)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def wilson_interval(successes: int, total: int, z: float = 1.96):
    if total == 0:
        return [None, None]
    p = successes / total
    denominator = 1 + z * z / total
    centre = (p + z * z / (2 * total)) / denominator
    margin = (
        z
        * math.sqrt(p * (1 - p) / total + z * z / (4 * total * total))
        / denominator
    )
    return [max(0.0, centre - margin), min(1.0, centre + margin)]


def expected_calibration_error(confidences, correct, bins: int = 10) -> float:
    edges = np.linspace(0.0, 1.0, bins + 1)
    ece = 0.0
    total = len(confidences)
    for index in range(bins):
        lower, upper = edges[index], edges[index + 1]
        if index == bins - 1:
            mask = (confidences >= lower) & (confidences <= upper)
        else:
            mask = (confidences >= lower) & (confidences < upper)
        if mask.any():
            accuracy = correct[mask].mean()
            confidence = confidences[mask].mean()
            ece += (mask.sum() / total) * abs(accuracy - confidence)
    return float(ece)


def collect_samples(split_root: Path, class_names):
    name_to_index = {name: index for index, name in enumerate(class_names)}
    folder_names = sorted(
        path.name for path in split_root.iterdir() if path.is_dir()
    )
    if set(folder_names) != set(class_names):
        missing = sorted(set(class_names) - set(folder_names))
        extra = sorted(set(folder_names) - set(class_names))
        raise SystemExit(
            f"Folder kelas tidak cocok dengan checkpoint. "
            f"Missing={missing}, extra={extra}"
        )

    samples = []
    load_errors = []
    for folder_name in folder_names:
        class_dir = split_root / folder_name
        for path in sorted(class_dir.rglob("*")):
            if not path.is_file() or path.suffix.lower() not in IMAGE_EXTENSIONS:
                continue
            try:
                with Image.open(path) as image:
                    image.verify()
            except (UnidentifiedImageError, OSError, ValueError) as error:
                load_errors.append({"path": str(path), "error": str(error)})
                continue
            samples.append((path, name_to_index[folder_name]))

    return samples, load_errors


def load_model(checkpoint_path: Path, device):
    checkpoint = torch.load(
        checkpoint_path, map_location="cpu", weights_only=False
    )
    class_names = checkpoint["class_names"]
    model = models.resnet50(weights=None)
    model.fc = nn.Linear(model.fc.in_features, len(class_names))
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()
    model.to(device)
    return model, class_names, checkpoint


def evaluate(args):
    dataset_root = Path(args.dataset_root).resolve()
    split_root = dataset_root / args.split
    checkpoint_path = Path(args.checkpoint).resolve()
    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    if not split_root.is_dir():
        raise SystemExit(f"Split tidak ditemukan: {split_root}")
    if not checkpoint_path.is_file():
        raise SystemExit(f"Checkpoint tidak ditemukan: {checkpoint_path}")

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model, class_names, checkpoint = load_model(checkpoint_path, device)
    samples, load_errors = collect_samples(split_root, class_names)

    if args.limit:
        samples = samples[: args.limit]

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

    dataset = ImageListDataset(samples, transform)
    loader = DataLoader(
        dataset,
        batch_size=args.batch_size,
        shuffle=False,
        num_workers=args.num_workers,
        pin_memory=False,
    )

    y_true = []
    y_pred = []
    probabilities = []
    paths = []
    started = time.time()

    with torch.inference_mode():
        for batch_index, (images, labels, batch_paths) in enumerate(loader, start=1):
            images = images.to(device)
            logits = model(images)
            batch_probabilities = torch.softmax(logits, dim=1).cpu().numpy()

            y_true.extend(labels.numpy().tolist())
            y_pred.extend(batch_probabilities.argmax(axis=1).tolist())
            probabilities.append(batch_probabilities)
            paths.extend(batch_paths)

            if batch_index % 10 == 0 or batch_index == len(loader):
                done = len(paths)
                elapsed = time.time() - started
                rate = done / elapsed if elapsed else 0.0
                remaining = (len(samples) - done) / rate if rate else 0.0
                print(
                    f"[{done}/{len(samples)}] "
                    f"{rate:.2f} img/s, sisa {remaining:.0f}s",
                    flush=True,
                )

    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)
    y_prob = np.concatenate(probabilities, axis=0)
    paths = np.asarray(paths)
    labels = list(range(len(class_names)))

    report = classification_report(
        y_true,
        y_pred,
        labels=labels,
        target_names=class_names,
        output_dict=True,
        zero_division=0,
    )
    matrix = confusion_matrix(y_true, y_pred, labels=labels)

    accuracy = float((y_true == y_pred).mean())
    correct = y_true == y_pred
    confidence = y_prob.max(axis=1)
    top3_indices = np.argsort(-y_prob, axis=1)[:, :3]
    top3_accuracy = float(
        np.mean([y_true[index] in top3_indices[index] for index in range(len(y_true))])
    )

    unknown = confidence < args.threshold
    unknown_rate = float(unknown.mean())
    accuracy_at_threshold = float(np.mean(correct & ~unknown))
    selective_accuracy = (
        float(correct[~unknown].mean()) if (~unknown).any() else None
    )
    high_confidence_errors = int(np.sum((confidence >= 0.9) & ~correct))

    one_hot = np.zeros_like(y_prob)
    one_hot[np.arange(len(y_true)), y_true] = 1.0
    brier = float(np.mean(np.sum((y_prob - one_hot) ** 2, axis=1)))
    ece = expected_calibration_error(confidence, correct)

    rng = np.random.default_rng(42)
    bootstrap_scores = []
    if args.bootstrap:
        for _ in range(args.bootstrap):
            indices = rng.integers(0, len(y_true), len(y_true))
            bootstrap_scores.append(
                f1_score(
                    y_true[indices],
                    y_pred[indices],
                    labels=labels,
                    average="macro",
                    zero_division=0,
                )
            )
    macro_f1_ci = (
        [
            float(np.percentile(bootstrap_scores, 2.5)),
            float(np.percentile(bootstrap_scores, 97.5)),
        ]
        if bootstrap_scores
        else [None, None]
    )

    per_class = {}
    for class_name in class_names:
        row = report[class_name]
        support = int(row["support"])
        predicted_count = int((y_pred == class_names.index(class_name)).sum())
        true_positive = int(
            np.sum(
                (y_true == class_names.index(class_name))
                & (y_pred == class_names.index(class_name))
            )
        )
        per_class[class_name] = {
            "precision": float(row["precision"]),
            "recall": float(row["recall"]),
            "f1": float(row["f1-score"]),
            "support": support,
            "predicted": predicted_count,
            "true_positive": true_positive,
            "precision_ci95": wilson_interval(true_positive, predicted_count),
            "recall_ci95": wilson_interval(true_positive, support),
        }

    metrics = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "dataset": {
            "root": str(dataset_root),
            "split": args.split,
            "samples": int(len(y_true)),
            "requested_samples": int(len(samples)),
            "class_counts": {
                name: int(np.sum(y_true == index))
                for index, name in enumerate(class_names)
            },
            "load_errors": load_errors,
        },
        "model": {
            "checkpoint": str(checkpoint_path),
            "checkpoint_sha256": sha256(checkpoint_path),
            "device": str(device),
            "torch_version": torch.__version__,
            "python_version": platform.python_version(),
            "threshold": args.threshold,
            "checkpoint_metadata": {
                key: value
                for key, value in checkpoint.items()
                if key not in {"model_state_dict", "class_names"}
            },
        },
        "overall": {
            "accuracy": accuracy,
            "accuracy_wilson_95": wilson_interval(int(correct.sum()), len(y_true)),
            "macro_precision": float(report["macro avg"]["precision"]),
            "macro_recall": float(report["macro avg"]["recall"]),
            "macro_f1": float(report["macro avg"]["f1-score"]),
            "macro_f1_bootstrap_95": macro_f1_ci,
            "weighted_precision": float(report["weighted avg"]["precision"]),
            "weighted_recall": float(report["weighted avg"]["recall"]),
            "weighted_f1": float(report["weighted avg"]["f1-score"]),
            "top3_accuracy": top3_accuracy,
            "mean_confidence": float(confidence.mean()),
            "median_confidence": float(np.median(confidence)),
            "unknown_rate": unknown_rate,
            "coverage": float(1.0 - unknown_rate),
            "accuracy_at_threshold": accuracy_at_threshold,
            "selective_accuracy": selective_accuracy,
            "high_confidence_error_count": high_confidence_errors,
            "expected_calibration_error_10bin": ece,
            "brier_multiclass": brier,
        },
        "per_class": per_class,
        "confusion_matrix": matrix.tolist(),
        "class_names": class_names,
    }

    metrics_path = output_dir / "metrics.json"
    metrics_path.write_text(
        json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    report_path = output_dir / "classification_report.csv"
    with report_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["class", "precision", "recall", "f1", "support"])
        for class_name in class_names:
            row = per_class[class_name]
            writer.writerow(
                [
                    class_name,
                    f"{row['precision']:.6f}",
                    f"{row['recall']:.6f}",
                    f"{row['f1']:.6f}",
                    row["support"],
                ]
            )
        writer.writerow(
            [
                "accuracy",
                "",
                "",
                f"{accuracy:.6f}",
                len(y_true),
            ]
        )
        writer.writerow(
            [
                "macro_avg",
                f"{report['macro avg']['precision']:.6f}",
                f"{report['macro avg']['recall']:.6f}",
                f"{report['macro avg']['f1-score']:.6f}",
                len(y_true),
            ]
        )
        writer.writerow(
            [
                "weighted_avg",
                f"{report['weighted avg']['precision']:.6f}",
                f"{report['weighted avg']['recall']:.6f}",
                f"{report['weighted avg']['f1-score']:.6f}",
                len(y_true),
            ]
        )

    matrix_path = output_dir / "confusion_matrix.csv"
    with matrix_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["true\\pred", *class_names])
        for index, class_name in enumerate(class_names):
            writer.writerow([class_name, *matrix[index].tolist()])

    predictions_path = output_dir / "predictions.csv"
    with predictions_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "path",
                "true_label",
                "predicted_label",
                "raw_label",
                "confidence",
                "correct",
                "unknown",
                "top3_labels",
            ]
        )
        for index, path in enumerate(paths):
            raw_label = class_names[int(y_pred[index])]
            predicted_label = (
                UNKNOWN_LABEL if unknown[index] else raw_label
            )
            top3 = [
                class_names[int(item)] for item in top3_indices[index]
            ]
            writer.writerow(
                [
                    path,
                    class_names[int(y_true[index])],
                    predicted_label,
                    raw_label,
                    f"{confidence[index]:.6f}",
                    bool(correct[index]),
                    bool(unknown[index]),
                    "|".join(top3),
                ]
            )

    figure, axis = plt.subplots(figsize=(13, 11))
    image = axis.imshow(matrix, interpolation="nearest", cmap="Blues")
    figure.colorbar(image, ax=axis, fraction=0.046, pad=0.04)
    axis.set(
        xticks=np.arange(len(class_names)),
        yticks=np.arange(len(class_names)),
        xticklabels=class_names,
        yticklabels=class_names,
        ylabel="Label sebenarnya",
        xlabel="Label prediksi",
        title=f"Confusion Matrix {args.split} ({len(y_true)} citra)",
    )
    plt.setp(axis.get_xticklabels(), rotation=90, ha="center")
    threshold = matrix.max() / 2.0
    for row in range(matrix.shape[0]):
        for column in range(matrix.shape[1]):
            axis.text(
                column,
                row,
                format(matrix[row, column], "d"),
                ha="center",
                va="center",
                color="white" if matrix[row, column] > threshold else "black",
                fontsize=7,
            )
    figure.tight_layout()
    figure.savefig(output_dir / "confusion_matrix.png", dpi=180)
    plt.close(figure)

    figure, axis = plt.subplots(figsize=(9, 5))
    axis.hist(
        confidence[correct],
        bins=20,
        alpha=0.7,
        label="Benar",
        color="#2a9d8f",
    )
    axis.hist(
        confidence[~correct],
        bins=20,
        alpha=0.7,
        label="Salah",
        color="#e76f51",
    )
    axis.set(
        xlabel="Confidence (probabilitas maksimum)",
        ylabel="Jumlah citra",
        title="Distribusi confidence",
    )
    axis.legend()
    figure.tight_layout()
    figure.savefig(output_dir / "confidence_histogram.png", dpi=180)
    plt.close(figure)

    print(json.dumps(metrics["overall"], indent=2, ensure_ascii=False))
    print(f"Metrics: {metrics_path}")
    print(f"Predictions: {predictions_path}")


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--dataset-root",
        default=r"D:\kuliah\semester 5\Capstone\dataset\dataset_images",
    )
    parser.add_argument("--split", default="test")
    parser.add_argument(
        "--checkpoint",
        default=r"D:\kuliah\semester 5\Capstone\system\SIMAKSI\scripts\detection_api\models\best_model.pth",
    )
    parser.add_argument(
        "--output-dir",
        default=r"D:\kuliah\semester 5\Capstone\system\SIMAKSI\docs\assets\dataset-eval",
    )
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--num-workers", type=int, default=0)
    parser.add_argument("--threshold", type=float, default=0.5)
    parser.add_argument("--bootstrap", type=int, default=1000)
    parser.add_argument("--limit", type=int, default=0)
    return parser.parse_args()


if __name__ == "__main__":
    evaluate(parse_args())
