"""External APTOS-style validation; never used for model selection."""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from PIL import Image
from sklearn.metrics import confusion_matrix

from src.dataset import build_transforms
from src.model import build_model
from src.utils import classification_metrics, ensure_dir, get_device


def resolve_image(folder: Path, image_id: str) -> Path:
    direct = folder / image_id
    if direct.is_file(): return direct
    for suffix in (".png", ".jpg", ".jpeg"):
        candidate = folder / f"{image_id}{suffix}"
        if candidate.is_file(): return candidate
    raise FileNotFoundError(f"Image not found: {image_id}")


def evaluate_external(model, frame, image_dir, transform, device):
    labels, preds, probabilities = [], [], []
    model.eval()
    with torch.no_grad():
        for row in frame.itertuples(index=False):
            image = Image.open(resolve_image(Path(image_dir), str(row.id_code))).convert("RGB")
            output = model(transform(image).unsqueeze(0).to(device)); probs = torch.softmax(output, 1)[0]
            labels.append(int(row.diagnosis)); preds.append(int(probs.argmax())); probabilities.append(probs.cpu().tolist())
    metrics = classification_metrics(labels, preds, probabilities)
    metrics["confusion_matrix"] = confusion_matrix(labels, preds, labels=range(5)).tolist()
    return metrics


def json_safe(value):
    if isinstance(value, dict): return {key: json_safe(item) for key, item in value.items()}
    if isinstance(value, float) and not np.isfinite(value): return None
    return value


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--csv", required=True)
    parser.add_argument("--image-dir", required=True); parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--out-dir", default="outputs/external"); args = parser.parse_args()
    device = get_device(); checkpoint = torch.load(args.checkpoint, map_location=device); cfg = checkpoint["config"]
    frame = pd.read_csv(args.csv)
    if not {"id_code", "diagnosis"}.issubset(frame.columns): raise ValueError("CSV needs id_code and diagnosis")
    model = build_model(cfg["model"]["arch"], 5, pretrained=False); model.load_state_dict(checkpoint["model_state"]); model.to(device)
    transform = build_transforms(cfg["data"]["image_size"], False, cfg.get("preprocess"))
    metrics = json_safe(evaluate_external(model, frame, args.image_dir, transform, device))
    out = ensure_dir(args.out_dir) / "metrics.json"
    with open(out, "w", encoding="utf-8") as handle: json.dump(metrics, handle, indent=2, allow_nan=False)
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__": main()
