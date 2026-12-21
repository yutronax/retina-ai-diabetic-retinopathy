## Ek A. Yeniden Üretilebilirlik: Dosya ve Yapılandırma Eşlemesi

**Tablo A1.** Ana metindeki yöntem ve bulguların dosya eşlemesi

| İçerik | Dosya/yapılandırma |
|---|---|
| Model mimarileri | `retina-ai-v2/src/model.py` |
| B0 ve B3 yapılandırmaları | `retina-ai-v2/configs/config_gpu.yaml`; `retina-ai-v2/configs/config_b3_ordinal.yaml` |
| Hasta düzeyinde bölme | `retina-ai-v2/src/prepare_data.py` |
| Veri kümesi ve dönüşümler | `retina-ai-v2/src/dataset.py` |
| Ön işleme ve renk uyumu | `retina-ai-v2/src/preprocess.py`; `retina-ai-v2/src/harmonize_external.py`; `retina-ai-v2/outputs/preprocess.json` |
| Eğitim ve kayıp | `retina-ai-v2/src/train.py`; `retina-ai-v2/outputs/logs_gpu/history.json` |
| Ölçütler ve bootstrap | `retina-ai-v2/src/utils.py`; `retina-ai-v2/src/evaluate.py` |
| Topluluk, TTA ve eşikler | `retina-ai-v2/src/ensemble.py`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json` |
| Sızıntı analizi | `retina-ai-v2/outputs/analiz/sizinti_analizi.json` |
| İç test ölçütleri | `retina-ai-v2/outputs/logs/metrics.json`; `retina-ai-v2/outputs/logs/per_class.csv` |
| B0 çoklu tohum | `retina-ai-v2/outputs/seeds/test_123.json`; `retina-ai-v2/outputs/seeds/test_456.json`; `retina-ai-v2/outputs/seeds/aptos_123/metrics.json`; `retina-ai-v2/outputs/seeds/aptos_456/metrics.json` |
| B3 çoklu tohum | `retina-ai-v2/outputs/b3/test_b3_seed42.json`; `retina-ai-v2/outputs/b3/test_b3_seed123.json`; `retina-ai-v2/outputs/b3/logs_s42/history.json`; `retina-ai-v2/outputs/b3/logs_s123/history.json` |
| APTOS ham ve uyumlu değerlendirme | `retina-ai-v2/outputs/external/metrics_ham.json`; `retina-ai-v2/outputs/external/metrics_uyumlu.json` |
| Messidor-2 dağılımı | `retina-ai-v2/outputs/ensemble/messidor_dagilim.txt` |
| Grad-CAM | `retina-ai-v2/src/gradcam.py` |
| Model dışa aktarma | `retina-ai-v2/src/export_onnx.py` |

Kod düzeyindeki sınıf ve alan adları ana metinden çıkarılmıştır. Sınıf sırasını denetleyen yükleyici `OrderedImageFolder`, omurga dondurma alanı `requires_grad`, bölme hatası `ValueError`, eksik kimlikte görüntü düzeyine dönüş seçeneği `warn_fallback` ve dışa aktarma giriş/çıkış adları `image`/`probabilities` olarak uygulanmıştır.
