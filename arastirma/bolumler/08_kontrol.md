## 7. Sonuç — kaynak denetimi

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (kaynaktan kısa alıntı ≤20 kelime veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Beş sınıflı DR derecelendirmesi için EfficientNet-B0 tabanlı, tekrarlanabilir bir araştırma hattı tanımlanmıştır. | Kod ve yapılandırma | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:1-7,15-18`; `retina-ai-v2/src/model.py:5-13`; çoklu tohum çalıştırması: `retina-ai-v2/src/train.py:116-126` |
| 2 | Hat; klinik sınıf sırasını, hasta bazlı bölmeyi, eksik kimlikte güvenli davranışı, sınıf ağırlıklı kaybı ve QWK ile checkpoint seçimini içerir. | Kod, yapılandırma ve bölme manifestosu | DOĞRU | Sınıf sırası: `src/dataset.py:9-33`; grup bölmesi: `src/prepare_data.py:77-103`; eksik kimlikte hata: `src/prepare_data.py:106-114`; ağırlık ve seçim: `src/train.py:20-23,81-82,92-106` |
| 3 | Test hattı QWK, makro-F1, sevk edilebilir DR ROC-AUC, sınıf bazlı ölçütler, kalibrasyon ve hasta düzeyinde güven aralıkları üretir. | Kod ve ölçüm çıktıları | DOĞRU | `retina-ai-v2/src/utils.py:42-105,109-133`; `retina-ai-v2/src/evaluate.py:111-120`; çıktı: `retina-ai-v2/outputs/logs/metrics.json:2-23` |
| 4 | Tam eğitim sonuçları ve bağımsız dış doğrulama mevcut değildir. | Test ve APTOS ölçüm dosyaları | YANLIŞ | Test sonuçları: `outputs/logs/metrics.json:2-23`; APTOS sonuçları: `outputs/external/metrics_uyumlu.json:2-7`; ayrıca `outputs/seeds/aptos_123/metrics.json:2-7` ve `aptos_456/metrics.json:2-7` |
| 5 | Bu nedenle model üstünlüğü, klinik yarar veya gerçek kullanım uygunluğu ileri sürülemez. | Kaynak/ölçüm yok | DESTEKSİZ | Karşılaştırmalı üstünlük, klinik yarar veya gerçek kullanım uygunluğunu doğrudan sınayan bir sonuç verilmemiştir. |
| 6 | Sonraki çalışmalar yüksek çözünürlük, ordinal öğrenme, kalite kontrolü, açıklanabilirlik ve çok merkezli dış doğrulamaya odaklanmalıdır. | Kaynak/ölçüm yok | DESTEKSİZ | Bölümde atıf yoktur; verilen kod ve metrikler bu normatif araştırma önerisini doğrulamaz. |

