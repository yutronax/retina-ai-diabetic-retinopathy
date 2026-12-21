"""Frontend'i ve /predict endpoint'ini sunan küçük web sunucusu.

Kullanım:
    python -m src.api                                   # varsayılan: data/best_model.pt
    python -m src.api --checkpoint outputs/checkpoints/best_model.pt --port 8000

Sonra tarayıcıda http://localhost:8000 adresini açın.
"""

import argparse
import io
from pathlib import Path

import torch
import uvicorn
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from PIL import Image, UnidentifiedImageError

from src.dataset import build_transforms
from src.model import build_model
from src.utils import get_device, load_config

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend" / "index.html"


def load_predictor(checkpoint_path: str, config_path: str):
    device = get_device()
    # weights_only=True: checkpoint içindeki pickle kod çalıştıramaz, sadece tensör ve basit tipler yüklenir.
    checkpoint = torch.load(checkpoint_path, map_location=device, weights_only=True)

    # Mimariyi ve görüntü boyutunu öncelikle checkpoint'e kaydedilen config'ten al:
    # model hangi ayarla eğitildiyse onunla kurulur.
    cfg = checkpoint.get("config") or load_config(config_path)
    classes = checkpoint["classes"]

    model = build_model(cfg["model"]["arch"], len(classes), pretrained=False)
    model.load_state_dict(checkpoint["model_state"])
    model.to(device).eval()

    # Eğitimdeki ön işleme (renk uyumlama, kırpma, Ben Graham) çıkarımda da aynen uygulanmalı.
    transform = build_transforms(
        cfg["data"]["image_size"], train=False, preprocess_config=cfg.get("preprocess")
    )
    print(f"Model yüklendi: {cfg['model']['arch']} | sınıflar: {classes} | cihaz: {device}")
    return model, transform, classes, device


def create_app(checkpoint_path: str, config_path: str) -> FastAPI:
    model, transform, classes, device = load_predictor(checkpoint_path, config_path)
    app = FastAPI(title="RETINA-AI")

    @app.get("/")
    def index():
        return FileResponse(FRONTEND)

    @app.post("/predict")
    async def predict(file: UploadFile = File(...)):
        data = await file.read()
        try:
            image = Image.open(io.BytesIO(data)).convert("RGB")
        except UnidentifiedImageError:
            raise HTTPException(status_code=400, detail="Dosya bir görüntü olarak okunamadı.")

        tensor = transform(image).unsqueeze(0).to(device)
        with torch.no_grad():
            probs = torch.softmax(model(tensor), dim=1).squeeze(0).cpu().tolist()

        best = max(range(len(classes)), key=lambda i: probs[i])
        return {
            "prediction": classes[best],
            "confidence": probs[best],
            "probabilities": dict(zip(classes, probs)),
        }

    return app


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--checkpoint", default="data/best_model.pt")
    parser.add_argument("--config", default="configs/config.yaml")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    app = create_app(args.checkpoint, args.config)
    uvicorn.run(app, host=args.host, port=args.port)


if __name__ == "__main__":
    main()
