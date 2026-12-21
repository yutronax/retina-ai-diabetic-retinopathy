"""Renkli dış fundus görüntülerini eğitim verisinin biçimine yaklaştırır.

Eğitim verisi (Kaggle DR Balanced) gri tonlu, kontrastı artırılmış 512 px görüntülerden oluşur.
Dönüşüm: yeşil kanal -> retina bbox kırpma -> 512x512 -> CLAHE (clip 2.0, 8x8) -> 3 kanal.
Bu dönüşüm kaynak verinin üretim sürecinin TAHMİNİDİR; birebir aynısı değildir.

Kullanım: python -m src.harmonize_external --src <klasör> --dst <klasör>
"""

import argparse
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np

_CLAHE = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))


def harmonize(image_bgr: np.ndarray, size: int = 512, threshold: int = 10) -> np.ndarray:
    green = image_bgr[:, :, 1]
    ys, xs = np.where(green > threshold)
    if len(ys):
        green = green[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    green = _CLAHE.apply(cv2.resize(green, (size, size), interpolation=cv2.INTER_AREA))
    return cv2.merge([green, green, green])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", required=True); parser.add_argument("--dst", required=True)
    parser.add_argument("--size", type=int, default=512); args = parser.parse_args()
    dst = Path(args.dst); dst.mkdir(parents=True, exist_ok=True)
    files = [p for p in Path(args.src).iterdir() if p.suffix.lower() in {".png", ".jpg", ".jpeg"}]

    def run(path: Path):
        cv2.imwrite(str(dst / path.name), harmonize(cv2.imread(str(path)), args.size))

    with ThreadPoolExecutor(os.cpu_count() or 4) as pool:
        list(pool.map(run, files))
    print(f"{len(files)} görüntü -> {dst}")


if __name__ == "__main__":
    main()
