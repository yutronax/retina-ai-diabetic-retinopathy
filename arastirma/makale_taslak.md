# Fundus Fotoğraflarından Beş Sınıflı Diyabetik Retinopati Derecelendirmesi: Hasta-Bazlı Bölme ve EfficientNet Tabanlı Bir Yaklaşım

## Özet

Diyabetik retinopatinin (DR) fundus fotoğraflarından otomatik derecelendirilmesi; sınıflar arasındaki sıralı ilişki, azınlık evrelerinin sınırlı temsili, etiket belirsizliği ve görüntüleme cihazlarına bağlı dağılım farklılıkları nedeniyle güç bir problemdir. Bu çalışmada DR yok, hafif, orta, şiddetli ve proliferatif DR olmak üzere beş sınıflı derecelendirme için EfficientNet-B0 tabanlı bir araştırma sistemi sunulmaktadır. Sistem, ImageNet ön-eğitimli bir omurga, çevrim içi veri artırma, sınıf frekanslarına dayalı ağırlıklı çapraz entropi kaybı ve hasta kimliklerini gruplandıran eğitim/doğrulama/test bölmesi kullanmaktadır. Hasta kimliği çıkarılamayan örneklerde varsayılan davranış işlemi durdurarak olası veri sızıntısını önlemektir. Model seçimi doğrulama karesel ağırlıklı kappa değerine göre yapılmaktadır. Değerlendirme hattı; karesel ağırlıklı kappa, makro-F1, sevk edilebilir DR için ROC-AUC, derece ortalama mutlak hatası, sınıf bazlı ölçütler, kalibrasyon ölçütleri ve hasta düzeyinde bootstrap güven aralıklarını üretmektedir. Tam ölçekli eğitim çıktıları mevcut olmadığından performans sonucu bildirilmemiştir. Sistem klinik kullanıma yönelik olmayıp tekrarlanabilir deneyler için bir araştırma prototipidir.

**Anahtar kelimeler:** diyabetik retinopati, fundus görüntüsü, EfficientNet, transfer öğrenme, hasta-bazlı bölme, karesel ağırlıklı kappa, sınıf dengesizliği.

## 1. Giriş

Diyabetik retinopati, diyabete bağlı retinal mikrovasküler hasarın ilerleyici bir komplikasyonudur. Uluslararası klinik şiddet ölçeğinde hastalık; DR yok, hafif non-proliferatif DR (NPDR), orta NPDR, şiddetli NPDR ve proliferatif DR (PDR) olarak beş düzeyde ele alınmaktadır [1]. Bu düzeyler nominal değil, sıralı bir yapı gösterir. Örneğin proliferatif DR örneğinin şiddetli NPDR olarak sınıflandırılması ile DR yok olarak sınıflandırılması aynı hata maliyetine sahip değildir.

Fundus fotoğraflarının otomatik analizi, geniş hasta topluluklarının taranmasını destekleme potansiyeli nedeniyle önemli bir araştırma alanıdır. Gulshan ve arkadaşları, 128.175 görüntüyle geliştirilen derin öğrenme sistemlerini EyePACS-1 ve Messidor-2 üzerinde değerlendirmiş; sevk edilebilir DR saptanmasında sırasıyla 0,991 ve 0,990 ROC-AUC bildirmiştir [2]. Bununla birlikte söz konusu görev, beş sınıflı evre derecelendirmesinden farklı bir ikili sınıflandırma problemidir. Dolayısıyla ikili ROC-AUC sonuçlarının beş sınıflı QWK veya makro-F1 değerleriyle doğrudan karşılaştırılması uygun değildir.

Beş sınıflı derecelendirmede üç temel sorun öne çıkmaktadır. Birincisi, EyePACS ve APTOS gibi veri kümelerinde DR yok sınıfının çoğunlukta, şiddetli NPDR ve PDR sınıflarının ise görece az olmasıdır. İkincisi, aynı hastanın sağ ve sol gözüne ait görüntülerin farklı veri bölümlerine yerleştirilmesiyle ortaya çıkabilen veri sızıntısıdır. Üçüncüsü, kamera, çözünürlük, aydınlatma, popülasyon ve referans etiketleme protokollerindeki farklılıkların neden olduğu dağılım kaymasıdır [3,4,6].

Bu çalışma, yalnızca doğruluğu artırmaya yönelik yeni bir mimari önermekten ziyade, bu metodolojik riskleri azaltan tekrarlanabilir bir deney hattı ortaya koymayı amaçlamaktadır. Önerilen sistemin başlıca özellikleri hasta-bazlı veri bölme, sınıf-ağırlıklı öğrenme, QWK temelli model seçimi ve çok yönlü test değerlendirmesidir.

## 2. Mevcut Yöntemler

### 2.1. Klasik görüntü işleme yaklaşımları

Derin öğrenme öncesindeki fundus analizi yaklaşımlarında retinal alanın belirlenmesi, siyah kenarların kırpılması, aydınlatma normalizasyonu, damar ve lezyon kontrastının artırılması gibi işlemler önemli yer tutmuştur. Yeşil kanalın damarlar ve hemorajiler bakımından yüksek kontrast sağlaması nedeniyle kanal seçimi, histogram eşitleme ve kontrast sınırlı adaptif histogram eşitleme (CLAHE) gibi yöntemler kullanılmıştır [10].

Ben Graham ön işleme yaklaşımında retinal alan dışındaki siyah bölgeler kırpılmakta; Gaussian bulanıklaştırmayla elde edilen düşük frekanslı aydınlatma bileşeni görüntüden çıkarılarak damar ve küçük lezyonların görünürlüğü artırılmaktadır. Bununla birlikte, raporlarda da belirtildiği üzere, CLAHE veya benzeri kontrast artırma tekniklerinin bütün fundus sınıflandırma görevlerinde evrensel yarar sağladığı varsayılamaz. Bu işlemlerin temel RGB hattına karşı kontrollü ablasyonlarla sınanması gerekir [10,14].

Klasik yaklaşımlar daha yorumlanabilir ara işlemler sağlayabilse de lezyon segmentasyonu, özellik çıkarımı ve sınıflandırma aşamalarının ayrı ayrı tasarlanmasını gerektirir. Kamera ve görüntü kalitesi değişimleri, elle tanımlanan eşik ve özelliklerin farklı veri kümelerine aktarılmasını güçleştirebilir.

### 2.2. CNN ve transfer öğrenme

Konvolüsyonel sinir ağları, fundus görüntülerinden uçtan uca temsil öğrenebilmesi nedeniyle DR analizinde yaygınlaşmıştır. ResNet, DenseNet ve EfficientNet aileleri, çoğunlukla ImageNet üzerinde önceden eğitilmiş ağırlıklarla başlatılmakta ve retinal veri üzerinde ince ayarlanmaktadır. Bu yaklaşım, özellikle etiketli tıbbi görüntü sayısının sınırlı olduğu koşullarda sıfırdan eğitime göre uygulanabilir bir başlangıç noktasıdır.

EfficientNet ailesi, ağ derinliği, genişliği ve giriş çözünürlüğünü bileşik ölçekleme yoluyla dengelemesi bakımından öne çıkmaktadır. Chilukoti ve arkadaşları, EyePACS üzerinde eğitilen EfficientNet modellerini APTOS ve Messidor-2 veri kümelerine aktarmış; kendi deney protokollerinde EfficientNet-B3 ve model topluluğu için APTOS’ta 0,967, Messidor-2’de 0,944 QWK bildirmiştir [5]. Bu değerler veri alt kümeleri, etiket sürümleri, bölme stratejileri ve ön işleme farklılıklarından bağımsız, evrensel performans değerleri olarak yorumlanmamalıdır.

Güncel CNN çalışmalarında çok ölçekli özellik birleştirme, dikkat mekanizmaları, topluluk modelleri ve lezyon odaklı başlıklar da kullanılmaktadır [4,5]. Beş sınıfın sıralı niteliği nedeniyle standart softmax sınıflandırmasına alternatif olarak ordinal regresyon, kümülatif eşik tahmini ve QWK ile daha uyumlu amaç fonksiyonları araştırılmaktadır. Ancak bu alternatifler mevcut sistemin gerçek uygulamasında yer almamaktadır.

### 2.3. Vision Transformer ve retinal temel modeller

Vision Transformer (ViT) tabanlı yöntemler, görüntüyü yama dizileri olarak işleyerek uzun menzilli ilişkileri modellemeyi amaçlar. Swin Transformer gibi hiyerarşik mimariler, kaydırılmış pencere dikkati aracılığıyla hem yerel hem de daha geniş bağlamı kullanmaktadır. Araştırma raporlarında Swin-Tiny ve EVA-02 gibi modellerin küçük retinal lezyonları temsil etme potansiyeline dikkat çekilmiştir [14].

Retinal temel modeller bu yönelimi büyük miktarda etiketsiz görüntü üzerinde öz-gözetimli ön eğitime taşımaktadır. Raporda RETFound’un masked autoencoder yaklaşımıyla, Global RETFound genişlemesinin ise çok daha büyük ölçekli retinal veri ve DINOv2 benzeri yöntemlerle ilişkilendirildiği belirtilmektedir [14]. Bu modellerin temel vaadi, daha az etiketli veriyle hedef görevlere uyarlanabilmeleridir. Buna karşılık büyük ViT tabanlı modellerin bellek ve hesaplama gereksinimleri, Colab veya CPU sınırlı deneylerde önemli bir engel oluşturabilir. Mevcut çalışmada ViT veya retinal temel model uygulanmamıştır.

### 2.4. Ticari ve otonom sistemler

Ticari sistemlerin büyük bölümü doğrudan beş sınıflı derece üretmekten çok sevk gerektiren veya hafiften ileri DR olgularını saptamaya odaklanmaktadır. IDx-DR, daha sonraki adıyla LumineticsCore, bu alanın önde gelen örneklerinden biridir. FDA’nın 2018 tarihli De Novo kararında sistem, daha önce DR tanısı almamış diyabetli yetişkinlerde ve belirli bir kamera olan Topcon NW400 ile “more-than-mild DR” saptama amacıyla değerlendirilmiştir. FDA raporunda düzeltilmiş duyarlılık %87,2, özgüllük %90,7 ve görüntülenebilirlik %96,1 olarak verilmiştir [11].

Araştırma raporunda ayrıca EyeArt ve AEYE-DS gibi otonom sistemlerden söz edilmektedir [14]. Bununla birlikte bu ürünlerin belirli kullanım amacı, kamera uyumluluğu ve düzenleyici değerlendirme koşulları, genel amaçlı beş sınıflı derecelendirme yetkisi olarak yorumlanmamalıdır. Ticari sistemlerde görüntü kalitesi yetersiz olduğunda yeniden çekim veya yönlendirme akışının tanımlanması da yalnızca bir sınıflandırma skoru üretmenin yeterli olmadığını göstermektedir.

## 3. Mevcut Yöntemlerin Eksiklikleri

### 3.1. Hasta düzeyinde bölme yapılmaması

EyePACS ve benzeri veri kümelerinde aynı hastanın sağ ve sol gözü bulunabilir. Görüntü düzeyinde rastgele bölme, bu iki görüntünün farklı veri bölümlerine atanmasına yol açabilir. Hasta özgü anatomik ve görüntüleme özellikleri nedeniyle bu durum test performansını yapay biçimde yükseltebilir. Bu nedenle eğitim, doğrulama ve test bölümleri hasta kimliği bakımından ayrık olmalıdır.

Hasta kimliğinin bulunmadığı koşullarda rastgele görüntü bölmesi kullanmak metodolojik bir tavizdir ve açıkça raporlanmalıdır. Mümkünse dosya adları, metadata veya ayrı bir görüntü–hasta eşleme tablosu kullanılmalıdır.

### 3.2. Sınıf dengesizliği

DR yok sınıfının baskın olması, yalnızca doğruluğa göre optimize edilen bir modelin azınlık evrelerini ihmal etmesine neden olabilir. Şiddetli NPDR ve PDR gibi sınıflarda düşük örnek sayısı, hem model eğitiminin kararsızlaşmasına hem de performans tahmininin geniş belirsizlik taşımasına yol açar. Sınıf-ağırlıklı kayıp, dengeli örnekleme ve focal loss gibi yöntemler olası çözümlerdir; ancak birden fazla dengeleme tekniğinin aynı anda kullanılması hangi bileşenin yarar sağladığını belirsizleştirebilir.

### 3.3. Yalnız doğruluk raporlanması

Doğruluk, dengesiz veri kümelerinde çoğunluk sınıfını tercih eden modeller için yanıltıcı olabilir. Ayrıca beş derecenin sıralı yapısını dikkate almaz. QWK, tahmin ile gerçek derece arasındaki uzaklığı karesel olarak cezalandırdığı için bu görev açısından daha uygun bir birincil ölçüttür:

\[
w_{ij}=\frac{(i-j)^2}{(K-1)^2},
\qquad
\kappa_Q=
1-\frac{\sum_{i,j}w_{ij}O_{ij}}
{\sum_{i,j}w_{ij}E_{ij}}.
\]

Bununla birlikte QWK de tek başına yeterli değildir. Makro-F1, sınıf bazlı duyarlılık ve özgüllük, derece ortalama mutlak hatası ve ROC-AUC gibi tamamlayıcı ölçütler verilmelidir. Klinik açıdan anlamlı ikili ROC-AUC hesaplanıyorsa pozitif olgu tanımı, örneğin sınıf \( \geq 2 \), açıkça belirtilmelidir.

### 3.4. Dış doğrulama eksikliği

Aynı veri kümesinden ayrılmış test bölümündeki başarı, farklı merkezlerde genellenebilirliği kanıtlamaz. EyePACS, APTOS, Messidor-2, IDRiD ve DeepDRiD; popülasyon, cihaz, çözünürlük, görüntü kalitesi ve etiketleme protokolü bakımından farklıdır [3,6–8]. Bu nedenle bir kaynak veri kümesinde geliştirilen sistemin, model seçimine dahil edilmemiş bağımsız bir veri kümesinde değerlendirilmesi gerekir.

### 3.5. Açıklanabilirlik ve görüntü kalitesi

Isı haritaları veya attention görselleştirmeleri modelin kararında etkili bölgeleri incelemek için yararlı olabilir. Ancak Grad-CAM benzeri bir görselleştirme tek başına klinik açıklama veya güvenilirlik kanıtı değildir. Modelin kamera kenarları, metin, pozlama kusurları ya da başka ilgisiz ipuçlarına yönelip yönelmediği uzman incelemesiyle değerlendirilmelidir.

Ayrıca düşük kaliteli veya derecelendirilemez görüntüler için ayrı bir kalite kontrol mekanizmasının bulunmaması önemli bir eksikliktir. DeepDRiD çalışması, görüntü kalitesi tahmininin DR derecelendirmesiyle birlikte ele alınmasının önemini göstermektedir [6].

### 3.6. Cihaz ve popülasyon kayması

Kameralar arasındaki renk üretimi, görüş alanı ve çözünürlük farklılıkları model performansını etkileyebilir. Hastalık prevalansı, eşlik eden retinal bozukluklar ve demografik özellikler de veri dağılımını değiştirebilir. Tek merkezli veya tek cihazlı bir test, bu değişkenliği kapsamaz. Ticari sistemlere ilişkin düzenleyici kararların belirli kamera ve popülasyonlarla sınırlandırılması, bu sorunun uygulamadaki önemini göstermektedir [11].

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

## 6. Sınırlamalar ve Gelecek Çalışmalar

İlk sınırlama, kullanılan Kaggle veri dağıtımının hasta kimliği ve kaynak veri kökeninin eksiksiz biçimde doğrulanmasına duyulan gereksinimdir. Kod hasta kimliği bulunamazsa varsayılan olarak bölmeyi durdursa da hasta eşleme bilgilerinin doğruluğu ayrıca denetlenmelidir. Dengelenmiş bir türev veri kümesinin oluşturulma süreci de tekrar görüntü veya kaynak bölmeleri arasında sızıntı bulunup bulunmadığı açısından incelenmelidir.

İkinci sınırlama, \(224\times224\) giriş çözünürlüğünün mikroanevrizma gibi küçük lezyonları yeterince korumayabilmesidir. Gelecekte 384 veya 512 piksel girişler, aynı veri bölmesi korunarak karşılaştırılmalıdır. Bununla birlikte daha yüksek çözünürlüğün hesaplama maliyeti ve aşırı uyum riski birlikte değerlendirilmelidir.

Üçüncü olarak mevcut uygulamada siyah kenar kırpma, aydınlatma düzeltmesi, Ben Graham dönüşümü veya CLAHE bulunmamaktadır. Bu işlemler temel RGB hattına karşı tek tek ablasyon deneyleriyle sınanmalıdır. Çoklu seed tekrarı üç seed ile sınırlıdır; daha geniş tekrar ve çapraz doğrulama ile varyans tahmini güçlendirilmelidir.

Dördüncü olarak sistem standart beş çıkışlı nominal çapraz entropi kullanmaktadır. Ordinal regresyon, CORAL benzeri kümülatif hedefler veya uzak derece hatalarını doğrudan dikkate alan kayıplar aynı omurga ve veri bölmesiyle karşılaştırılabilir. Bu yöntemlerin yararı yalnızca QWK değil, nadir sınıf duyarlılığı ve kalibrasyon bakımından da incelenmelidir.

Beşinci ve en önemli sınırlama, bağımsız dış doğrulamanın bulunmamasıdır. Model seçimine dahil edilmeyen APTOS, Messidor-2, IDRiD veya DeepDRiD üzerinde değerlendirme yapılmalıdır. Sonuçlar cihaz, merkez, görüntü kalitesi ve mümkünse demografik alt gruplar bakımından ayrıştırılmalıdır. Etiket ölçekleri tam uyumlu değilse beş sınıflı skor zorlanmamalı; uyumlu bir ikili görev ayrıca tanımlanmalıdır.

Mevcut sistem derecelendirilemez görüntüleri saptayan bir kalite kontrol modülü veya açıklanabilirlik çıktısı içermemektedir. Gelecekte gradable/ungradable sınıflandırması, Grad-CAM veya Integrated Gradients gibi inceleme araçları ve IDRiD lezyon maskeleriyle konumsal değerlendirme araştırılabilir. Açıklama haritaları klinik doğruluk kanıtı olarak değil, hata analizi aracı olarak kullanılmalıdır.

Son olarak, tek merkezli retrospektif testlerden klinik kullanıma ilişkin çıkarım yapılamaz. Böyle bir hedef için prospektif değerlendirme, temsil edici cihaz ve popülasyon örneklemi, görüntü alınamaması akışı, insan gözetimi, veri koruma, önyargı analizi ve ilgili düzenleyici gereklilikler ayrı çalışma paketleri olarak ele alınmalıdır [9,11–13].

## 7. Sonuç

Bu çalışmada fundus fotoğraflarından beş sınıflı diyabetik retinopati derecelendirmesi için EfficientNet-B0 tabanlı, tekrarlanabilir bir araştırma hattı tanımlanmıştır. Sistemin başlıca güçlü yönleri; klinik sınıf sırasının açık biçimde korunması, hasta-bazlı grup bölmesi, eksik hasta kimliğinde güvenli varsayılan davranış, sınıf-ağırlıklı kayıp ve doğrulama QWK değerine göre checkpoint seçimidir. Test hattı yalnız doğrulukla sınırlı kalmayıp QWK, makro-F1, sevk edilebilir DR ROC-AUC, sınıf bazlı ölçütler, kalibrasyon ve hasta düzeyinde güven aralıkları üretmektedir.

Bununla birlikte tam eğitim sonuçları ve bağımsız dış doğrulama mevcut değildir. Bu nedenle model üstünlüğü, klinik yarar veya gerçek kullanım uygunluğu ileri sürülemez. Sonraki çalışmaların yüksek çözünürlük, ordinal öğrenme, görüntü kalitesi kontrolü, açıklanabilirlik ve çok merkezli dış doğrulamaya odaklanması gerekmektedir.

## Kaynaklar

[1] Wu, L., Fernandez-Loaiza, P., Sauma, J., Hernandez-Bogantes, E., & Masis, M. (2013). Classification of diabetic retinopathy and diabetic macular edema. *World Journal of Diabetes, 4*(6), 290–294. DOI: 10.4239/wjd.v4.i6.290.

[2] Gulshan, V., Peng, L., Coram, M., Stumpe, M. C., Wu, D., Narayanaswamy, A., Venugopalan, S., Widner, K., Madams, T., Cuadros, J., Kim, R., Raman, R., Nelson, P. C., Mega, J. L., & Webster, D. R. (2016). Development and validation of a deep learning algorithm for detection of diabetic retinopathy in retinal fundus photographs. *JAMA, 316*(22), 2402–2410. DOI: 10.1001/jama.2016.17216.

[3] Papadopoulos, A., Topouzis, F., & Delopoulos, A. (2021). An interpretable multiple-instance approach for the detection of referable diabetic retinopathy in fundus images. *Scientific Reports, 11*, 14326. DOI: 10.1038/s41598-021-93632-8.

[4] Yan, X., Lei, S., Hu, L., Qin, M., & Wu, N. (2026). Diagnostic accuracy and clinical performance of deep learning models for grading diabetic retinopathy: A systematic review and meta-analysis. *Frontiers in Endocrinology, 17*, 1853785. DOI: 10.3389/fendo.2026.1853785.

[5] Chilukoti, S. V., Shan, L., Tida, V. S., Maida, A. S., & Hei, X. (2024). A reliable diabetic retinopathy grading via transfer learning and ensemble learning with quadratic weighted kappa metric. *BMC Medical Informatics and Decision Making, 24*, 37. DOI: 10.1186/s12911-024-02446-x.

[6] Liu, R., Wang, X., Wu, Q., Dai, L., Fang, X., Yan, T., et al. (2022). DeepDRiD: Diabetic retinopathy-Grading and image quality estimation challenge. *Patterns, 3*(6), 100512. DOI: 10.1016/j.patter.2022.100512.

[7] Asia Pacific Tele-Ophthalmology Society. (2019). *APTOS 2019 Blindness Detection: Competition data description*. Kaggle yarışma sayfası.

[8] Porwal, P., Pachade, S., Kamble, R., Kokare, M., Deshmukh, G., Sahasrabuddhe, V., & Meriaudeau, F. (2018). Indian diabetic retinopathy image dataset (IDRiD): A database for diabetic retinopathy screening research. *Data, 3*(3), 25. DOI: 10.3390/data3030025.

[9] Tejani, A. S., et al. (2024). Checklist for Artificial Intelligence in Medical Imaging (CLAIM): 2024 update. *Radiology: Artificial Intelligence*. DOI: 10.1148/ryai.240300.

[10] Rasta, S. H., Partovi, M. E., Seyedarabi, H., & Javadzadeh, A. (2015). A comparative study on preprocessing techniques in diabetic retinopathy retinal images: Illumination correction and contrast enhancement. *Journal of Medical Signals and Sensors, 5*(1), 40–48.

[11] U.S. Food and Drug Administration. (2018). *De Novo classification request for IDx-DR: DEN180001*. FDA.

[12] European Commission. (n.d.). *Artificial intelligence in healthcare*. Directorate-General for Health and Food Safety.

[13] Liu, X., Cruz Rivera, S., Moher, D., Calvert, M. J., & Denniston, A. K. (2020). Reporting guidelines for clinical trial reports for interventions involving artificial intelligence: The CONSORT-AI Extension. *BMJ, 370*, m3164. DOI: 10.1136/bmj.m3164.

[14] *Gemini araştırma raporunda verilen kaynaklar:* “RETFound (Nature, 2023) & Global RETFound (2025): Moorfields / UCL RETFound Detayları | Global RETFound Duyurusu”; “Ben Graham ve GreenBen Ön İşleme Araştırması (arXiv, 2024): Diabetic Retinopathy Image Classification Based on GreenBen”; “Quadratic Weighted Kappa ve Topluluk Yaklaşımı: Tymchenko et al. — Deep Learning Approach to DR Detection”; “FDA Onaylı Otonom DR Sistemleri Karşılaştırması (2026): Autonomous AI Diabetic Eye Exams Compared (2026) | AEYE-DS Klinik Bilgileri.”