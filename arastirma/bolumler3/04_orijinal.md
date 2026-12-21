## 3. Bulgular

### 3.1. Veri Sızıntısı Analizi

Hazır test bölümündeki 3.374 hastanın 2.822'si eğitim bölümünde de bulundu; 4.971 test görüntüsünün 3.365'i artırılmış kopya olarak sayıldı. Yeniden oluşturulan eğitim–test, eğitim–doğrulama ve doğrulama–test hasta kesişimlerinin tümü sıfırdı (Tablo 3).

**Tablo 3.** Hazır ve yeniden oluşturulan veri bölümlerinin sızıntı analizi

| Bölüm | Görüntü | Hasta | Artırılmış görüntü | Eğitimle ortak hasta |
|---|---:|---:|---:|---:|
| Hazır eğitim | 24.847 | 7.362 | 18.081 | — |
| Hazır doğrulama | 9.940 | 5.334 | 6.766 | 4.309 |
| Hazır test | 4.971 | 3.374 | 3.365 | 2.822 |
| Yeni eğitim | 24.855 | 7.367 | — | — |
| Yeni doğrulama | 4.969 | 1.472 | — | 0 |
| Yeni test | 4.968 | 1.475 | — | 0 |

### 3.2. İç Test Sonuçları

Rastgelelik tohumu 42 olan B0 modelinin QWK'si 0,777 (%95 hasta-bootstrap güven aralığı 0,745–0,806), makro-F1'i 0,603 (0,572–0,633) ve sevk edilebilir DR AUC'si 0,908 (0,890–0,924) oldu. Derece-MAE 0,563, Brier 0,534 ve ECE 0,066 olarak ölçüldü. Sınıf ölçütleri Tablo 4'te, karışıklık matrisi, ROC eğrisi ve güvenilirlik grafiği Şekil 1–3'te verilmiştir.

**Tablo 4.** Rastgelelik tohumu 42 için sınıf düzeyinde iç test ölçütleri

| Sınıf | Kesinlik | Duyarlılık | Özgüllük | F1 | Bire karşı diğerleri AUC | Destek |
|---|---:|---:|---:|---:|---:|---:|
| Yok | 0,531 | 0,743 | 0,835 | 0,619 | 0,893 | 1.000 |
| Hafif | 0,559 | 0,492 | 0,906 | 0,524 | 0,844 | 971 |
| Orta | 0,523 | 0,467 | 0,893 | 0,493 | 0,829 | 1.000 |
| Şiddetli | 0,674 | 0,612 | 0,925 | 0,641 | 0,883 | 999 |
| Proliferatif | 0,770 | 0,705 | 0,947 | 0,736 | 0,933 | 998 |

![Şekil 1. İç test karışıklık matrisi](sekiller/confusion_matrix.png)

![Şekil 2. İç test sevk edilebilir DR ROC eğrisi](sekiller/roc_referable.png)

![Şekil 3. İç test güvenilirlik grafiği](sekiller/reliability.png)

### 3.3. Renk Uyumunun Değerlendirilmesi

Ham APTOS ile renk uyumu uygulanmış APTOS sonuçları Tablo 5'te karşılaştırılmıştır. QWK −0,175'ten 0,837'ye, makro-F1 0,146'dan 0,402'ye ve AUC 0,539'dan 0,958'e değişti. Bu karşılaştırma Şekil 4'te; uyumlu APTOS karışıklık matrisi Şekil 5'te verilmiştir.

**Tablo 5.** Ham ve renk uyumu uygulanmış APTOS ölçütleri

| Girdi | QWK | Makro-F1 | Derece-MAE | Brier | ECE | Sevk edilebilir AUC |
|---|---:|---:|---:|---:|---:|---:|
| Ham APTOS | −0,175 | 0,146 | 1,379 | 0,858 | 0,215 | 0,539 |
| Uyumlu APTOS | 0,837 | 0,402 | 0,432 | 0,569 | 0,114 | 0,958 |

![Şekil 4. APTOS ham ve uyumlu ön işleme ölçütleri](sekiller/aptos_uyum.png)

![Şekil 5. Uyumlu APTOS karışıklık matrisi](sekiller/aptos_cm.png)

### 3.4. Çoklu Rastgelelik Tohumu Deneyleri

B0'ın 42, 123 ve 456; B3'ün 42 ve 123 rastgelelik tohumlu sonuçları Tablo 6'da verilmiştir. B0 iç test QWK'si 0,777–0,795, B3 iç test QWK'si 0,798–0,805 aralığındaydı. B0 deneyleri ayrıca Şekil 6'da gösterilmiştir.

**Tablo 6.** EfficientNet-B0 ve EfficientNet-B3 çoklu rastgelelik tohumu sonuçları

| Model/tohum | İç test QWK | Makro-F1 | MAE | Brier | ECE | AUC | APTOS QWK | APTOS F1 | APTOS AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B0/42 | 0,777 | 0,603 | 0,563 | 0,534 | 0,066 | 0,908 | 0,837 | 0,402 | 0,958 |
| B0/123 | 0,793 | 0,604 | 0,533 | 0,540 | 0,139 | 0,918 | 0,843 | 0,470 | 0,962 |
| B0/456 | 0,795 | 0,600 | 0,538 | 0,532 | 0,066 | 0,913 | 0,843 | 0,475 | 0,967 |
| B3/42 | 0,798 | 0,612 | 0,520 | 0,539 | 0,103 | 0,920 | — | — | — |
| B3/123 | 0,805 | 0,606 | 0,520 | 0,524 | 0,071 | 0,923 | — | — | — |

![Şekil 6. Rastgelelik tohumu 42, 123 ve 456 için iç test ve APTOS ölçütleri](sekiller/coklu_seed.png)

### 3.5. Topluluk ve Eşik Optimizasyonu Sonuçları

İç test sonuçları Tablo 7'de verilmiştir. Beş modelli TTA topluluğunda eşik uygulaması QWK'yi 0,820'den 0,841'e değiştirirken makro-F1'i 0,640'tan 0,514'e ve doğruluğu 0,640'tan 0,530'a değiştirdi. Olasılıklar değişmediği için aynı varyantın eşikli ve eşiksiz AUC'si aynı kaldı.

**Tablo 7.** Toplulukların iç test sonuçları

| Varyant | QWK | Makro-F1 | AUC | Doğruluk |
|---|---:|---:|---:|---:|
| B0×3 | 0,814 | 0,628 | 0,926 | 0,627 |
| B0×3 + eşik | 0,836 | 0,553 | 0,926 | 0,561 |
| B3×2 | 0,813 | 0,628 | 0,929 | 0,629 |
| B3×2 + eşik | 0,836 | 0,510 | 0,929 | 0,523 |
| Beş model + TTA | 0,820 | 0,640 | 0,932 | 0,640 |
| Beş model + TTA + eşik | 0,841 | 0,514 | 0,932 | 0,530 |

### 3.6. Dış Doğrulama Sonuçları

APTOS ve Messidor-2 topluluk sonuçları Tablo 8'de verilmiştir. Beş modelli TTA topluluğunda APTOS QWK 0,869 ve Messidor-2 QWK 0,700; eşik uygulandığında sırasıyla 0,856 ve 0,740 oldu. Messidor-2 AUC'si 0,950 olarak ölçüldü.

**Tablo 8.** Toplulukların dış doğrulama sonuçları

| Varyant | APTOS QWK | APTOS F1 | APTOS AUC | APTOS doğruluk | Messidor-2 QWK | Messidor-2 F1 | Messidor-2 AUC | Messidor-2 doğruluk |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| B0×3 | 0,863 | 0,464 | 0,966 | 0,705 | 0,650 | 0,483 | 0,935 | 0,694 |
| B0×3 + eşik | 0,858 | 0,490 | 0,966 | 0,658 | 0,669 | 0,416 | 0,935 | 0,657 |
| B3×2 | 0,863 | 0,443 | 0,968 | 0,668 | 0,765 | 0,530 | 0,950 | 0,729 |
| B3×2 + eşik | 0,852 | 0,436 | 0,968 | 0,608 | 0,784 | 0,471 | 0,950 | 0,681 |
| Beş model + TTA | 0,869 | 0,464 | 0,968 | 0,698 | 0,700 | 0,505 | 0,950 | 0,716 |
| Beş model + TTA + eşik | 0,856 | 0,458 | 0,968 | 0,623 | 0,740 | 0,438 | 0,950 | 0,664 |

