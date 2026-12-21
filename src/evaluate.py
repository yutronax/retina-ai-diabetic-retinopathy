"""Test seti üzerinde değerlendirme: accuracy, precision/recall/F1 ve karışıklık matrisi.

Kullanım:
    python -m src.evaluate --data-dir data/splits --checkpoint outputs/checkpoints/best_model.pt
"""

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import torch
import pandas as pd
import numpy as np
from sklearn.metrics import classification_report, confusion_matrix, roc_curve

from src.dataset import build_dataloaders
from src.model import build_model
from src.prepare_data import extract_patient_id
from src.utils import (classification_metrics, ensure_dir, get_device, load_config,
                       patient_bootstrap_ci, per_class_metrics)


def save_roc_plots(y_true, probabilities, classes, out_dir):
    y_true, probabilities = np.asarray(y_true), np.asarray(probabilities)
    plt.figure(figsize=(7, 6))
    referable = y_true >= 2
    if np.unique(referable).size == 2:
        fpr, tpr, _ = roc_curve(referable, probabilities[:, 2:].sum(axis=1))
        plt.plot(fpr, tpr, label="Referable DR")
    plt.plot([0, 1], [0, 1], "--", color="grey")
    plt.xlabel("False positive rate"); plt.ylabel("True positive rate"); plt.legend(); plt.tight_layout()
    plt.savefig(out_dir / "roc_referable.png"); plt.close()

    plt.figure(figsize=(7, 6))
    for index, name in enumerate(classes):
        binary = y_true == index
        if np.unique(binary).size == 2:
            fpr, tpr, _ = roc_curve(binary, probabilities[:, index])
            plt.plot(fpr, tpr, label=name)
    plt.plot([0, 1], [0, 1], "--", color="grey")
    plt.xlabel("False positive rate"); plt.ylabel("True positive rate"); plt.legend(); plt.tight_layout()
    plt.savefig(out_dir / "roc_ovr.png"); plt.close()


def save_reliability_plot(y_true, probabilities, out_dir, n_bins):
    probabilities = np.asarray(probabilities)
    confidence, predictions = probabilities.max(axis=1), probabilities.argmax(axis=1)
    edges = np.linspace(0, 1, n_bins + 1)
    xs, ys = [], []
    for index in range(n_bins):
        mask = (confidence >= edges[index]) & (confidence < edges[index + 1] if index < n_bins - 1 else confidence <= 1)
        if mask.any():
            xs.append(confidence[mask].mean()); ys.append((predictions[mask] == np.asarray(y_true)[mask]).mean())
    plt.figure(figsize=(6, 6)); plt.plot([0, 1], [0, 1], "--", color="grey")
    plt.plot(xs, ys, marker="o"); plt.xlabel("Güven"); plt.ylabel("Doğruluk"); plt.tight_layout()
    plt.savefig(out_dir / "reliability.png"); plt.close()


def json_safe(value):
    if isinstance(value, dict):
        return {key: json_safe(item) for key, item in value.items()}
    if isinstance(value, float) and not np.isfinite(value):
        return None
    return value


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", required=True)
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--config", default="configs/config.yaml")
    parser.add_argument("--out-fig", default="outputs/logs/confusion_matrix.png")
    parser.add_argument("--out-dir", default="outputs/logs")
    args = parser.parse_args()

    device = get_device()

    checkpoint = torch.load(args.checkpoint, map_location=device)
    cfg = checkpoint["config"] if "config" in checkpoint else load_config(args.config)
    classes = checkpoint["classes"]

    _, _, test_loader, _ = build_dataloaders(
        args.data_dir,
        cfg["data"]["image_size"],
        cfg["data"]["batch_size"],
        cfg["data"]["num_workers"],
        classes,
        preprocess_config=cfg.get("preprocess"),
    )

    model = build_model(cfg["model"]["arch"], cfg["data"]["num_classes"], pretrained=False)
    model.load_state_dict(checkpoint["model_state"])
    model.to(device)
    model.eval()

    all_preds, all_labels, all_probs = [], [], []
    with torch.no_grad():
        for images, labels in test_loader:
            images = images.to(device)
            outputs = model(images)
            preds = outputs.argmax(dim=1).cpu()
            all_preds.extend(preds.tolist())
            all_labels.extend(labels.tolist())
            all_probs.extend(torch.softmax(outputs, dim=1).cpu().tolist())

    out_dir = ensure_dir(args.out_dir)
    n_bins = cfg.get("evaluate", {}).get("ece_bins", 15)
    metrics = classification_metrics(all_labels, all_preds, all_probs, n_bins)
    patient_ids = [extract_patient_id(Path(path)) or Path(path).stem for path, _ in test_loader.dataset.samples]
    metrics["bootstrap_95_ci"] = patient_bootstrap_ci(
        all_labels, all_preds, all_probs, patient_ids,
        cfg.get("evaluate", {}).get("n_boot", 1000), cfg.get("seed", 42)
    )
    rows = per_class_metrics(all_labels, all_preds, all_probs, classes)
    pd.DataFrame(rows).to_csv(out_dir / "per_class.csv", index=False)
    with open(out_dir / "metrics.json", "w", encoding="utf-8") as handle:
        json.dump(json_safe(metrics), handle, indent=2, allow_nan=False)
    save_roc_plots(all_labels, all_probs, classes, out_dir)
    save_reliability_plot(all_labels, all_probs, out_dir, n_bins)
    print(
        f"QWK: {metrics['qwk']:.4f}\n"
        f"Macro-F1: {metrics['macro_f1']:.4f}\n"
        f"Referable-DR ROC-AUC: {metrics['referable_roc_auc']:.4f}"
    )

    labels = list(range(len(classes)))
    print(
        classification_report(
            all_labels, all_preds, labels=labels, target_names=classes, digits=4, zero_division=0
        )
    )

    cm = confusion_matrix(all_labels, all_preds, labels=labels)
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=classes, yticklabels=classes)
    plt.xlabel("Tahmin")
    plt.ylabel("Gerçek")
    plt.title("Karışıklık Matrisi")
    plt.tight_layout()
    ensure_dir(Path(args.out_fig).parent)
    plt.savefig(args.out_fig)
    plt.close()
    print(f"Karışıklık matrisi kaydedildi: {args.out_fig}")


if __name__ == "__main__":
    main()
