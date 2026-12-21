## 5. Deney ve Sonuçlar

### 5.1. Veri sızıntısı analizi

| Bölüm/karşılaştırma | Görüntü | Hasta | `_aug_` kopyası | Eğitimle ortak hasta |
|---|---:|---:|---:|---:|
| Hazır eğitim | 34.792 | 10.314 | 23.620 | — |
| Hazır doğrulama | 9.940 | 5.334 | 6.766 | 4.309 |
| Hazır test | 4.971 | 3.374 | 3.365 | 2.822 |
| Yeni eğitim | 24.855 | 7.367 | — | — |
| Yeni doğrulama | 4.969 | 1.472 | — | 0 |
| Yeni test | 4.968 | 1.475 | — | 0 |

Yeni eğitim–test, eğitim–doğrulama ve doğrulama–test hasta kesişimlerinin üçü de sıfırdır (`retina-ai-v2/outputs/analiz/sizinti_analizi.json`).

### 5.2. Seed 42 iç test sonuçları

Seed 42 modelinin iç test QWK'si 0,7770 (%95 hasta-bootstrap GA 0,7448–0,8056), makro-F1'i 0,6028 (0,5719–0,6326) ve sevk edilebilir DR ROC-AUC'si 0,9084'tür (0,8903–0,9239) (`retina-ai-v2/outputs/logs/metrics.json`). Derece-MAE 0,5632, Brier 0,5344 ve ECE 0,0659'dur (`retina-ai-v2/outputs/logs/metrics.json`).

| Sınıf | Precision | Recall | Özgüllük | F1 | One-vs-rest AUC | Destek |
|---|---:|---:|---:|---:|---:|---:|
| No_DR | 0,5311 | 0,7430 | 0,8347 | 0,6194 | 0,8928 | 1.000 |
| Mild | 0,5591 | 0,4923 | 0,9057 | 0,5235 | 0,8436 | 971 |
| Moderate | 0,5230 | 0,4670 | 0,8926 | 0,4934 | 0,8285 | 1.000 |
| Severe | 0,6736 | 0,6116 | 0,9254 | 0,6411 | 0,8828 | 999 |
| Proliferate_DR | 0,7702 | 0,7054 | 0,9471 | 0,7364 | 0,9334 | 998 |

Tablodaki değerler `retina-ai-v2/outputs/logs/per_class.csv` dosyasından alınmıştır.

![Şekil 1. İç test karışıklık matrisi](sekiller/confusion_matrix.png)

![Şekil 2. İç test sevk edilebilir DR ROC eğrisi](sekiller/roc_referable.png)

![Şekil 3. İç test güvenilirlik grafiği](sekiller/reliability.png)

### 5.3. APTOS ham ve uyumlu değerlendirme

| Girdi | QWK | Makro-F1 | Derece-MAE | Brier | ECE | Sevk edilebilir ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Ham APTOS | −0,1745 | 0,1461 | 1,3790 | 0,8578 | 0,2151 | 0,5386 |
| Uyumlu APTOS | 0,8367 | 0,4017 | 0,4317 | 0,5694 | 0,1136 | 0,9582 |

Ham sonuçlar `retina-ai-v2/outputs/external/metrics_ham.json`, uyumlu sonuçlar `retina-ai-v2/outputs/external/metrics_uyumlu.json` dosyasındandır.

Ham APTOS karışıklık matrisi, satırlar gerçek ve sütunlar tahmin edilen 0–4 dereceler olmak üzere şöyledir (`retina-ai-v2/outputs/external/metrics_ham.json`):

| Gerçek \ Tahmin | 0 | 1 | 2 | 3 | 4 |
|---:|---:|---:|---:|---:|---:|
| 0 | 816 | 710 | 163 | 29 | 87 |
| 1 | 255 | 92 | 18 | 1 | 4 |
| 2 | 781 | 99 | 95 | 4 | 20 |
| 3 | 150 | 11 | 28 | 0 | 4 |
| 4 | 243 | 25 | 18 | 0 | 9 |

Uyumlu APTOS karışıklık matrisi şöyledir (`retina-ai-v2/outputs/external/metrics_uyumlu.json`):

| Gerçek \ Tahmin | 0 | 1 | 2 | 3 | 4 |
|---:|---:|---:|---:|---:|---:|
| 0 | 1.772 | 1 | 32 | 0 | 0 |
| 1 | 67 | 0 | 219 | 83 | 1 |
| 2 | 20 | 0 | 343 | 633 | 3 |
| 3 | 1 | 0 | 28 | 149 | 15 |
| 4 | 13 | 0 | 78 | 128 | 76 |

![Şekil 4. APTOS ham ve uyumlu ön işleme ölçütleri](sekiller/aptos_uyum.png)

![Şekil 5. Uyumlu APTOS karışıklık matrisi](sekiller/aptos_cm.png)

### 5.4. Messidor-2 dış doğrulama verisi

Messidor-2 değerlendirmesi 1.744 derecelendirilebilir görüntü içerir; derece 0–4 dağılımı sırasıyla 1.017, 270, 347, 75 ve 35'tir (`retina-ai-v2/outputs/ensemble/messidor_dagilim.txt`). Etiketler Krause ve arkadaşlarının 2018 uzman paneli kararlarından alınmış, Kaggle `google-brain/messidor2-dr-grades` veri kümesinde CC0 lisansıyla yayımlanmıştır [14]. Görüntüler, özgün ADCIS Messidor-2 veri kümesinin Kaggle `xyaustin/messidor2` kopyasından alınmıştır. APTOS'ta kullanılan biçim uyumu Messidor-2'ye de uygulanmış; yeşil kanal seçilmiş, eşik 10 üzerindeki retina alanı kırpılmış, görüntü 512 × 512 boyutuna getirilmiş ve CLAHE uygulanmıştır (`retina-ai-v2/src/harmonize_external.py`). Bu çalışmada sevk edilebilir DR, gerçek derecenin 2 veya üzerinde olması; sevk olasılığı ise 2, 3 ve 4. sınıf olasılıklarının toplamı olarak tanımlanır (`retina-ai-v2/src/utils.py`). Gulshan ve arkadaşlarının Messidor-2 sevk edilebilir DR tanımı orta veya daha ileri DR, sevk edilebilir diyabetik maküla ödemi ya da her ikisini içerir [2].

### 5.5. B0 ve B3 çoklu seed sonuçları

| Seed | İç test QWK | Makro-F1 | Derece-MAE | Brier | ECE | Sevk ROC-AUC | Uyumlu APTOS QWK | Makro-F1 | Sevk ROC-AUC |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 42 | 0,7770 | 0,6028 | 0,5632 | 0,5344 | 0,0659 | 0,9084 | 0,8367 | 0,4017 | 0,9582 |
| 123 | 0,7926 | 0,6037 | 0,5326 | 0,5402 | 0,1388 | 0,9178 | 0,8425 | 0,4697 | 0,9622 |
| 456 | 0,7952 | 0,5998 | 0,5378 | 0,5318 | 0,0659 | 0,9128 | 0,8433 | 0,4752 | 0,9671 |

Seed 42 iç ve APTOS değerleri sırasıyla `retina-ai-v2/outputs/logs/metrics.json` ile `retina-ai-v2/outputs/external/metrics_uyumlu.json`; diğer değerler `retina-ai-v2/outputs/seeds/test_123.json`, `test_456.json`, `aptos_123/metrics.json` ve `aptos_456/metrics.json` dosyalarındandır.

![Şekil 6. Seed 42, 123 ve 456 için iç test ve APTOS ölçütleri](sekiller/coklu_seed.png)

EfficientNet-B3 sonuçları şöyledir:

| Seed | İç test QWK | Makro-F1 | Derece-MAE | Brier | ECE | Sevk ROC-AUC |
|---:|---:|---:|---:|---:|---:|---:|
| 42 | 0,798 | 0,612 | 0,520 | 0,539 | 0,103 | 0,920 |
| 123 | 0,805 | 0,606 | 0,520 | 0,524 | 0,071 | 0,923 |

Değerler `retina-ai-v2/outputs/b3/test_b3_seed42.json` ve `retina-ai-v2/outputs/b3/test_b3_seed123.json` dosyalarındandır. Eğitim geçmişleri seed 42 için sekiz, seed 123 için yedi epoch kaydeder (`retina-ai-v2/outputs/b3/logs_s42/history.json`; `retina-ai-v2/outputs/b3/logs_s123/history.json`).

### 5.6. Topluluk, TTA ve eşik sonuçları

| Varyant | Test QWK | Test F1 | Test AUC | Test doğr. | APTOS QWK | APTOS F1 | APTOS AUC | APTOS doğr. | Messidor-2 QWK | Messidor-2 F1 | Messidor-2 AUC | Messidor-2 doğr. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tek:seed42 | 0,777 | 0,603 | 0,908 | 0,605 | 0,837 | 0,402 | 0,958 | 0,639 | 0,653 | 0,468 | 0,920 | 0,691 |
| tek:seed123 | 0,792 | 0,605 | 0,918 | 0,606 | 0,843 | 0,470 | 0,962 | 0,687 | 0,685 | 0,502 | 0,930 | 0,693 |
| tek:seed456 | 0,795 | 0,600 | 0,913 | 0,600 | 0,843 | 0,475 | 0,967 | 0,721 | 0,562 | 0,434 | 0,907 | 0,663 |
| tek:b3s42 | 0,798 | 0,613 | 0,920 | 0,612 | 0,849 | 0,447 | 0,966 | 0,667 | 0,761 | 0,536 | 0,942 | 0,732 |
| tek:b3s123 | 0,805 | 0,606 | 0,923 | 0,614 | 0,843 | 0,437 | 0,965 | 0,650 | 0,728 | 0,475 | 0,945 | 0,705 |
| B0x3 | 0,814 | 0,628 | 0,926 | 0,627 | 0,863 | 0,464 | 0,966 | 0,705 | 0,650 | 0,483 | 0,935 | 0,694 |
| B0x3+eşik | 0,836 | 0,553 | 0,926 | 0,561 | 0,858 | 0,490 | 0,966 | 0,658 | 0,669 | 0,416 | 0,935 | 0,657 |
| B3x2 | 0,813 | 0,628 | 0,929 | 0,629 | 0,863 | 0,443 | 0,968 | 0,668 | 0,765 | 0,530 | 0,950 | 0,729 |
| B3x2+eşik | 0,836 | 0,510 | 0,929 | 0,523 | 0,852 | 0,436 | 0,968 | 0,608 | 0,784 | 0,471 | 0,950 | 0,681 |
| tümü5 | 0,820 | 0,640 | 0,932 | 0,640 | 0,869 | 0,464 | 0,968 | 0,698 | 0,700 | 0,505 | 0,950 | 0,716 |
| tümü5+eşik | 0,841 | 0,514 | 0,932 | 0,530 | 0,856 | 0,458 | 0,968 | 0,623 | 0,740 | 0,438 | 0,950 | 0,664 |
| tek:seed42+eşik | 0,813 | 0,487 | 0,908 | 0,504 | 0,822 | 0,396 | 0,958 | 0,554 | 0,710 | 0,459 | 0,920 | 0,637 |
| tek:seed123+eşik | 0,820 | 0,565 | 0,918 | 0,570 | 0,855 | 0,534 | 0,962 | 0,711 | 0,690 | 0,454 | 0,930 | 0,665 |
| tek:seed456+eşik | 0,821 | 0,501 | 0,913 | 0,517 | 0,854 | 0,503 | 0,967 | 0,681 | 0,596 | 0,409 | 0,907 | 0,641 |
| tek:b3s42+eşik | 0,818 | 0,492 | 0,920 | 0,509 | 0,840 | 0,410 | 0,966 | 0,577 | 0,781 | 0,498 | 0,942 | 0,671 |
| tek:b3s123+eşik | 0,821 | 0,488 | 0,923 | 0,507 | 0,844 | 0,459 | 0,965 | 0,626 | 0,765 | 0,447 | 0,945 | 0,659 |

`tümü5` satırı TTA içeren beş modelli topluluktur; kaynak dosyalardaki `topluluk+TTA` satırıyla aynı değerleri taşır. Tablodaki bütün değerler `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json` ve `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json` dosyalarındandır. Eşik uygulaması olasılıkları değiştirmediği için aynı varyantın eşikli ve eşiksiz ROC-AUC değerleri aynıdır (`retina-ai-v2/src/ensemble.py`).

