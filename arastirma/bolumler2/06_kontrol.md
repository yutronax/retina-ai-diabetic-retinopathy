# 06_orijinal.md kaynak denetimi

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (≤20 kelime alıntı veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Hazır eğitim: 34.792 görüntü, 10.314 hasta, 23.620 `_aug_` | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:4` |
| 2 | Hazır doğrulama: 9.940 görüntü, 5.334 hasta, 6.766 `_aug_`, 4.309 ortak hasta | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:10` |
| 3 | Hazır test: 4.971 görüntü, 3.374 hasta, 3.365 `_aug_`, 2.822 ortak hasta | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:16` |
| 4 | Yeni eğitim: 24.855 görüntü, 7.367 hasta | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:26` |
| 5 | Yeni doğrulama: 4.969 görüntü, 1.472 hasta, eğitimle kesişim 0 | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:27` |
| 6 | Yeni test: 4.968 görüntü, 1.475 hasta, eğitimle kesişim 0 | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:28` |
| 7 | Yeni üç hasta kesişiminin tamamı sıfır | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:35` |
| 8 | Seed 42 QWK, GA, makro-F1, GA ve sevk AUC değerleri | İç test ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/metrics.json:2` |
| 9 | Seed 42 MAE 0,5632; Brier 0,5344; ECE 0,0659 | İç test ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/metrics.json:4` |
| 10 | No_DR sınıf satırındaki altı ölçüt | Sınıf ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/per_class.csv:2` |
| 11 | Mild sınıf satırındaki altı ölçüt | Sınıf ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/per_class.csv:3` |
| 12 | Moderate sınıf satırındaki altı ölçüt | Sınıf ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/per_class.csv:4` |
| 13 | Severe sınıf satırındaki altı ölçüt | Sınıf ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/per_class.csv:5` |
| 14 | Proliferate_DR sınıf satırındaki altı ölçüt | Sınıf ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/per_class.csv:6` |
| 15 | Sınıf tablosunun per_class.csv'den alınması | Sınıf ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/per_class.csv:1` |
| 16 | İç test karışıklık matrisi şekli | Üretilmiş şekil | DOĞRU | `arastirma/sekiller/confusion_matrix.png` |
| 17 | İç test sevk ROC eğrisi şekli | Üretilmiş şekil | DOĞRU | `arastirma/sekiller/roc_referable.png` |
| 18 | İç test güvenilirlik grafiği | Üretilmiş şekil | DOĞRU | `arastirma/sekiller/reliability.png` |
| 19 | Ham APTOS ölçütlerinin tamamı | Harici ölçütler | DOĞRU | `retina-ai-v2/outputs/external/metrics_ham.json:2` |
| 20 | Uyumlu APTOS ölçütlerinin tamamı | Harici ölçütler | DOĞRU | `retina-ai-v2/outputs/external/metrics_uyumlu.json:2` |
| 21 | Ham ve uyumlu sonuç dosyalarının belirtilmesi | Harici ölçütler | DOĞRU | `retina-ai-v2/outputs/external/metrics_ham.json:2` |
| 22 | Ham APTOS matrisinin yönü ve 25 hücresi | Ham APTOS matrisi | DOĞRU | `retina-ai-v2/outputs/external/metrics_ham.json:8` |
| 23 | Uyumlu APTOS matrisinin 25 hücresi | Uyumlu APTOS matrisi | DOĞRU | `retina-ai-v2/outputs/external/metrics_uyumlu.json:8` |
| 24 | APTOS ham/uyumlu ölçüt şekli | Üretilmiş şekil | DOĞRU | `arastirma/sekiller/aptos_uyum.png` |
| 25 | Uyumlu APTOS karışıklık matrisi şekli | Üretilmiş şekil | DOĞRU | `arastirma/sekiller/aptos_cm.png` |
| 26 | Messidor-2: 1.744 görüntü ve 1.017/270/347/75/35 dağılımı | Messidor dağılımı | DOĞRU | `retina-ai-v2/outputs/ensemble/messidor_dagilim.txt:1` |
| 27 | Etiketlerin Krause panelinden alınıp Kaggle'da CC0 yayımlanması [14] | Krause özeti; kaynakça [14] | DESTEKSİZ | Özet panel yöntemini verir; Messidor/Kaggle/CC0 bağlantısını vermez: `arastirma/kaynaklar/e5.txt:1` |
| 28 | Görüntülerin ADCIS Messidor-2'nin `xyaustin/messidor2` kopyasından alınması | Yerel kaynak yok | DESTEKSİZ | Depoda Kaggle veri sayfası ya da indirme kaydı yok. |
| 29 | Yeşil kanal, eşik 10, kırpma, 512 ve CLAHE | Uyumlaştırma kodu | DOĞRU | `retina-ai-v2/src/harmonize_external.py:18` |
| 30 | Sevk: gerçek derece ≥2; olasılık p2+p3+p4 | Ölçüt kodu | DOĞRU | `retina-ai-v2/src/utils.py:76` |
| 31 | Gulshan'ın RDR tanımı orta+ DR, sevk DME veya ikisi [2] | Gulshan özeti; kaynakça [2] | DOĞRU | “moderate and worse diabetic retinopathy, referable diabetic macular edema, or both” |
| 32 | B0 seed 42 iç test ve APTOS satırındaki dokuz değer | Seed 42 çıktıları | DOĞRU | `retina-ai-v2/outputs/logs/metrics.json:2`; `external/metrics_uyumlu.json:2` |
| 33 | B0 seed 123 iç test ve APTOS satırındaki dokuz değer | Seed 123 çıktıları | DOĞRU | `retina-ai-v2/outputs/seeds/test_123.json:2`; `aptos_123/metrics.json:2` |
| 34 | B0 seed 456 iç test ve APTOS satırındaki dokuz değer | Seed 456 çıktıları | DOĞRU | `retina-ai-v2/outputs/seeds/test_456.json:2`; `aptos_456/metrics.json:2` |
| 35 | B0 çoklu-seed değerlerinin belirtilen dosyalardan alınması | Seed çıktı dosyaları | DOĞRU | `test_123.json:2`; `test_456.json:2`; `aptos_123/metrics.json:2`; `aptos_456/metrics.json:2` |
| 36 | Çoklu-seed ölçüt şekli | Üretilmiş şekil | DOĞRU | `arastirma/sekiller/coklu_seed.png` |
| 37 | B3 seed 42 satırındaki altı değer | B3 test çıktısı | DOĞRU | `retina-ai-v2/outputs/b3/test_b3_seed42.json:2` |
| 38 | B3 seed 123 satırındaki altı değer | B3 test çıktısı | DOĞRU | `retina-ai-v2/outputs/b3/test_b3_seed123.json:2` |
| 39 | B3 değerlerinin iki test dosyasından alınması | B3 test çıktıları | DOĞRU | `test_b3_seed42.json:2`; `test_b3_seed123.json:2` |
| 40 | B3 eğitim geçmişleri 8 ve 7 epoch kaydeder | B3 geçmişleri | DOĞRU | `logs_s42/history.json:171`; `logs_s123/history.json:147` |
| 41 | Topluluk tablosu `tek:seed42` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:3`; `ensemble_sonuc_messidor.json:3` |
| 42 | `tek:seed123` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:28`; `ensemble_sonuc_messidor.json:28` |
| 43 | `tek:seed456` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:53`; `ensemble_sonuc_messidor.json:53` |
| 44 | `tek:b3s42` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:78`; `ensemble_sonuc_messidor.json:78` |
| 45 | `tek:b3s123` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:103`; `ensemble_sonuc_messidor.json:103` |
| 46 | `B0x3` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:128`; `ensemble_sonuc_messidor.json:128` |
| 47 | `B0x3+eşik` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:153`; `ensemble_sonuc_messidor.json:153` |
| 48 | `B3x2` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:183`; `ensemble_sonuc_messidor.json:183` |
| 49 | `B3x2+eşik` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:208`; `ensemble_sonuc_messidor.json:208` |
| 50 | `tümü5` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:238`; `ensemble_sonuc_messidor.json:238` |
| 51 | `tümü5+eşik` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:263`; `ensemble_sonuc_messidor.json:263` |
| 52 | `tek:seed42+eşik` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:373`; `ensemble_sonuc_messidor.json:373` |
| 53 | `tek:seed123+eşik` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:403`; `ensemble_sonuc_messidor.json:403` |
| 54 | `tek:seed456+eşik` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:433`; `ensemble_sonuc_messidor.json:433` |
| 55 | `tek:b3s42+eşik` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:463`; `ensemble_sonuc_messidor.json:463` |
| 56 | `tek:b3s123+eşik` satırındaki 12 değer | APTOS/Messidor topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:493`; `ensemble_sonuc_messidor.json:493` |
| 57 | `tümü5`, TTA'lı beş modeldir ve `topluluk+TTA` ile aynıdır | Topluluk çıktıları/kodu | DOĞRU | `ensemble_sonuc_aptos.json:238,318`; `retina-ai-v2/src/ensemble.py:127` |
| 58 | Topluluk tablosunun iki JSON dosyasından alınması | Topluluk çıktıları | DOĞRU | `ensemble_sonuc_aptos.json:3`; `ensemble_sonuc_messidor.json:3` |
| 59 | Eşik, olasılıkları değiştirmediği için eşikli/eşiksiz AUC aynıdır | Topluluk kodu | DOĞRU | `retina-ai-v2/src/ensemble.py:107-114` |

Toplam 59 cümle/denetim birimi: 57 DOĞRU, 0 YANLIŞ, 2 DESTEKSİZ, 0 KAYNAK YOK.
