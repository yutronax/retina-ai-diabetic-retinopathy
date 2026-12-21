# Fundus Fotoğraflarından Beş Sınıflı Diyabetik Retinopati Derecelendirmesi: Hasta-Bazlı Bölme ve EfficientNet Tabanlı Bir Yaklaşım



## Özet

Bu çalışmada DR yok, hafif, orta, şiddetli ve proliferatif DR olmak üzere beş sınıflı diyabetik retinopati derecelendirmesi için EfficientNet-B0 tabanlı bir sistem kullanılmıştır. Sistem; ImageNet ön-eğitimli bir omurga, çevrim içi veri artırma, sınıf frekanslarına dayalı ağırlıklı çapraz entropi kaybı ve hasta kimliklerine göre gruplandırılmış eğitim, doğrulama ve test bölümleri kullanmıştır. Hasta kimliği çıkarılamayan örnek bulunduğunda yapılandırılan davranış işlemi hatayla durdurmaktır. Model seçimi, doğrulama kümesindeki karesel ağırlıklı kappa değerine göre yapılmıştır. Değerlendirme hattı karesel ağırlıklı kappa, makro-F1, sevk edilebilir DR için ROC-AUC, derece ortalama mutlak hatası, sınıf bazlı ölçütler, Brier skoru, beklenen kalibrasyon hatası ve hasta düzeyinde bootstrap güven aralıkları üretmiştir. Test kümesinde 42, 123 ve 456 seed değerleri için karesel ağırlıklı kappa sırasıyla 0,777, 0,793 ve 0,795; makro-F1 0,603, 0,604 ve 0,600; sevk edilebilir DR ROC-AUC ise 0,908, 0,918 ve 0,913 olarak ölçülmüştür. Uyumlu ön işleme uygulanan APTOS değerlendirmesinde aynı seed sırası için karesel ağırlıklı kappa 0,837, 0,843 ve 0,843; makro-F1 0,402, 0,470 ve 0,475; sevk edilebilir DR ROC-AUC 0,958, 0,962 ve 0,967 olarak bulunmuştur. Seed 42 ile ham APTOS görüntülerinde bu değerler sırasıyla -0,174, 0,146 ve 0,539'dur.

**Anahtar kelimeler:** diyabetik retinopati, fundus görüntüsü, EfficientNet, transfer öğrenme, hasta bazlı bölme, karesel ağırlıklı kappa, sınıf dengesizliği.


## 1. Giriş

Fundus fotoğraflarının otomatik analizi, ulusal tarama programlarının kapsadığı nüfusun genişletilmesinde kullanılabilmektedir [1]. Gulshan ve arkadaşları, 128.175 retinal görüntüyle geliştirilen derin öğrenme algoritmasını EyePACS-1 ve Messidor-2 veri kümelerinde değerlendirmiştir. Sevk edilebilir diyabetik retinopatinin saptanmasında ROC-AUC değeri EyePACS-1 için 0,991, Messidor-2 için 0,990 olarak bildirilmiştir [2]. Bu değerlendirme, sevk edilebilir diyabetik retinopatinin saptanmasına yönelik ikili bir sınıflandırma görevidir [1,2].

Bu çalışmada EfficientNet-B0 tabanlı bir modelin kullanıldığı, yeniden üretilebilir bir deney hattı uygulanmıştır. Deney hattı hasta-bazlı veri bölme, sınıf-ağırlıklı öğrenme, doğrulama kümesindeki QWK değerine dayalı model seçimi ve test kümesinde QWK, makro-F1, sınıf derecesi ortalama mutlak hatası, Brier skoru, beklenen kalibrasyon hatası, sevk edilebilir diyabetik retinopati ROC-AUC değeri ve sınıf-bazlı ölçütlerin hesaplanmasını içermektedir.


## 2. Mevcut Yöntemler

### 2.1. Klasik görüntü işleme yaklaşımları

Rasta ve arkadaşlarının retinal görüntü ön işleme karşılaştırmasında yeşil kanal üzerinde kontrast sınırlı adaptif histogram eşitleme (CLAHE) uygulanmış; ayrıca önceki retinal görüntü segmentasyonu çalışmalarında histogram belirtimi kullanıldığı aktarılmıştır [3].

Bu çalışmanın Ben Graham ön işleme uygulaması, siyah olmayan retinal içeriğin sınırlayıcı kutusunu kırpmakta ve Gaussian bulanıklaştırmayla elde edilen görüntüyü ağırlıklı olarak özgün görüntüden çıkarmaktadır.

### 2.2. CNN ve transfer öğrenme

EfficientNet ailesinde ağ derinliği, genişliği ve giriş çözünürlüğü birlikte ölçeklenmektedir [4]. Chilukoti ve arkadaşları, EyePACS üzerinde eğitilmiş EfficientNet-B3 modelini APTOS ve Messidor-2 veri kümelerinde ince ayarlamış ve topluluk stratejisiyle sırasıyla 0,967 ve 0,944 QWK bildirmiştir [4].

DR derecelendirme çalışmalarında çok ölçekli artık ağlar ve çapraz dikkat, lezyon dikkati ve model toplulukları kullanılmıştır [4,5]. Mevcut sistem EfficientNet-B0 omurgasını, çapraz entropi kaybını ve softmax olasılıklarını kullanmaktadır; ordinal regresyon veya kümülatif eşik tahmini uygulanmamıştır.

### 2.3. Vision Transformer ve retinal temel modeller

Mevcut çalışmada Vision Transformer veya retinal temel model uygulanmamıştır.

### 2.4. Ticari ve otonom sistemler

FDA'nın 2018 tarihli De Novo belgesinde IDx-DR, daha önce diyabetik retinopati tanısı almamış yetişkin diyabet hastalarında Topcon NW400 kamera ile hafiften ileri diyabetik retinopatinin saptanması için değerlendirilmiştir [6]. Belgede düzeltilmiş duyarlılık %87,2, düzeltilmiş özgüllük %90,7 ve görüntülenebilirlik %96,1 olarak bildirilmiştir [6].


## 3. Mevcut Yöntemlerin Eksiklikleri

### 3.1. Hasta düzeyinde bölme yapılmaması

DeepDRiD veri kümesinde her hastanın sağ ve sol gözüne ait görüntüler bulunmaktadır [7]. Bu yapıdaki verilerin görüntü düzeyinde rastgele bölünmesi, aynı hastaya ait iki gözün farklı veri bölümlerine atanmasına izin verir. FDA'nın IDx-DR belgesi, aynı hastadan birden çok örnek kullanıldığında istatistiksel bağımsızlığın yeterli gerekçe olmadan varsayılmaması gerektiğini belirtmektedir [6]. Bu nedenle eğitim, doğrulama ve test bölümleri hasta kimliği bakımından ayrık oluşturulmalıdır.

### 3.2. Sınıf dengesizliği

DR evrelemesinde doğruluk gibi ölçütler, bütün evreler saptanmadığında da yüksek değer alabilir. QWK, dengesiz DR verileri için kullanılan ve gerçek etiket ile tahmin edilen etiket arasındaki uyuşmazlığı dikkate alan bir ölçüttür [4].

### 3.3. Yalnız doğruluk raporlanması

Doğruluk, gerçek ve tahmin edilen dereceler arasındaki uzaklığı dikkate almaz. QWK bu uzaklığı karesel ağırlıklarla hesaba katar ve DR sınıflandırmasında birincil ölçüt olarak kullanılabilir [4]:

\[
w_{ij}=\frac{(i-j)^2}{(K-1)^2},
\qquad
\kappa_Q=
1-\frac{\sum_{i,j}w_{ij}O_{ij}}
{\sum_{i,j}w_{ij}E_{ij}}.
\]

İkili ROC-AUC raporlandığında pozitif sınıf tanımı belirtilmelidir. Papadopoulos ve arkadaşları, yönlendirilebilir DR'yi hafif evrenin üzerindeki olgular, başka bir ifadeyle orta NPDR ve daha ileri evreler olarak tanımlamıştır [1].

### 3.4. Dış doğrulama eksikliği

Aynı veri kümesinden ayrılan test bölümündeki performans, farklı veri kümeleri ve klinik ortamlardaki genellenebilirliği göstermez. Bu genellenebilirliğin değerlendirilmesi için farklı gerçek yaşam veri kümelerinde ek değerlendirme yapılmalıdır [4].

### 3.5. Açıklanabilirlik ve görüntü kalitesi

Attention mekanizmasına dayalı ısı haritaları, tahmine katkıda bulunan görüntü bölgelerini gösterebilir [1]. DeepDRiD çalışması, DR derecelendirmesi ve görüntü kalitesi tahmini için ayrı alt görevler tanımlamış; görüntü kalitesi değerlendirmesinin ayrıca incelenebilecek bir hedef olduğunu bildirmiştir [7].

### 3.6. Cihaz ve popülasyon kayması

Retina görüntülerinin çözünürlüğü, aydınlatma koşulları ve görüş noktası farklı kameralar ve çekim koşulları arasında değişebilir; görüntü artefaktları model performansını engelleyebilir [1]. FDA'nın IDx-DR kararı, sistemi Topcon TRC-NW400 ile elde edilen görüntülerle sınırlandırmış ve klinik çalışmanın hedef popülasyonunu 22 yaş ve üzerindeki, diyabet tanısı bulunan ve daha önce diyabetik retinopati tanısı almamış asemptomatik kişiler olarak tanımlamıştır [6].


## 4. Önerilen Sistem

### 4.1. Görev ve veri kümesi

Sistem, aşağıdaki sabit sırayı kullanan beş sınıflı bir sınıflandırma görevi uygular:

| Kod | Sınıf |
|---:|---|
| 0 | No_DR |
| 1 | Mild |
| 2 | Moderate |
| 3 | Severe |
| 4 | Proliferate_DR |

Proje README dosyasında veri kaynağı olarak Kaggle’daki **Diabetic Retinopathy (Balanced)** veri kümesi belirtilmektedir. Veriler sınıf klasörlerinde düzenlenmekte ve `ImageFolder` tabanlı veri yükleyiciyle okunmaktadır. README dosyası dağıtımı sınıf başına dengelenmiş olarak tanımlamaktadır. Eğitim kodu, sınıf ağırlıklarını eğitim bölümündeki sınıf frekanslarından yeniden hesaplamaktadır.

`OrderedImageFolder`, yapılandırma dosyasındaki sınıf sırasını kullanır. Eksik veya beklenmeyen sınıf klasörü bulunduğunda veri yükleme hata ile durur.

### 4.2. Hasta-bazlı veri bölme

Veri hazırlama kodu, `123_left.jpeg` ve `123_right.jpeg` biçimindeki dosya adlarından `123` hasta kimliğini çıkarır. Görüntü-hasta eşlemesi, kullanıcı tarafından sağlanan bir CSV dosyasından da alınabilir.

Kimliği bulunan görüntülerde önce test bölümü, ardından kalan örneklerden doğrulama bölümü ayrılır. Bölmede `StratifiedGroupKFold` kullanılır; bu yöntem `ValueError` üretirse `GroupShuffleSplit` uygulanır. Varsayılan hedef oranlar %70 eğitim, %15 doğrulama ve %15 testtir. Kullanılan `split_manifest.csv` dosyasında eğitim, doğrulama ve test bölümleri arasında hasta kimliği kesişimi yoktur.

`split.on_missing_id: error` ayarı nedeniyle herhangi bir görüntünün hasta kimliği belirlenemezse işlem hata ile durur. `warn_fallback` seçeneğinde sınıf içi rastgele görüntü bölmesine geçilir ve hasta-bazlı ayrıklık uygulanmaz. Bölme işlemi `split_manifest.csv` ve `reproducibility.json` dosyalarını üretir.

### 4.3. Ön işleme ve veri artırma

Güncel GPU yapılandırmasında görüntülere siyah kenar kırpma ve Ben Graham yerel aydınlatma düzeltmesi uygulanır. Renkli girdiler ayrıca yeşil kanala dönüştürülür, retina alanı kırpılır, 512 × 512 piksele boyutlandırılır ve CLAHE uygulanarak üç kanallı görüntüye çevrilir.

Doğrulama ve test görüntüleri ön işlemeden sonra (384\times384) piksele yeniden boyutlandırılır, tensöre çevrilir ve ImageNet kanal istatistikleriyle normalize edilir:

\[
\mu=(0{,}485,0{,}456,0{,}406), \qquad
\sigma=(0{,}229,0{,}224,0{,}225).
\]

Eğitim bölümüne çevrim içi olarak şu dönüşümler uygulanır:

- Ölçek aralığı 0,85–1,00 olan rastgele yeniden boyutlandırılmış kırpma,
- Rastgele yatay çevirme,
- En fazla (15^\circ) rastgele döndürme,
- Parlaklık 0,2, kontrast 0,2 ve doygunluk 0,1 düzeyinde renk değişimi,
- ImageNet normalizasyonu.

Kodda dikey çevirme, Mixup, CutMix veya test-zamanı artırma işlemi bulunmamaktadır.

### 4.4. Model ve optimizasyon

Ana model, torchvision üzerinden yüklenen ImageNet ön-eğitimli EfficientNet-B0’dır. Sınıflandırma katmanı, 0,3 olasılıklı dropout ve beş çıkışlı doğrusal katmanla değiştirilmiştir. Omurga ilk iki epoch boyunca dondurulur ve üçüncü epoch başında eğitime açılır.

Optimizasyon AdamW ile gerçekleştirilir. Güncel GPU yapılandırmasındaki hiperparametreler şöyledir:

| Hiperparametre | Değer |
|---|---:|
| Girdi boyutu | 384 × 384 |
| Batch büyüklüğü | 24 |
| Epoch üst sınırı | 25 |
| Öğrenme oranı | 0,0003 |
| Weight decay | 0,00001 |
| Dropout | 0,3 |
| Isınma süresi | 2 epoch |
| Omurga dondurma süresi | 2 epoch |
| Early stopping sabrı | 5 epoch |
| Rastgele seed | 42; tekrarlar: 123 ve 456 |

Kod ResNet-50 seçeneğini de destekler; güncel GPU yapılandırması EfficientNet-B0 kullanır. Eğitimde iki epoch ısınmalı cosine öğrenme oranı zamanlayıcısı ve CUDA üzerinde mixed precision kullanılır. Eğitim komutu birden fazla seed ile ardışık çalıştırmayı destekler.

### 4.5. Ağırlıklı kayıp

Her sınıfın eğitim bölümündeki örnek sayısı (n_c), toplam örnek sayısı (N) ve sınıf sayısı (C=5) olmak üzere sınıf ağırlığı

\[
\alpha_c=\frac{N}{C\,n_c}
\]

olarak hesaplanır. Eğitimde bu ağırlıkları kullanan çapraz entropi kaybı uygulanır:

\[
\mathcal{L}
=-\frac{1}{B}\sum_{i=1}^{B}
\alpha_{y_i}\log p(y_i\mid x_i).
\]

Bu mekanizma `use_class_weights: true` ayarıyla etkindir. Kod weighted sampler, focal loss veya ordinal kayıp kullanmaz.

### 4.6. Model seçimi ve değerlendirme

Her epoch sonunda eğitim ve doğrulama bölümleri için sınıf olasılıkları ve ölçütler hesaplanır. En iyi checkpoint, doğrulama QWK değeri yükseldiğinde kaydedilir. Beş epoch boyunca iyileşme olmazsa eğitim durdurulur. Test bölümü model veya epoch seçiminde kullanılmaz.

Test hattı aşağıdaki çıktıları üretir:

- QWK,
- Makro-F1,
- Sınıf dereceleri arasındaki ortalama mutlak hata,
- Sınıf (\geq 2) pozitif kabul edilerek sevk edilebilir DR ROC-AUC,
- Çok sınıflı Brier skoru,
- Expected Calibration Error,
- Her sınıf için precision, recall, özgüllük, F1 ve one-vs-rest AUC,
- Sınıf bazlı CSV tablosu,
- Karışıklık matrisi,
- Sevk edilebilir DR ve sınıf bazlı ROC eğrileri,
- Güvenilirlik grafiği,
- QWK, makro-F1 ve sevk edilebilir DR ROC-AUC için hasta düzeyinde bootstrap %95 güven aralıkları.

Bootstrap işlemi 1.000 tekrar kullanır. Değerlendirme sırasında hasta kimliği dosya adından çıkarılamazsa dosya gövdesi kimlik olarak kullanılır. Bu nedenle kimliği çıkarılamayan farklı dosya gövdeleri ayrı bootstrap birimleri olur.

### 4.7. Otomatik testler

Çekirdek testler aşağıdaki davranışları denetler:

1. Aynı hastanın eğitim, doğrulama ve test bölümleri arasında paylaşılmaması,
2. EyePACS biçimindeki dosya adından hasta kimliğinin çıkarılması,
3. Kusursuz tahminlerde QWK, makro-F1 ve sevk edilebilir DR ROC-AUC değerlerinin 1 olması,
4. Tek ikili hedef sınıfı bulunduğunda ROC-AUC’nin tanımsız olarak işaretlenmesi,
5. Eksik hasta kimliğinde hata davranışı ve isteğe bağlı geri dönüş,
6. Brier skoru ve kalibrasyon hatasının bilinen örneklerde beklenen değerleri üretmesi,
7. Hasta-bootstrap çıktısının ölçüt, tahmin ve güven aralığı alanlarını içermesi.

Bu testler sentetik girdilerle veri bölme, ölçüt hesaplama ve çıktı yapısını sınar.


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


## 6. Sınırlamalar ve Gelecek Çalışmalar

Hasta kimliği, dosya adındaki sol veya sağ göz belirtecinden önce gelen bölümden çıkarılmaktadır. Yapılandırma, hasta kimliği çıkarılamadığında veri bölme işlemini hatayla durdurmaktadır. Bölme kaydı; dosya yolu, hasta kimliği, etiket ve veri bölümünü içermektedir.

Model 384×384 piksel girdi kullanmaktadır. Ön işleme hattında siyah kenar kırpma ve Ben Graham yerel aydınlatma düzeltmesi etkindir. Kodda ayrıca CLAHE işlemi bulunmakta; renkli girdilerin uyumlandırılmasında yeşil kanal, retina kırpma, 512×512 yeniden boyutlandırma ve CLAHE uygulanmaktadır.

Test değerlendirmesi 42, 123 ve 456 seed'leri için kaydedilmiştir. Bu sırada QWK değerleri 0,777, 0,793 ve 0,795; makro F1 değerleri 0,603, 0,604 ve 0,600; referans verilebilir diyabetik retinopati ROC-AUC değerleri 0,908, 0,918 ve 0,913'tür.

Sınıflandırıcı beş çıkış üretmekte ve sınıf ağırlıklı çapraz entropi kaybıyla eğitilmektedir. Kodda ordinal regresyon, CORAL veya derece uzaklığına dayalı bir kayıp uygulanmamıştır.

Model seçiminde kullanılmayan APTOS verileriyle dış değerlendirme yapılmıştır. Uyumlandırılmış APTOS girdilerinde 42, 123 ve 456 seed'leri için QWK 0,837, 0,843 ve 0,843; makro F1 0,402, 0,470 ve 0,475; referans verilebilir diyabetik retinopati ROC-AUC 0,958, 0,962 ve 0,967'dir. Seed 42 için ham APTOS girdilerinde aynı ölçütler sırasıyla -0,174, 0,146 ve 0,539'dur. Mevcut çıktılar cihaz, merkez, görüntü kalitesi veya demografik alt gruplara göre ayrıştırılmamıştır.

Kodda derecelendirilebilir ve derecelendirilemez görüntüleri ayıran bir kalite sınıflandırıcısı bulunmamaktadır. Buna karşılık, bir model kontrol noktası ve fundus görüntüsünden Grad-CAM katmanı üreten bir uygulama bulunmaktadır; Integrated Gradients uygulaması yoktur.

Mevcut proje çıktıları retrospektif görüntü sınıflandırma sonuçlarıdır. FDA belgesinde retinal tanı yazılımı için klinik performansın beklenen kullanım koşullarında ve farklı görüntü edinim cihazlarından kaynaklanan değişkenlik bakımından değerlendirilmesi istenmektedir [6].


## 7. Sonuç

Bu çalışmada fundus fotoğraflarından beş sınıflı diyabetik retinopati derecelendirmesi için EfficientNet-B0 tabanlı bir araştırma hattı uygulanmıştır. Hat, yapılandırmada tanımlanan klinik sınıf sırasını korumakta; hasta bazlı grup bölmesi kullanmakta ve hasta kimliği çıkarılamadığında işlemi hata vererek durdurmaktadır. Eğitimde sınıf ağırlıklı çapraz entropi kaybı kullanılmakta ve checkpoint doğrulama QWK değerine göre seçilmektedir. Test hattı QWK, makro-F1, derece MAE, sevk edilebilir diyabetik retinopati ROC-AUC, Brier skoru, beklenen kalibrasyon hatası, sınıf bazlı ölçütler ve hasta düzeyinde bootstrap güven aralıkları üretmektedir.

Test kümesi ve APTOS dış değerlendirmesi için elde edilen ölçümler aşağıda verilmiştir. APTOS tohum 42 değerlendirmesinde uyumlu ve ham sonuçlar ayrı olarak raporlanmıştır.

| Değerlendirme | QWK | Makro-F1 | Derece MAE | Brier | ECE | Sevk edilebilir DR ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Test, tohum 42 | 0,777 | 0,603 | 0,563 | 0,534 | 0,066 | 0,908 |
| Test, tohum 123 | 0,793 | 0,604 | 0,533 | 0,540 | 0,139 | 0,918 |
| Test, tohum 456 | 0,795 | 0,600 | 0,538 | 0,532 | 0,066 | 0,913 |
| APTOS uyumlu, tohum 42 | 0,837 | 0,402 | 0,432 | 0,569 | 0,114 | 0,958 |
| APTOS, tohum 123 | 0,843 | 0,470 | 0,378 | 0,484 | 0,068 | 0,962 |
| APTOS, tohum 456 | 0,843 | 0,475 | 0,357 | 0,405 | 0,094 | 0,967 |
| APTOS ham, tohum 42 | -0,174 | 0,146 | 1,379 | 0,858 | 0,215 | 0,539 |


## Kaynaklar

[1] Papadopoulos, A., Topouzis, F., & Delopoulos, A. (2021). An interpretable multiple-instance approach for the detection of referable diabetic retinopathy in fundus images. *Scientific Reports, 11*, 14326. DOI: 10.1038/s41598-021-93632-8.

[2] Gulshan, V., Peng, L., Coram, M., Stumpe, M. C., Wu, D., Narayanaswamy, A., Venugopalan, S., Widner, K., Madams, T., Cuadros, J., Kim, R., Raman, R., Nelson, P. C., Mega, J. L., & Webster, D. R. (2016). Development and validation of a deep learning algorithm for detection of diabetic retinopathy in retinal fundus photographs. *JAMA, 316*(22), 2402–2410. DOI: 10.1001/jama.2016.17216.

[3] Rasta, S. H., Partovi, M. E., Seyedarabi, H., & Javadzadeh, A. (2015). A comparative study on preprocessing techniques in diabetic retinopathy retinal images: Illumination correction and contrast enhancement. *Journal of Medical Signals and Sensors, 5*(1), 40–48.

[4] Chilukoti, S. V., Shan, L., Tida, V. S., Maida, A. S., & Hei, X. (2024). A reliable diabetic retinopathy grading via transfer learning and ensemble learning with quadratic weighted kappa metric. *BMC Medical Informatics and Decision Making, 24*, 37. DOI: 10.1186/s12911-024-02446-x.

[5] Yan, X., Lei, S., Hu, L., Qin, M., & Wu, N. (2026). Diagnostic accuracy and clinical performance of deep learning models for grading diabetic retinopathy: A systematic review and meta-analysis. *Frontiers in Endocrinology, 17*, 1853785. DOI: 10.3389/fendo.2026.1853785.

[6] U.S. Food and Drug Administration. (2018). *De Novo classification request for IDx-DR: DEN180001*. FDA.

[7] Liu, R., Wang, X., Wu, Q., Dai, L., Fang, X., Yan, T., et al. (2022). DeepDRiD: Diabetic retinopathy-Grading and image quality estimation challenge. *Patterns, 3*(6), 100512. DOI: 10.1016/j.patter.2022.100512.
