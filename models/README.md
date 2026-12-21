# Eğitilmiş modeller

| Dosya | Mimari | Giriş | Tohum |
|---|---|---|---|
| b0_seed42.pt, b0_seed123.pt, b0_seed456.pt | EfficientNet-B0 (configs/config_gpu.yaml) | 384 px | 42/123/456 |
| b3_seed42.pt, b3_seed123.pt | EfficientNet-B3 + sıra-duyarlı kayıp (configs/config_b3_ordinal.yaml) | 448 px | 42/123 |

Topluluk değerlendirmesi: `python -m src.ensemble analiz --checkpoints models/*.pt ...`
