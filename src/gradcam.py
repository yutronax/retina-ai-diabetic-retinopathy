"""Generate a Grad-CAM overlay from a checkpoint and fundus image."""

import argparse
from pathlib import Path

import cv2
import numpy as np
import torch
from PIL import Image

from src.dataset import build_transforms
from src.model import build_model
from src.preprocess import preprocess_image
from src.utils import get_device


def find_last_conv(model):
    layers = [module for module in model.modules() if isinstance(module, torch.nn.Conv2d)]
    if not layers: raise ValueError("Model has no convolution layer")
    return layers[-1]


def gradcam(model, tensor, target_layer, class_index=None):
    activations, gradients = [], []
    def capture(_module, _inputs, output):
        activations.append(output)
        output.register_hook(lambda gradient: gradients.append(gradient))
    forward = target_layer.register_forward_hook(capture)
    try:
        logits = model(tensor); target = int(logits.argmax(1)) if class_index is None else class_index
        model.zero_grad(set_to_none=True); logits[0, target].backward()
        weights = gradients[0].mean(dim=(2, 3), keepdim=True)
        cam = torch.relu((weights * activations[0]).sum(dim=1)).squeeze(0)
        cam -= cam.min(); cam /= cam.max().clamp_min(1e-8)
        return cam.detach().cpu().numpy(), target
    finally:
        forward.remove()


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--image", required=True)
    parser.add_argument("--checkpoint", required=True); parser.add_argument("--out", required=True)
    args = parser.parse_args(); device = get_device()
    checkpoint = torch.load(args.checkpoint, map_location=device); cfg = checkpoint["config"]
    model = build_model(cfg["model"]["arch"], cfg["data"]["num_classes"], pretrained=False)
    model.load_state_dict(checkpoint["model_state"]); model.to(device).eval()
    original = Image.open(args.image).convert("RGB")
    tensor = build_transforms(cfg["data"]["image_size"], False, cfg.get("preprocess"))(original).unsqueeze(0).to(device)
    cam, _ = gradcam(model, tensor, find_last_conv(model))
    display = np.asarray(preprocess_image(original, cfg.get("preprocess")).resize((cfg["data"]["image_size"],) * 2))
    heat = cv2.applyColorMap(np.uint8(cv2.resize(cam, display.shape[1::-1]) * 255), cv2.COLORMAP_JET)
    overlay = cv2.addWeighted(cv2.cvtColor(display, cv2.COLOR_RGB2BGR), 0.55, heat, 0.45, 0)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True); cv2.imwrite(args.out, overlay)


if __name__ == "__main__": main()
