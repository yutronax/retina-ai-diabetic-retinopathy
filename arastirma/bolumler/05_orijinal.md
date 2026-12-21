## 4. Önerilen Sistem

### 4.1. Görev ve veri kümesi

Gerçek uygulamada hedef, aşağıdaki sabit sırayı kullanan beş sınıflı sınıflandırmadır:

| Kod | Sınıf |
|---:|---|
| 0 | No_DR |
| 1 | Mild |
| 2 | Moderate |
| 3 | Severe |
| 4 | Proliferate_DR |

Proje README dosyasında veri kaynağı olarak Kaggle’daki **Diabetic Retinopathy (Balanced)** veri kümesi belirtilmektedir. Veriler `train/<sınıf_adı>/*.jpg` biçiminde düzenlenmekte ve `ImageFolder` uyumlu olarak yüklenmektedir. Kullanılan dağıtımın sınıf başına dengelenmiş olduğu ifade edilmekle birlikte, eğitim kodu olası frekans farklılıklarına karşı sınıf ağırlıklarını doğrudan eğitim bölümünden yeniden hesaplamaktadır.

Özel `OrderedImageFolder` sınıfı, alfabetik klasör sırasına güvenmek yerine yapılandırma dosyasında tanımlanan klinik sınıf sırasını korur. Eksik veya beklenmeyen sınıf klasörleri hata üretir; böylece etiket indekslerinin sessizce değişmesi önlenir.

### 4.2. Hasta-bazlı veri bölme

Veri hazırlama kodu, `123_left.jpeg` ve `123_right.jpeg` gibi EyePACS tarzı dosya adlarından ortak hasta kimliği çıkarabilmektedir. Alternatif olarak kullanıcı tarafından sağlanan CSV dosyasındaki görüntü ve hasta sütunları kullanılabilir.

Kimlikleri eksiksiz görüntüler için önce test bölümü, ardından kalan örneklerden doğrulama bölümü ayrılır. Uygun olduğunda `StratifiedGroupKFold`, bunun mümkün olmadığı durumda `GroupShuffleSplit` kullanılır. Varsayılan oranlar %70 eğitim, %15 doğrulama ve %15 testtir. Aynı hasta kimliği farklı bölümlere yerleştirilmez.

Yapılandırmadaki varsayılan `split.on_missing_id: error` seçeneği nedeniyle herhangi bir görüntü için hasta kimliği belirlenemezse işlem hata ile durur. Kullanıcı açıkça `warn_fallback` seçeneğini etkinleştirirse sınıf içinde rastgele görüntü bölmesine geri dönülebilir; bu durumda hasta-bazlı ayrıklık güvence altında değildir.

Bölme işlemi sonunda dosya, hasta kimliği, etiket ve bölüm bilgisini içeren `split_manifest.csv` ile seed ve temel yazılım sürümlerini içeren `reproducibility.json` üretilir.

### 4.3. Ön işleme ve veri artırma

Doğrulama ve test görüntüleri doğrudan \(224\times224\) piksele yeniden boyutlandırılmakta, tensöre çevrilmekte ve ImageNet kanal istatistikleriyle normalize edilmektedir:

\[
\mu=(0{,}485,0{,}456,0{,}406), \qquad
\sigma=(0{,}229,0{,}224,0{,}225).
\]

Eğitim bölümüne çevrim içi olarak şu dönüşümler uygulanmaktadır:

- Ölçek aralığı 0,85–1,00 olan rastgele yeniden boyutlandırılmış kırpma,
- Rastgele yatay çevirme,
- En fazla \(15^\circ\) rastgele döndürme,
- Parlaklık 0,2, kontrast 0,2 ve doygunluk 0,1 düzeyinde renk değişimi,
- ImageNet normalizasyonu.

Mevcut uygulama siyah kenar kırpma, Ben Graham ön işleme, CLAHE, dikey çevirme, Mixup, CutMix veya test-zamanı artırma kullanmamaktadır.

### 4.4. Model ve optimizasyon

Ana model, torchvision üzerinden yüklenen ImageNet ön-eğitimli EfficientNet-B0’dır. Özgün sınıflandırma katmanı, 0,3 olasılıklı dropout ve beş çıktılı doğrusal katmanla değiştirilmiştir. Bütün model parametreleri başlangıçtan itibaren birlikte optimize edilmektedir; omurgayı dondurma veya aşamalı çözme uygulanmamaktadır.

Optimizasyon AdamW ile gerçekleştirilmekte ve yapılandırmada şu değerler kullanılmaktadır:

| Hiperparametre | Değer |
|---|---:|
| Girdi boyutu | 224 × 224 |
| Batch büyüklüğü | 32 |
| Epoch üst sınırı | 25 |
| Öğrenme oranı | 0,0003 |
| Weight decay | 0,00001 |
| Dropout | 0,3 |
| Early stopping sabrı | 5 epoch |
| Rastgele seed | 42 (tekrarlar: 123, 456) |

Kod, karşılaştırma amacıyla ResNet-50 seçeneğini de desteklemektedir; ancak ana yapılandırma EfficientNet-B0 kullanmaktadır. Eğitimde cosine öğrenme oranı zamanlayıcısı (ısınmalı), mixed precision ve ilk epoch'larda omurga dondurma kullanılmaktadır; çoklu seed tekrarı Bölüm 5.5'te verilmiştir.

### 4.5. Ağırlıklı kayıp

Her sınıfın eğitim bölümündeki örnek sayısı \(n_c\), toplam örnek sayısı \(N\) ve sınıf sayısı \(C=5\) olmak üzere sınıf ağırlığı

\[
\alpha_c=\frac{N}{C\,n_c}
\]

şeklinde hesaplanmaktadır. Eğitimde bu ağırlıkları kullanan çapraz entropi kaybı uygulanmaktadır:

\[
\mathcal{L}
=-\frac{1}{B}\sum_{i=1}^{B}
\alpha_{y_i}\log p(y_i\mid x_i).
\]

Bu mekanizma yapılandırmada `use_class_weights: true` ile etkindir. Weighted sampler, focal loss veya ordinal kayıp uygulanmamaktadır.

### 4.6. Model seçimi ve değerlendirme

Her epoch sonunda eğitim ve doğrulama bölümlerinde sınıf olasılıkları hesaplanmaktadır. Ana yapılandırmada en iyi checkpoint, doğrulama QWK değeri yükseldiğinde kaydedilir. Beş epoch boyunca iyileşme olmazsa eğitim erken durdurulur. Dolayısıyla test bölümü model veya epoch seçiminde kullanılmaz.

Test hattı aşağıdaki çıktıları üretmektedir:

- QWK,
- Makro-F1,
- Sınıf dereceleri arasındaki ortalama mutlak hata,
- Sınıf \( \geq 2 \) pozitif kabul edilerek sevk edilebilir DR ROC-AUC,
- Çok sınıflı Brier skoru,
- Expected Calibration Error,
- Her sınıf için precision, recall, özgüllük, F1 ve one-vs-rest AUC,
- Sınıf bazlı CSV tablosu,
- Karışıklık matrisi,
- Sevk edilebilir DR ve sınıf bazlı ROC eğrileri,
- Güvenilirlik grafiği,
- QWK, makro-F1 ve sevk edilebilir DR ROC-AUC için hasta düzeyinde bootstrap %95 güven aralıkları.

Bootstrap işlemi varsayılan olarak 1.000 tekrar kullanır. Değerlendirme aşamasında hasta kimliği dosya adından çıkarılamazsa dosya gövdesi ayrı bir kimlik olarak kullanılmaktadır. Bu durum aynı hastaya ait kimliği çıkarılamayan birden fazla görüntünün bağımsız hasta kabul edilmesine yol açabileceğinden bir sınırlama olarak değerlendirilmelidir.

### 4.7. Otomatik testler

Çekirdek testler aşağıdaki davranışları denetlemektedir:

1. Aynı hastanın eğitim, doğrulama ve test bölümleri arasında paylaşılmaması,
2. EyePACS biçimindeki dosya adından hasta kimliğinin doğru çıkarılması,
3. Kusursuz tahminlerde QWK, makro-F1 ve sevk edilebilir DR ROC-AUC değerlerinin 1 olması,
4. Tek ikili hedef sınıfı bulunduğunda ROC-AUC’nin tanımsız olarak işaretlenmesi,
5. Eksik hasta kimliğinde varsayılan hata davranışı ve isteğe bağlı geri dönüş,
6. Brier skoru ve kalibrasyon hatasının bilinen örneklerde beklenen değerleri üretmesi,
7. Hasta-bootstrap çıktısının gerekli ölçüt ve güven aralığı alanlarını içermesi.

Bu testler yazılım bileşenlerinin beklenen davranışını doğrular; modelin klinik veya dış veri performansını kanıtlamaz.

