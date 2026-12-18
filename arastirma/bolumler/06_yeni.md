## 5. Deney Düzeni ve Sonuçlar

### 5.1. Deney protokolü

Deney, hasta bazlı %70/%15/%15 eğitim, doğrulama ve test bölmesi için seed 42 ile yürütülmüştür. Manifestte eğitim, doğrulama ve test bölümlerinde sırasıyla 24.855, 4.969 ve 4.968 görüntü bulunmaktadır. Eğitimde çevrim içi veri artırma ve sınıf ağırlıklı çapraz entropi kullanılmış, model doğrulama QWK değerine göre seçilmiştir. Test bölümünde QWK, makro-F1, derece MAE, Brier skoru, ECE ve sevk edilebilir DR ROC-AUC hesaplanmış; QWK, makro-F1 ve sevk edilebilir DR ROC-AUC için hasta düzeyinde bootstrap %95 güven aralıkları elde edilmiştir.

### 5.2. Veri sızıntısı analizi

Kaggle “Diabetic Retinopathy (Balanced)” hazır bölmesinin test kısmında 4.971 görüntü ve 3.374 hasta bulunmaktadır. Test hastalarının 2.822'sinin eğitim bölümünde de görüntüsü vardır. Test görüntülerinin 3.365'i `_aug_` son ekli artırma kopyasıdır. Dosya adından EyePACS hasta kimliği çıkarılarak 10.314 hasta üzerinde yeniden oluşturulan grup bölmesinde eğitim–test, eğitim–doğrulama ve doğrulama–test hasta kesişimleri sıfırdır. Yeni bölmede eğitim, doğrulama ve test kısımlarında sırasıyla 7.367, 1.472 ve 1.475 hasta bulunmaktadır.

### 5.3. İç test sonuçları

Model EfficientNet-B0 mimarisi, 384 px giriş, siyah kenar kırpma, Ben Graham ön işleme, karma hassasiyetli eğitim, iki epoch ısınmalı kosinüs öğrenme oranı zamanlaması ve ilk iki epoch omurga dondurma ile eğitilmiştir. Doğrulama QWK değeri dördüncü epoch'ta 0,779'a ulaşmış ve dokuzuncu epoch'ta erken durdurma gerçekleşmiştir.

| Model | Kayıp | Accuracy | Makro-F1 | QWK | Grade-MAE | Sevk edilebilir DR ROC-AUC |
|---|---|---:|---:|---:|---:|---:|
| EfficientNet-B0 | Sınıf ağırlıklı çapraz entropi | 0,604 | 0,603 (0,572–0,633) | 0,777 (0,745–0,806) | 0,563 | 0,908 (0,890–0,924) |

Brier skoru 0,534, ECE 0,066'dır.

| Sınıf | Precision | Recall | Özgüllük | F1 | One-vs-rest AUC | Destek |
|---|---:|---:|---:|---:|---:|---:|
| No_DR | 0,531 | 0,743 | 0,835 | 0,619 | 0,893 | 1000 |
| Mild | 0,559 | 0,492 | 0,906 | 0,524 | 0,844 | 971 |
| Moderate | 0,523 | 0,467 | 0,893 | 0,493 | 0,828 | 1000 |
| Severe | 0,674 | 0,612 | 0,925 | 0,641 | 0,883 | 999 |
| Proliferate_DR | 0,770 | 0,705 | 0,947 | 0,736 | 0,933 | 998 |

Mild ve Moderate sınıflarının F1 değerleri sırasıyla 0,524 ve 0,493'tür. Test manifestinde `_aug_` son ekli görüntüler bulunmaktadır. Güven aralıkları hasta düzeyinde bootstrap ile hesaplanmıştır.

![Şekil 1. İç test karışıklık matrisi](../sekiller/confusion_matrix.png)

![Şekil 2. İç test sevk edilebilir DR ROC eğrisi](../sekiller/roc_referable.png)

![Şekil 3. İç test güvenilirlik grafiği](../sekiller/reliability.png)

### 5.4. Dış doğrulama (APTOS 2019)

Dış değerlendirme 3.662 etiketli görüntü üzerinde yapılmıştır; sınıf dağılımı 1.805/370/999/193/295'tir. İki girdi koşulu değerlendirilmiştir: ham görüntüler ve yeşil kanal çıkarma, retina kırpma, 512 px yeniden boyutlandırma ve CLAHE işlemleriyle biçim uyumu uygulanmış görüntüler. Biçim uyumu işlemi, kaynak verinin üretim sürecinin tahmini olarak uygulanmıştır.

| Koşul | QWK | Makro-F1 | Grade-MAE | Sevk edilebilir DR ROC-AUC | ECE |
|---|---:|---:|---:|---:|---:|
| Ham | −0,174 | 0,146 | 1,379 | 0,539 | 0,215 |
| Biçim uyumlu | 0,837 | 0,402 | 0,432 | 0,958 | 0,114 |

Biçim uyumlu koşulda Mild sınıfı için doğru tahmin sayısı sıfırdır. Gerçek Mild görüntülerin 219'u Moderate, 83'ü Severe olarak; gerçek Moderate görüntülerin 633'ü Severe olarak tahmin edilmiştir.

![Şekil 4. Ham ve biçim uyumlu APTOS sonuçları](../sekiller/aptos_uyum.png)

![Şekil 5. Biçim uyumlu APTOS karışıklık matrisi](../sekiller/aptos_cm.png)

### 5.5. Çoklu seed sonuçları

Seed 42, 123 ve 456 için elde edilen iç test ve biçim uyumlu APTOS ölçümleri aşağıda verilmiştir. Ortalama ve standart sapma üç seed üzerinden hesaplanmıştır.

| Ölçüt | Seed 42 | Seed 123 | Seed 456 | Ortalama ± SS |
|---|---:|---:|---:|---:|
| Test QWK | 0,777 | 0,793 | 0,795 | 0,788 ± 0,010 |
| Test makro-F1 | 0,603 | 0,604 | 0,600 | 0,602 ± 0,002 |
| Test sevk edilebilir DR AUC | 0,908 | 0,918 | 0,913 | 0,913 ± 0,005 |
| Test ECE | 0,066 | 0,139 | 0,066 | 0,090 ± 0,042 |
| APTOS QWK (uyumlu) | 0,837 | 0,843 | 0,843 | 0,841 ± 0,004 |
| APTOS makro-F1 | 0,402 | 0,470 | 0,475 | 0,449 ± 0,041 |
| APTOS sevk edilebilir DR AUC | 0,958 | 0,962 | 0,967 | 0,962 ± 0,004 |

Test QWK değerleri 0,777–0,795, test sevk edilebilir DR AUC değerleri 0,908–0,918 ve test ECE değerleri 0,066–0,139 aralığındadır. Bölme betiği sınıf klasörlerindeki dosyaları sıralı olarak listeler ve bölme `configs/split_manifest.csv` dosyasında kayıtlıdır.

![Şekil 6. Üç seed için iç test ve APTOS ölçümleri](../sekiller/coklu_seed.png)
