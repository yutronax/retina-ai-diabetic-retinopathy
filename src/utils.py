import random
from pathlib import Path

import numpy as np
import torch
import yaml
from sklearn.metrics import (
    cohen_kappa_score,
    confusion_matrix,
    f1_score,
    precision_recall_fscore_support,
    roc_auc_score,
)


def set_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)


def load_config(path: str | Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def get_device() -> torch.device:
    if torch.cuda.is_available():
        return torch.device("cuda")
    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


def ensure_dir(path: str | Path) -> Path:
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def multiclass_brier_score(y_true, probabilities) -> float:
    probabilities = np.asarray(probabilities, dtype=float)
    targets = np.eye(probabilities.shape[1])[np.asarray(y_true, dtype=int)]
    return float(np.mean(np.sum((probabilities - targets) ** 2, axis=1)))


def expected_calibration_error(y_true, probabilities, n_bins: int = 15) -> float:
    probabilities = np.asarray(probabilities, dtype=float)
    y_true = np.asarray(y_true, dtype=int)
    confidence = probabilities.max(axis=1)
    predictions = probabilities.argmax(axis=1)
    edges = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    for index in range(n_bins):
        lower, upper = edges[index], edges[index + 1]
        mask = (confidence >= lower) & (confidence < upper if index < n_bins - 1 else confidence <= upper)
        if mask.any():
            ece += mask.mean() * abs((predictions[mask] == y_true[mask]).mean() - confidence[mask].mean())
    return float(ece)


def classification_metrics(y_true, y_pred, probabilities=None, n_bins: int = 15) -> dict[str, float]:
    """DR metrics shared by training and evaluation."""
    metrics = {
        "qwk": float(cohen_kappa_score(y_true, y_pred, weights="quadratic")),
        "macro_f1": float(f1_score(y_true, y_pred, average="macro", zero_division=0)),
        "grade_mae": float(np.mean(np.abs(np.asarray(y_true) - np.asarray(y_pred)))),
    }
    if probabilities is None:
        return metrics

    probabilities = np.asarray(probabilities, dtype=float)
    metrics["brier"] = multiclass_brier_score(y_true, probabilities)
    metrics["ece"] = expected_calibration_error(y_true, probabilities, n_bins)
    referable = np.asarray(y_true) >= 2
    if np.unique(referable).size < 2:
        metrics["referable_roc_auc"] = float("nan")
    else:
        referable_score = probabilities[:, 2:].sum(axis=1)
        metrics["referable_roc_auc"] = float(roc_auc_score(referable, referable_score))
    return metrics


def per_class_metrics(y_true, y_pred, probabilities, class_names):
    labels = list(range(len(class_names)))
    precision, recall, f1, support = precision_recall_fscore_support(
        y_true, y_pred, labels=labels, zero_division=0
    )
    cm = confusion_matrix(y_true, y_pred, labels=labels)
    total = cm.sum()
    rows = []
    for index, name in enumerate(class_names):
        tn = total - cm[index, :].sum() - cm[:, index].sum() + cm[index, index]
        fp = cm[:, index].sum() - cm[index, index]
        specificity = tn / (tn + fp) if tn + fp else float("nan")
        binary = np.asarray(y_true) == index
        auc = (
            float(roc_auc_score(binary, np.asarray(probabilities)[:, index]))
            if np.unique(binary).size == 2
            else float("nan")
        )
        rows.append({"class": name, "precision": float(precision[index]), "recall": float(recall[index]),
                     "specificity": float(specificity), "f1": float(f1[index]),
                     "ovr_auc": auc, "support": int(support[index])})
    return rows


def patient_bootstrap_ci(y_true, y_pred, probabilities, patient_ids, n_boot: int = 1000, seed: int = 42):
    y_true, y_pred = np.asarray(y_true), np.asarray(y_pred)
    probabilities, patient_ids = np.asarray(probabilities), np.asarray(patient_ids)
    patients = np.unique(patient_ids)
    rng = np.random.default_rng(seed)

    def values(indices):
        metrics = classification_metrics(y_true[indices], y_pred[indices], probabilities[indices])
        return {key: metrics[key] for key in ("qwk", "macro_f1", "referable_roc_auc")}

    point = values(np.arange(len(y_true)))
    samples = {key: [] for key in point}
    for _ in range(n_boot):
        chosen = rng.choice(patients, size=len(patients), replace=True)
        indices = np.concatenate([np.flatnonzero(patient_ids == patient) for patient in chosen])
        result = values(indices)
        for key, value in result.items():
            if np.isfinite(value):
                samples[key].append(value)
    return {
        key: {"estimate": float(point[key]),
              "lower": float(np.percentile(samples[key], 2.5)) if samples[key] else float("nan"),
              "upper": float(np.percentile(samples[key], 97.5)) if samples[key] else float("nan")}
        for key in point
    }
