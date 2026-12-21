## 5. Deney Düzeni ve Sonuçlar

### 5.1. Deney protokolü

Ana deney, hasta-bazlı %70/%15/%15 eğitim, doğrulama ve test bölmesiyle tasarlanmıştır. Rastgele seed 42 olarak sabitlenmiştir. Eğitim bölümünde çevrim içi artırma ve sınıf-ağırlıklı çapraz entropi kullanılmakta; model seçimi doğrulama QWK değerine göre yapılmaktadır. Kilitli test bölümünde QWK, makro-F1, sevk edilebilir DR ROC-AUC ve tamamlayıcı ölçütler hesaplanacaktır.

### 5.2. Veri sızıntısı analizi

Kaggle "Diabetic Retinopathy (Balanced)" dağıtımının hazır train/test bölmesi incelendiğinde, test bölümündeki 3374 hastanın 2822'sinin (%83,6) eğitim bölümünde de görüntüsü bulunduğu ve test görüntülerinin 3365/4971'inin (%67,7) `_aug_` son ekli artırma kopyası olduğu saptanmıştır. Dosya adından hasta kimliği (EyePACS numarası; `_aug_` kopyaları dahil) çıkarılarak 10.314 hasta üzerinde yeniden yapılan grup bölmesinde train–test hasta kesişimi 0'dır. Bu nedenle hazır bölme ile raporlanan başarımlar iyimser yanlı olmaya açıktır.

### 5.3. Sonuçlar

Eğitim tek bir RTX 4060 Laptop GPU (8 GB) üzerinde, EfficientNet-B0, 384 px giriş, siyah kenar kırpma + Ben Graham ön işleme, AMP, cosine LR (2 epoch ısınma) ve ilk 2 epoch omurga dondurma ile yapılmıştır (seed 42). Doğrulama QWK'si 4. epoch'ta en yüksek değere (0,779) ulaşmış, sonrasında doğrulama kaybı artmış ve 9. epoch'ta erken durdurma devreye girmiştir. Kilitli test sonuçları (4968 görüntü; parantez içinde hasta-bootstrap %95 GA):

| Model | Kayıp | Accuracy | Makro-F1 | QWK | Grade-MAE | Sevk edilebilir DR ROC-AUC |
|---|---|---:|---:|---:|---:|---:|
| EfficientNet-B0 | Sınıf-ağırlıklı çapraz entropi | 0,605 | 0,603 (0,572–0,633) | 0,777 (0,745–0,806) | 0,563 | 0,908 (0,890–0,924) |

Brier skoru 0,534, ECE 0,066'dır.

| Sınıf | Precision | Recall | Özgüllük | F1 | One-vs-rest AUC | Destek |
|---|---:|---:|---:|---:|---:|---:|
| No_DR | 0,531 | 0,743 | 0,835 | 0,619 | 0,893 | 1000 |
| Mild | 0,559 | 0,492 | 0,906 | 0,524 | 0,844 | 971 |
| Moderate | 0,523 | 0,467 | 0,893 | 0,493 | 0,828 | 1000 |
| Severe | 0,674 | 0,612 | 0,925 | 0,641 | 0,883 | 999 |
| Proliferate_DR | 0,770 | 0,705 | 0,947 | 0,736 | 0,933 | 998 |

En zayıf sınıflar Mild ve Moderate'tir; hatalar ağırlıkla komşu derecelere düşmektedir (QWK'nin accuracy'den belirgin yüksek olması bununla uyumludur). Test bölümü de artırma kopyaları içerdiğinden etkin bağımsız örnek sayısı 4968'den küçüktür; bootstrap hasta düzeyinde yapılmıştır.

### 5.4. Dış doğrulama (APTOS 2019)

Model, seçim sürecine hiç katılmamış APTOS 2019 verisinin etiketli 3662 görüntüsünde (Kaggle `mariaherrerot/aptos2019` kopyası; sınıf dağılımı 1805/370/999/193/295) değerlendirilmiştir. Eğitim verisinin gri tonlu ve kontrastı artırılmış görüntülerden oluştuğu, APTOS'un ise ham renkli fundus içerdiği görülmüştür. İki koşul karşılaştırılmıştır: (a) ham renkli görüntüler, eğitimdeki ön işleme hattıyla; (b) görüntüler önce yeşil kanal + retina kırpma + 512 px + CLAHE ile eğitim verisinin biçimine yaklaştırılarak (`src/harmonize_external.py`; kaynak verinin üretim sürecinin tahminidir).

| Koşul | QWK | Makro-F1 | Grade-MAE | Sevk edilebilir DR ROC-AUC | ECE |
|---|---:|---:|---:|---:|---:|
| (a) Ham renkli | −0,174 | 0,146 | 1,379 | 0,539 | 0,215 |
| (b) Biçim uyumlu | 0,837 | 0,402 | 0,432 | 0,958 | 0,114 |

Ham renkli girdide model rastgele düzeyine düşmektedir; bu, tek bir ön işlenmiş veri dağıtımı üzerinde eğitilen modellerin görüntü biçimi değiştiğinde tamamen çökebileceğini gösteren bir alan kayması örneğidir. Biçim uyumu ile sevk edilebilir DR ayrımı güçlü kalmakta (AUC 0,958), ancak derece kalibrasyonu kaymaktadır: Mild sınıfı hiç tahmin edilmemiş (370 görüntünün 219'u Moderate, 83'ü Severe), Moderate görüntülerin 633/999'u Severe olarak derecelendirilmiştir. Bu, APTOS ile EyePACS türevi eğitim verisi arasındaki etiketleme/görüntüleme farklarına ve sistematik derece yükseltmeye işaret eder; makro-F1'in düşük, QWK'nin görece yüksek olması da hataların komşu derecelerde toplandığını gösterir. Dış veride eşik/kalibrasyon ayarı ve renkli görüntülerle eğitim gelecek çalışma olarak önerilmektedir.

### 5.5. Çoklu seed tekrarı

Sonuçların tek bir rastgele başlatmaya bağlı olmadığını göstermek için model, aynı hasta-bazlı bölme (`configs/split_manifest.csv`) sabit tutularak seed 42, 123 ve 456 ile üç kez eğitilmiştir (seed 42 yerel RTX 4060, 123 ve 456 Kaggle GPU). Değerler ortalama ± standart sapmadır (n = 3).

| Ölçüt | Seed 42 | Seed 123 | Seed 456 | Ortalama ± SS |
|---|---:|---:|---:|---:|
| Test QWK | 0,777 | 0,793 | 0,795 | 0,788 ± 0,010 |
| Test makro-F1 | 0,603 | 0,604 | 0,600 | 0,602 ± 0,002 |
| Test sevk edilebilir DR AUC | 0,908 | 0,918 | 0,913 | 0,913 ± 0,005 |
| Test ECE | 0,066 | 0,139 | 0,066 | 0,090 ± 0,042 |
| APTOS QWK (uyumlu) | 0,837 | 0,843 | 0,843 | 0,841 ± 0,004 |
| APTOS makro-F1 | 0,402 | 0,470 | 0,475 | 0,449 ± 0,041 |
| APTOS sevk edilebilir DR AUC | 0,958 | 0,962 | 0,967 | 0,962 ± 0,004 |

Ayrım ölçütleri (QWK, AUC) seed'ler arasında dar bir aralıkta kalmaktadır; kalibrasyon (ECE) ise seed'e duyarlıdır (seed 123'te 0,139). Bu nedenle klinik kullanımda sıcaklık ölçekleme gibi bir kalibrasyon adımı önerilir.

Yöntemsel not: İlk Kaggle denemesinde aynı seed farklı bir hasta bölmesi üretmiştir, çünkü bölme betiği sınıf klasörlerindeki dosyaları sıralamadan listeliyordu ve Linux ile Windows dosya sırası farklıdır. Bu modeller, yerel test hastalarının bir kısmını eğitimde gördüğünden yapay olarak yüksek test QWK'si (0,865) vermiş ve kullanılmamıştır. Hata, dosya listesinin sıralanması ve bölmenin sabit bir manifest dosyasından okunmasıyla giderilmiştir. "Aynı seed aynı bölmeyi verir" varsayımının platformlar arasında geçerli olmayabileceği, hasta-bazlı bölmenin kendisi kadar önemli bir tekrarlanabilirlik ayrıntısıdır.

Tam deney raporunda karışıklık matrisi, ROC eğrileri, güvenilirlik grafiği, Brier skoru, ECE ve hasta-bootstrap %95 güven aralıkları da verilmelidir. Nihai test sonuçlarına bakılarak hiperparametre veya checkpoint seçilmemelidir.

