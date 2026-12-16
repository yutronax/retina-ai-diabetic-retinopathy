from pathlib import Path

import numpy as np
import pandas as pd
import torch
import pytest
from PIL import Image

from src.external_eval import evaluate_external
from src.export_onnx import export_and_verify_model
from src.gradcam import gradcam
from src.preprocess import crop_retina, preprocess_image
from src.train import build_scheduler, set_backbone_trainable


def synthetic_fundus(size=64):
    array = np.zeros((size, size, 3), dtype=np.uint8)
    yy, xx = np.ogrid[:size, :size]; array[(xx - size // 2) ** 2 + (yy - size // 2) ** 2 < (size // 3) ** 2] = (120, 60, 30)
    return Image.fromarray(array)


def test_crop_and_preprocess_methods():
    image = synthetic_fundus()
    cropped = crop_retina(np.asarray(image), threshold=10)
    assert cropped.shape[0] < 64 and cropped.shape[1] < 64
    for method in ("none", "ben_graham", "clahe"):
        result = preprocess_image(image, {"crop": True, "method": method})
        assert isinstance(result, Image.Image) and min(result.size) > 0


class TinyModel(torch.nn.Module):
    def __init__(self):
        super().__init__(); self.features = torch.nn.Conv2d(3, 4, 3, padding=1)
        self.classifier = torch.nn.Sequential(torch.nn.Flatten(), torch.nn.Linear(4 * 8 * 8, 5))
    def forward(self, value): return self.classifier(torch.relu(self.features(value)))


def test_gradcam_and_training_helpers():
    model = TinyModel(); cam, target = gradcam(model, torch.randn(1, 3, 8, 8), model.features)
    assert cam.shape == (8, 8) and 0 <= target < 5
    set_backbone_trainable(model, False)
    assert not model.features.weight.requires_grad and model.classifier[1].weight.requires_grad
    optimizer = torch.optim.SGD(model.parameters(), lr=1.0)
    scheduler = build_scheduler(optimizer, epochs=6, warmup_epochs=2)
    rates = []
    for _ in range(6): rates.append(optimizer.param_groups[0]["lr"]); optimizer.step(); scheduler.step()
    assert rates[0] < rates[1] and rates[-1] < rates[2]


def test_external_eval_cpu(tmp_path: Path):
    image_dir = tmp_path / "images"; image_dir.mkdir()
    rows = []
    for index in range(5):
        name = f"img{index}"; synthetic_fundus(8).save(image_dir / f"{name}.png"); rows.append({"id_code": name, "diagnosis": index})
    metrics = evaluate_external(TinyModel(), pd.DataFrame(rows), image_dir,
                                lambda image: torch.from_numpy(np.asarray(image).copy()).permute(2, 0, 1).float() / 255, torch.device("cpu"))
    assert {"qwk", "macro_f1", "referable_roc_auc", "confusion_matrix"}.issubset(metrics)
    assert np.asarray(metrics["confusion_matrix"]).shape == (5, 5)


def test_onnx_export_matches_pytorch(tmp_path: Path):
    pytest.importorskip("onnx")
    pytest.importorskip("onnxruntime")
    out = export_and_verify_model(TinyModel(), 8, tmp_path / "tiny.onnx")
    assert out.is_file()
