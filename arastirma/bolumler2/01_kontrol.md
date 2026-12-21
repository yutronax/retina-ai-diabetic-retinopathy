## Özet kaynak denetimi

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (≤20 kelime alıntı veya dosya:satır) |
|---:|---|---|---|---|
| 1 | EfficientNet-B0/B3 ile beş DR derecesi | `retina-ai-v2/src/model.py`; `retina-ai-v2/configs/config_gpu.yaml`; `retina-ai-v2/configs/config_b3_ordinal.yaml` | DOĞRU | `model.py:6,16`; `config_gpu.yaml:7,16`; `config_b3_ordinal.yaml:7,16` |
| 2 | Hasta kimliğiyle yaklaşık %70/%15/%15 bölme | `retina-ai-v2/src/prepare_data.py` | DOĞRU | `prepare_data.py:52-55,91-102,147-150` |
| 3 | Görüntü/hasta sayıları ve sıfır örtüşme | `retina-ai-v2/outputs/analiz/sizinti_analizi.json` | DOĞRU | `sizinti_analizi.json:24-39` |
| 4 | B3, aynı hasta bölmesiyle Kaggle GPU'da eğitildi | `retina-ai-v2/configs/split_manifest.csv` | DESTEKSİZ | Manifest bölmeyi listeler; B3 kullanımı ve Kaggle GPU eğitim ortamını kaydetmez. |
| 5 | B3 seed 42/123 iç test ölçütleri | `retina-ai-v2/outputs/b3/test_b3_seed42.json`; `retina-ai-v2/outputs/b3/test_b3_seed123.json` | DOĞRU | `test_b3_seed42.json:2-7`; `test_b3_seed123.json:2-7` |
| 6 | Beş modelli TTA/eşik QWK'ları; Messidor-2 sevk ROC-AUC'si | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json`; `retina-ai-v2/src/utils.py` | DOĞRU | `ensemble_sonuc_aptos.json:318-365`; `ensemble_sonuc_messidor.json:318-367`; `utils.py:76-80` |

Not: Numaralı kaynakça atfı yoktur; dosya yolu atıfları ilgili yerel kaynakları göstermektedir.

Toplam: 6 cümle; DOĞRU: 5; YANLIŞ: 0; DESTEKSİZ: 1; KAYNAK YOK: 0.
