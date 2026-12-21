## Özet — Kaynak Denetimi

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (kaynaktan kısa alıntı ≤20 kelime veya dosya:satır) |
|---:|---|---|---|---|
| 1 | DR derecelendirmesi; sıralı sınıflar, azınlık evreleri, etiket belirsizliği ve cihaz farkları nedeniyle güçtür. | Atıf verilmemiş | DESTEKSİZ | Cümlede kaynak gösterilmemiş; verilen sistem dosyaları bu genel alan iddiasını kanıtlamaz. |
| 2 | Beş sınıflı, EfficientNet-B0 tabanlı sistem sunulmaktadır. | Sistem yapılandırması ve kod | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:6-7,16`; `retina-ai-v2/src/model.py:6-12` |
| 3 | Sistem ImageNet ön-eğitimi, çevrim içi artırma, sınıf ağırlıklı çapraz entropi ve hasta gruplu bölme kullanır. | Sistem yapılandırması ve kod | DOĞRU | `config_gpu.yaml:17,25`; `dataset.py:40-49`; `train.py:20-23,81-82`; `prepare_data.py:77-103` |
| 4 | Kimliği çıkarılamayan örnekte varsayılan davranış işlemi durdurmaktır. | Sistem yapılandırması ve kod | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:2-3`; `retina-ai-v2/src/prepare_data.py:106-115` |
| 5 | Model seçimi doğrulama QWK değerine göre yapılır. | Sistem yapılandırması ve kod | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:19-20`; `retina-ai-v2/src/train.py:92-106` |
| 6 | Değerlendirme hattı QWK, makro-F1, sevk edilebilir DR ROC-AUC, MAE, sınıf ve kalibrasyon ölçütleri ile hasta bootstrap GA üretir. | Değerlendirme kodu | DOĞRU | `retina-ai-v2/src/utils.py:63-81,85-105,109-132`; `retina-ai-v2/src/evaluate.py:111-124` |
| 7 | Tam ölçekli eğitim çıktıları olmadığından performans bildirilmemiştir. | Deney çıktıları | YANLIŞ | `retina-ai-v2/outputs/logs/metrics.json:2-7`; `outputs/seeds/test_123.json:2-7`; `outputs/seeds/test_456.json:2-7` |
| 8 | Sistem klinik kullanıma yönelik değildir ve araştırma prototipidir. | Atıf veya sistem belgesi verilmemiş | DESTEKSİZ | Kod ve metrik dosyaları sistemin amaçlanan kullanımını ya da düzenleyici statüsünü tanımlamaz. |

