"""Export a checkpoint as an ONNX softmax model and verify it with ONNX Runtime."""

import argparse
import json
from pathlib import Path

import numpy as np
import torch

from src.model import build_model
from src.preprocess import normalize_preprocess_config


class SoftmaxModel(torch.nn.Module):
    def __init__(self, model):
        super().__init__(); self.model = model
    def forward(self, image):
        return torch.softmax(self.model(image), dim=1)


def export_and_verify_model(model, size, out_path):
    import onnxruntime as ort
    wrapped = SoftmaxModel(model).eval(); sample = torch.randn(1, 3, size, size, generator=torch.Generator().manual_seed(0))
    out_path = Path(out_path); out_path.parent.mkdir(parents=True, exist_ok=True)
    torch.onnx.export(wrapped, sample, out_path, opset_version=17, input_names=["image"],
                      output_names=["probabilities"], dynamic_axes=None)
    with torch.no_grad(): expected = wrapped(sample).numpy()
    session = ort.InferenceSession(str(out_path), providers=["CPUExecutionProvider"])
    actual = session.run(["probabilities"], {"image": sample.numpy()})[0]
    np.testing.assert_allclose(actual, expected, rtol=1e-3, atol=1e-4)
    return out_path


def export_checkpoint(checkpoint_path, out_path="outputs/model.onnx"):
    checkpoint = torch.load(checkpoint_path, map_location="cpu"); cfg = checkpoint["config"]
    model = build_model(cfg["model"]["arch"], cfg["data"]["num_classes"], pretrained=False)
    model.load_state_dict(checkpoint["model_state"])
    size = int(cfg["data"]["image_size"]); out_path = export_and_verify_model(model, size, out_path)
    metadata = {"image_size": size, "mean": [0.485, 0.456, 0.406],
                "std": [0.229, 0.224, 0.225], **normalize_preprocess_config(cfg.get("preprocess"))}
    with open(out_path.with_name("preprocess.json"), "w", encoding="utf-8") as handle:
        json.dump(metadata, handle, indent=2)
    return out_path


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--out", default="outputs/model.onnx"); args = parser.parse_args()
    print(f"Exported and verified: {export_checkpoint(args.checkpoint, args.out)}")


if __name__ == "__main__": main()
