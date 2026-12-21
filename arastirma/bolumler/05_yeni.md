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
