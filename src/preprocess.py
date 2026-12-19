"""Configurable fundus-image preprocessing shared by training and inference."""

from __future__ import annotations

import cv2
import numpy as np
from PIL import Image


DEFAULT_PREPROCESS = {
    "crop": False,
    "method": "none",
    "crop_threshold": 10,
    "ben_graham_sigma": 10.0,
    "clahe_clip_limit": 2.0,
    "clahe_tile_grid_size": 8,
    # Eğitim verisi gri tonlu + CLAHE'li. Renkli girdi bu biçime çevrilir (gri girdide etkisiz).
    "harmonize_color": True,
    "harmonize_size": 512,
    "color_threshold": 8.0,
}


def normalize_preprocess_config(config: dict | None) -> dict:
    result = dict(DEFAULT_PREPROCESS)
    result.update(config or {})
    if result["method"] not in {"none", "ben_graham", "clahe"}:
        raise ValueError("preprocess.method must be none, ben_graham, or clahe")
    return result


def crop_retina(image: np.ndarray, threshold: int = 10) -> np.ndarray:
    """Crop the bounding box of non-black retinal content."""
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    mask = gray > int(threshold)
    contours, _ = cv2.findContours(mask.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return image
    x, y, width, height = cv2.boundingRect(max(contours, key=cv2.contourArea))
    return image[y : y + height, x : x + width]


def ben_graham(image: np.ndarray, sigma: float = 10.0) -> np.ndarray:
    """Apply the common Ben Graham local illumination correction."""
    sigma = max(float(sigma), 0.1)
    blurred = cv2.GaussianBlur(image, (0, 0), sigmaX=sigma, sigmaY=sigma)
    return cv2.addWeighted(image, 4.0, blurred, -4.0, 128.0)


def clahe_lab(image: np.ndarray, clip_limit: float = 2.0, tile_grid_size: int = 8) -> np.ndarray:
    lab = cv2.cvtColor(image, cv2.COLOR_RGB2LAB)
    lightness, a_channel, b_channel = cv2.split(lab)
    clahe = cv2.createCLAHE(
        clipLimit=float(clip_limit),
        tileGridSize=(int(tile_grid_size), int(tile_grid_size)),
    )
    enhanced = cv2.merge((clahe.apply(lightness), a_channel, b_channel))
    return cv2.cvtColor(enhanced, cv2.COLOR_LAB2RGB)


def is_color(image: np.ndarray, threshold: float = 8.0) -> bool:
    """Kanallar arası ortalama mutlak fark eşikten büyükse görüntü renklidir."""
    rgb = image.astype(np.int16)
    return float(np.abs(rgb[:, :, 0] - rgb[:, :, 1]).mean() + np.abs(rgb[:, :, 1] - rgb[:, :, 2]).mean()) / 2 > threshold


def harmonize_color(image: np.ndarray, size: int = 512, threshold: int = 10) -> np.ndarray:
    """Renkli RGB fundus -> yeşil kanal, retina kırpma, size px, CLAHE(2.0, 8x8), 3 kanal."""
    green = image[:, :, 1]
    ys, xs = np.where(green > threshold)
    if len(ys):
        green = green[ys.min() : ys.max() + 1, xs.min() : xs.max() + 1]
    green = cv2.resize(np.ascontiguousarray(green), (size, size), interpolation=cv2.INTER_AREA)
    green = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(green)
    return np.stack([green, green, green], axis=2)


def preprocess_image(image: Image.Image, config: dict | None = None) -> Image.Image:
    cfg = normalize_preprocess_config(config)
    array = np.asarray(image.convert("RGB"), dtype=np.uint8)
    if cfg["harmonize_color"] and is_color(array, cfg["color_threshold"]):
        array = harmonize_color(array, int(cfg["harmonize_size"]), cfg["crop_threshold"])
    if cfg["crop"]:
        array = crop_retina(array, cfg["crop_threshold"])
    if cfg["method"] == "ben_graham":
        array = ben_graham(array, cfg["ben_graham_sigma"])
    elif cfg["method"] == "clahe":
        array = clahe_lab(array, cfg["clahe_clip_limit"], cfg["clahe_tile_grid_size"])
    return Image.fromarray(array)


class FundusPreprocess:
    def __init__(self, config: dict | None = None):
        self.config = normalize_preprocess_config(config)

    def __call__(self, image: Image.Image) -> Image.Image:
        return preprocess_image(image, self.config)
