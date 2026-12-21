| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (≤20 kelime alıntı veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Hasta-bazlı bölme 2.822 ortak hastayı sıfırladı. | `retina-ai-v2/outputs/analiz/sizinti_analizi.json` | DOĞRU | `sizinti_analizi.json:22,35` |
| 2 | B3 seed 42/123 iç test ölçütleri. | `retina-ai-v2/outputs/b3/test_b3_seed42.json`; `test_b3_seed123.json` | DOĞRU | `test_b3_seed42.json:2-7`; `test_b3_seed123.json:2-7` |
| 3 | Beş modelli TTA test/APTOS/Messidor-2 sonuçları. | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`; `ensemble_sonuc_messidor.json` | DOĞRU | `ensemble_sonuc_aptos.json:238-260`; `ensemble_sonuc_messidor.json:238-260` |
| 4 | Doğrulamada öğrenilen eşiklerle QWK sonuçları. | Aynı iki topluluk sonuç dosyası; `retina-ai-v2/src/ensemble.py` | DOĞRU | `ensemble.py:76-84,107-108`; sonuçlar `:263-290` |
| 5 | Messidor-2, 1.744 görüntü ve Krause panel etiketlerini kullandı. | `messidor_dagilim.txt`; [14] = Krause ve ark.; `e5.txt` | DESTEKSİZ | `messidor_dagilim.txt:1`; `e5.txt:1` Messidor-2 bağlantısı kurmuyor. |
| 6 | Sistem meta veri, opset 17 ONNX ve CPU doğrulaması üretir. | `retina-ai-v2/src/export_onnx.py`; `retina-ai-v2/outputs/preprocess.json`; `outputs/model.onnx` | DOĞRU | `export_onnx.py:25-30,39-42`; `preprocess.json:1-22` |

Toplam: 6 cümle — 5 DOĞRU, 0 YANLIŞ, 1 DESTEKSİZ, 0 KAYNAK YOK.
