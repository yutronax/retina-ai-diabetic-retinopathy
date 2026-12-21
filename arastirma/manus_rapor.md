# Retina Fundus Görüntülerinden Derin Öğrenme ile Diyabetik Retinopati Derecelendirme: Yöntemler, Veri Kümeleri ve Proje Yol Haritası

# Deep Learning-Based Diabetic Retinopathy Grading from Retinal Fundus Images: Methods, Datasets, and a Project Roadmap

## 1. Özet

### Türkçe özet

Diyabetik retinopatinin (DR) fundus fotoğraflarından beş şiddet düzeyinde otomatik derecelendirilmesi, sınıf dengesizliği, komşu evrelerin görsel benzerliği, görüntü kalitesi değişkenliği ve veri kümeleri arasındaki dağılım farkları nedeniyle güçtür. Bu rapor, APTOS, EyePACS, Messidor, IDRiD ve DeepDRiD veri kümelerini; transfer öğrenme, CNN ve transformer tabanlı modelleri; sınıf dengesizliği ve ön işleme stratejilerini; quadratic weighted kappa (QWK) başta olmak üzere değerlendirme ölçütlerini ve klinik/regülasyon gerekliliklerini inceler. Önerilen proje yaklaşımı, ImageNet ön-eğitimli EfficientNet-B0/B2 veya ResNet-50 ile güvenilir bir başlangıç çizgisi kurmak, hasta düzeyinde ayrık bölme kullanmak, ordinal kayıp ve sınıf-ağırlıklı kayıpları kontrollü ablasyonlarla karşılaştırmak ve APTOS ya da Messidor-2 üzerinde dış test yapmaktır. Proje verisi ve çalıştırma sonuçları sağlanmadığından performans sonucu bildirilmemiştir. Beklenen katkı, yalnızca yüksek accuracy değil; QWK, sınıf bazlı duyarlılık, kalibrasyon, güven aralıkları ve hata örnekleriyle değerlendirilen tekrarlanabilir bir deney protokolüdür.

**Anahtar kelimeler:** diyabetik retinopati, fundus görüntüsü, derin öğrenme, transfer öğrenme, ordinal sınıflandırma, sınıf dengesizliği, quadratic weighted kappa.

### English abstract

Automated five-grade diabetic retinopathy (DR) assessment from fundus photographs is difficult because of class imbalance, visual similarity between adjacent grades, variable image quality, and distribution shifts across datasets. This report reviews APTOS, EyePACS, Messidor, IDRiD, and DeepDRiD; transfer learning and CNN/transformer approaches; imbalance handling and image preprocessing; evaluation measures, particularly quadratic weighted kappa (QWK); and clinical and regulatory considerations. For the project, we recommend establishing a baseline with an ImageNet-pretrained EfficientNet-B0/B2 or ResNet-50, splitting data at the patient level, comparing ordinal and class-weighted objectives through controlled ablations, and conducting external testing on APTOS or Messidor-2. Since project data and experimental outputs were not provided, no project performance result is claimed. The proposed contribution is a reproducible evaluation protocol that reports QWK, per-grade sensitivity, calibration, confidence intervals, and error cases rather than accuracy alone.

**Keywords:** diabetic retinopathy, fundus image, deep learning, transfer learning, ordinal classification, class imbalance, quadratic weighted kappa.

## 2. Giriş

Diyabetik retinopati, diyabete bağlı retinal mikrovasküler hasarın ilerleyici bir biçimidir. Uluslararası klinik şiddet ölçeği beş düzey tanımlar: DR yok, hafif non-proliferatif DR (NPDR), orta NPDR, ağır NPDR ve proliferatif DR (PDR). Ağır NPDR değerlendirmesinde ETDRS 4:2:1 kuralı kullanılır; PDR neovaskülarizasyon gibi bulgularla tanımlanır. Bu sınıflar sıralıdır: 4. sınıf ile 3. sınıf arasındaki hata, 4. sınıf ile 0. sınıf arasındaki hatadan klinik anlamda daha az uzaktır. [1]

Derin evrişimli sinir ağları (CNN), geniş ölçekli fundus verilerinde DR bulgularını öğrenerek uzman değerlendirmesini destekleyebilir. Gulshan ve arkadaşlarının çalışması 128.175 görüntüden oluşan geliştirme verisi ve iki bağımsız test kümesiyle, *referable DR* saptamada yüksek ayırt edicilik bildirdi. Ancak bu çalışma, beş sınıflı evre tahmininden farklı olarak sevk gerektirebilecek hastalığı ikili sınıflandırma biçiminde ele aldı. Bu ayrım önemlidir: bir çalışmanın ikili AUC başarısı, beş sınıf derecelendirme performansıyla doğrudan karşılaştırılamaz. [2]

Beş sınıflı hedefte en sık görülen sorunlardan biri dengesiz dağılımdır. EyePACS/Kaggle verisinde No DR örnekleri çoğunluktadır; ağır NPDR ve PDR sınıfları görece azdır. Tek uzman derecelendirmesiyle oluşturulan etiketler de referans standardındaki belirsizliği artırabilir. Çalışmalar, uzman paneliyle gözden geçirilmiş veya uzlaşıyla etiketlenmiş örneklerin değerlendirme niteliğini iyileştirebildiğini göstermektedir. [3]

Bu nedenle bu proje için yöntem üstünlüğü, yalnızca en yüksek doğruluğu elde eden ağ olarak tanımlanmamalıdır. Hasta bazında veri sızıntısını önlemek, dış testte performansı korumak, nadir ve klinik açıdan önemli sınıfların duyarlılığını raporlamak, belirsiz görüntüleri ayırmak ve modelin hangi lezyonlara dayandığını hata analiziyle incelemek daha anlamlı hedeflerdir. 2026 tarihli bir sistematik derleme, beş sınıflı görevde özellikle hafif NPDR ve komşu NPDR evrelerini ayırmanın zor kaldığını, çalışmalar arasında yöntemsel farklılıkların ve dış test ihtiyacının sürdüğünü bildirir. [4]

### 2.5. İlgili çalışmalar

**Büyük ölçekli derin öğrenme ve klinik doğrulama.** Gulshan ve arkadaşları ImageNet ön-eğitimli Inception tabanlı yaklaşımı 128.175 görüntüyle geliştirmiş, EyePACS-1 ve Messidor-2 üzerinde değerlendirmiştir. *Referable DR* için ROC-AUC değerleri sırasıyla 0,991 ve 0,990 olarak bildirilmiştir. Bu çalışma metodolojik olarak güçlü bir klinik tanısal doğruluk örneğidir; fakat beş sınıf yerine sevk edilebilir hastalık tespiti yaptığı için proje QWK sonuçlarına doğrudan emsal değildir. [2]

**Transfer öğrenme ve topluluklar.** Chilukoti ve arkadaşları EfficientNet modellerini EyePACS’ta eğitip APTOS ve Messidor-2’ye aktarmış, kendi deney düzenlerinde EyePACS ön-eğitiminin hedef veri kümelerinde yararlı olabileceğini bildirmiştir. Makalede EfficientNet-B3 ve model topluluğu ile APTOS’ta QWK 0,967, Messidor-2’de 0,944 raporlanmıştır. Bu sayılar evrensel SOTA olarak yorumlanmamalıdır: veri alt kümeleri, etiket sürümleri, bölme stratejileri, görüntü ön işleme ve test seti büyüklüğü aynı olmayabilir. Aynı makaledeki sonuçlar, model seçimi için başlangıç referansıdır; bağımsız bir yeniden üretim ve dış testin yerini tutmaz. [5]

**Güncel mimari yönelimleri.** Literatürde EfficientNet gibi ölçeklenebilir CNN’ler, ResNet/DenseNet tabanlı transfer öğrenme, attention ve çok-ölçekli özellik birleştirme, transformer/CNN hibritleri ve lezyon odaklı yaklaşımlar görülmektedir. Beş sınıf doğal olarak ordinal olduğundan, standart softmax sınıflandırmasına ek olarak ordinal regresyon, kümülatif eşik tahmini, beklenen sınıf derecesi kaybı ve QWK ile uyumlu hedefler araştırılmaktadır. Bu yönelimler, sıralı hata maliyetini doğrudan modele yansıtmayı amaçlar. Bununla birlikte, tek bir veri kümesinde bildirilen yüksek skorlar yeni bir mimarinin genel olarak en iyi olduğunu kanıtlamaz. Farklı yayınların veri sızıntısı kontrolleri, referans standartları, sınıf birleştirmeleri ve test protokolleri aynı değildir. [4] [5]

**Veri kalitesi ve görüntü kalitesi.** Kaggle-EyePACS görüntülerinin değişken cihaz, çözünürlük ve çekim koşulları vardır; düşük odak, aşırı pozlama ve artefaktlar sınıflandırmayı etkiler. Messidor-2 için farklı uzman panellerinden gelen derecelendirmeler kullanılabilir; dolayısıyla “Messidor-2 sonucu” tek başına tam bir protokol tanımı değildir. DeepDRiD yarışması DR derecelendirmesinin yanında görüntü kalitesini de ele alarak bu kalite kontrol aşamasının önemini görünür kılmıştır. [3] [6]

## 3. Yöntem

### 3.1. Görev ve etiketlerin tanımlanması

Projenin hedefi beş sınıflı sınıflandırma olarak sabitlenmelidir. Sınıf eşlemesi şu biçimde tutulabilir: `0 = No_DR`, `1 = Mild`, `2 = Moderate`, `3 = Severe`, `4 = Proliferative`. Veri kümesindeki resmi tanımlar ve etiketleme kılavuzu bu eşlemeyle doğrulanmalıdır. Özellikle Messidor veri sürümleri ve farklı uzman panelleri arasında sınıf tanımlarını karıştırmamak gerekir. Hedef, tek göz görüntüsüne ait etiket ise bir hastanın iki gözü de varsa iki görüntü aynı train/validation/test bölümüne atanmalıdır.

### 3.2. Veri kümeleri ve kullanım amacı

| Veri kümesi | Kapsam ve güçlü yanı | Sınırlama ve önerilen kullanım | Erişim |
|---|---|---|---|
| APTOS 2019 | Beş sınıf (0–4); farklı kliniklerden ve koşullardan görüntüler. Yarışma sayfası görüntü ve etiket gürültüsünü, bulanıklık ve pozlama farklarını açıkça belirtir. | Yaklaşık 3.662 etiketli eğitim görüntüsü literatürde yaygın olarak raporlanır. Küçük veri olduğundan ana eğitim kümesi olmaktan çok fine-tuning, kıyaslama ve dış test için uygundur. Kullanım yarışma kurallarına tabidir. | [APTOS 2019 Kaggle](https://www.kaggle.com/competitions/aptos2019-blindness-detection/data) |
| EyePACS / Kaggle DR | Büyük ölçekli, beş sınıflı ve çeşitli görüntüleme koşullarını kapsayan kaynak. Kaggle eğitim bölümünde 35.126 etiketli görüntü raporlanmıştır. | Belirgin sınıf dengesizliği ve tek derecelendirici kaynaklı etiket gürültüsü bulunabilir. Hasta bazında bölme ve görüntü kalitesi kontrolü gerekir. Kaggle test etiketleri genel olarak açık değildir. | [EyePACS/Kaggle DR makale ve veri tanımı](https://pmc.ncbi.nlm.nih.gov/articles/PMC8275626/) |
| Messidor-1 | Yaklaşık 1.200 görüntü; uzman anotasyonlarıyla yaygın kullanılan tarihsel benchmark. | Yaygın sürümlerde dört şiddet düzeyi vardır; beş sınıfa dönüştürmeden önce sınıf tanımı ve etiket kaynağı doğrulanmalıdır. Küçük ve görece eski bir kümedir. | [Messidor resmî sayfası](https://www.adcis.net/en/third-party/messidor/) |
| Messidor-2 | 1.748 görüntü, 874 inceleme; uzman paneli etiketleri ve bağımsız değerlendirmede kullanımıyla değerlidir. | Görüntü başına ve hasta başına etiket sürümleri farklı olabilir; kullanılan referans etiket açıkça belirtilmelidir. Dış test için uygundur. | [Messidor-2 veri erişim açıklaması](https://www.adcis.net/en/third-party/messidor2/) |
| IDRiD | 516 görüntü; beş düzey DR ve DME etiketleri, ayrıca 81 görüntüde lezyon maskeleri ve retinal yapı işaretleri vardır. | Tek merkezli, Hindistan kaynaklı ve küçük örneklemlidir. Lezyon açıklanabilirliği/yardımcı görev ve dış test için değerlidir; ana eğitimde tek başına yetersiz kalabilir. | [IDRiD veri kümesi](https://ieee-dataport.org/open-access/indian-diabetic-retinopathy-image-dataset-idrid) |
| DeepDRiD | 500 hastadan 2.000 standart fundus görüntüsü ve 128 hastadan 256 ultra geniş alan görüntüsü; DR derecesi ve kalite anotasyonları. | Standart fundus ve ultra geniş alan görüntülerini ayrı protokoller olarak ele almak gerekir. Görüntü kalitesi modülü ve alan kayması araştırmaları için elverişlidir. | [DeepDRiD GitHub](https://github.com/deepdrdoc/DeepDRiD) |

EyePACS ve Messidor-2 verileri üzerine yapılan inceleme, EyePACS etiketlerinin tek uzman derecelendirmesine, Messidor-2’nin ise çoklu uzman derecelendirme/uzlaşı seçeneklerine dayanabildiğini bildirir. Bu fark, aynı model için veri kümeleri arası skor farkının yalnızca mimariden kaynaklanmadığını gösterir. [3] APTOS’un resmi yarışma açıklaması da beş sınıf ölçeğini ve görüntülerdeki kalite/etiket gürültüsünü belirtir. [7] IDRiD, 516 görüntü, DR/DME anotasyonları ve lezyon maskeleriyle küçük fakat yorumlanabilirlik odaklı bir kaynaktır. [8] DeepDRiD ise görüntü kalitesi ve derecelendirmeyi aynı yarışma içinde ele alır. [6]

### 3.3. Veri bölme ve sızıntının önlenmesi

Öncelik hasta düzeyinde ayrık bölmedir. Aynı hastaya ait sağ ve sol göz görüntüleri, kopyalar veya seri çekimler farklı bölümlere dağılmamalıdır. Kaynak veri hasta kimliği sağlamıyorsa, tekrar görüntüleri tespit etmek ve mümkün olduğunca grup temelli bölme yapmak gerekir. Yaygın bir başlangıç düzeni %70 eğitim, %15 model seçimi ve %15 kilitli testtir; ancak küçük örneklemde hasta düzeyinde stratified 5-fold çapraz doğrulama daha istikrarlı tahmin verebilir. Seçim yöntemi önceden belirlenmeli ve final test kümesine model seçimi boyunca bakılmamalıdır. CLAIM 2024 rehberi veri bölümlemesinin oranını ve hasta/görüntü düzeyini, dış test kümesini, yazılımı ve model parametrelerinin başlangıcını açıkça raporlamayı önerir. [9]

Birden fazla veri kümesi mevcutsa ana deney iki bölümde tasarlanabilir: (1) kaynak veri üzerinde hasta düzeyinde iç test; (2) hiçbir eğitim/ayar örneği olarak kullanılmayan hedef veri kümesinde dış test. Örneğin EyePACS üzerinde eğitim, APTOS ve/veya Messidor-2 üzerinde dış test yapılabilir. Etiket tanımları uyumsuzsa tek bir beş sınıflı skor üretmek yerine uyumlu alt görev (örn. referable DR) ayrıca ve açıkça tanımlanmalıdır.

### 3.4. Ön işleme

Ön işleme, retinal alanı modelin girişinde tutarlı hale getirmeli; patolojik lezyonları silmemeli veya sınıf ipucu olabilecek artefaktları yapay biçimde oluşturmamalıdır. Önerilen başlangıç hattı şöyledir:

1. Görüntüyü RGB’ye çevir, bozuk dosya ve tekrarları tespit et. Siyah kenarları retinal alanın dairesel maskesi ya da eşik tabanlı sınır kutusuyla kırp.
2. En-boy oranını koruyarak 300–512 piksel civarında sabit girişe ölçekle. CPU sınırlıysa önce 256–320 piksel ile temel deney, sonra en iyi iki yöntemde 384–512 piksel karşılaştır.
3. Ön-eğitimli ağırlıkların beklediği kanal normalizasyonunu kullan. Aydınlatma ve renk dağılımı veri kümeleri arasında değiştiği için RGB renk bilgisini varsayılan olarak koru.
4. CLAHE, gamma/aydınlatma düzeltmesi, dairesel maske veya yüksek geçiren filtreyi otomatik olarak zorunlu kabul etme. Önce temel RGB hattını çalıştır; sonra her işlemi tek tek ablasyonla karşılaştır. CLAHE bazı retinal görüntü işleme amaçlarında kontrastı artırabilir, ancak bütün görüntü sınıflandırmalarında evrensel fayda sağlamaz. [10]
5. Eğitimde küçük açılarla döndürme, yatay çevirme (göz tarafı bilgisinin hedef olmadığı durumda), hafif parlaklık/kontrast ve renk jitter’ı uygula. Dikey çevirme, aşırı renk değişimi ve anatomiyi değiştiren dönüşümlerden kaçın. Artırma sadece eğitim verisine uygulanır.

Düşük kaliteli görüntüler ayrı bir “gradable/ungradable” kalite kontrol hedefi olarak etiketlenebiliyorsa, iki-aşamalı yaklaşım değerlendirilebilir: önce kalite kontrol, sonra DR derecesi. Kalite etiketleri yoksa bu çıktıyı uydurmak yerine görüntü kalite örneklemi uzman tarafından incelenmeli ve başarısız görüntüler raporlanmalıdır.

### 3.5. Model ve eğitim planı

**Başlangıç modeli:** Torchvision veya timm üzerinden ImageNet ön-eğitimli EfficientNet-B0/B2 ya da ResNet-50. Sınıflandırma başlığı 5 çıktılı softmax olarak değiştirilir. Küçük veri ve CPU koşulunda B0/ResNet-18 daha hızlıdır; B2/B3 daha yüksek çözünürlükte lezyonları koruyabilir ancak hesaplama maliyetini artırır. Önce son sınıflandırma katmanı eğitilip ardından tüm ağ düşük öğrenme oranıyla fine-tune edilebilir.

**Ordinal alternatif:** Beş sınıfı beş bağımsız nominal etiket olarak ele almak yerine, dört kümülatif eşik tahmin edilir: sınıfın 0’dan büyük, 1’den büyük, 2’den büyük ve 3’ten büyük olma olasılığı. Bu çıktı monotonlukla tutarlı olmalıdır. Alternatif olarak sınıf olasılıklarından beklenen not hesaplanıp etiketle mutlak/squared ordinal hata üzerinden karşılaştırılabilir. Standart softmax baseline korunmalı; ordinal model aynı veri bölmesi ve omurgayla kıyaslanmalıdır.

**Eğitim ayarları:** AdamW, başlangıç öğrenme oranı 1e-4–3e-4, weight decay 1e-4, 10–30 epoch ve validation QWK’ye göre early stopping makul başlangıç aralığıdır. Küçük batch boyutu, mixed precision yalnızca GPU’da, cosine decay veya ReduceLROnPlateau kullanılabilir. CPU’da önbelleğe alma, `num_workers` ayarı, önceden yeniden boyutlandırılmış görüntü ve daha küçük giriş çözünürlüğü süreyi düşürür. Google Colab’da GPU kullanılabiliyorsa aynı sabit seed ve aynı bölmelerle hızlandırılmış tekrar yapılabilir. En az 3 seed ile ortalama ve standart sapma raporlamak, tek koşunun şansına aşırı güvenmeyi azaltır.

### 3.6. Sınıf dengesizliği

Önerilen karşılaştırma, her koşulda tek bir dengeleme tekniğini değiştirerek yapılmalıdır:

- **Sınıf ağırlıklı cross-entropy:** Sınıf ağırlığı eğitim bölümündeki ters frekans veya etkili örnek sayısı ile belirlenir. Çok büyük ağırlıklar nadir sınıflarda kararsız eğitime neden olabileceğinden normalize edilmelidir.
- **WeightedRandomSampler:** Azınlık sınıflarını daha sık örnekler. Sınıf ağırlıklı kayıpla birlikte aşırı düzeltme yaratabileceğinden ikisini eşzamanlı kullanmak ancak ayrı bir deney olarak gerekçelendirilmelidir.
- **Focal loss:** Zor örneklere ağırlık verir; fakat azınlık sınıf sorununun otomatik çözümü değildir. Gamma ve alpha değerleri yalnızca model-seçim verisinde ayarlanmalıdır.
- **Ordinal kayıp:** Sınıf sırasını korur ve uzak derece hatalarını daha fazla cezalandırabilir. QWK ile birlikte denenebilir.
- **Veri artırma:** Sınıf koşullu örnekleme ile birlikte yalnızca eğitim setinde kullanılır. Sentetik örnek üretimi kullanılırsa klinik gerçekçiliği kontrol edilmeli ve gerçek örnek performansı ayrıca raporlanmalıdır.

Birincil öneri, baseline cross-entropy ve makul sınıf ağırlıklı CE’yi karşılaştırmak; ardından weighted sampler veya ordinal hedefi birer birer eklemektir. Aynı anda focal loss, oversampling, agresif artırma ve class weights eklemek, hangi unsurun yararlı olduğunu belirsizleştirir.

### 3.7. Değerlendirme metrikleri ve formüller

**Quadratic weighted kappa (QWK)** sınıf sırasını dikkate alır. Gözlenen karmaşıklık matrisi `O`, bağımsız tahmin varsayımındaki beklenen matris `E`, `K` sınıf sayısı olsun. Ağırlık matrisi ve QWK şöyle tanımlanabilir:

\[
w_{ij}=\frac{(i-j)^2}{(K-1)^2},\qquad
\kappa_Q=1-\frac{\sum_{i=0}^{K-1}\sum_{j=0}^{K-1}w_{ij}O_{ij}}
{\sum_{i=0}^{K-1}\sum_{j=0}^{K-1}w_{ij}E_{ij}}.
\]

QWK 1’e yaklaştıkça uyum artar; 0 yaklaşık şans düzeyinde uyuma, negatif değerler şanstan kötü uyuma işaret eder. QWK tek başına yeterli değildir. Sınıf dağılımından etkilenir ve nadir PDR sınıfındaki duyarlılığın yüksek olduğu anlamına gelmez.

Her sınıf için precision, recall/sensitivity ve F1 raporlanmalıdır:

\[
\text{Precision}_c=\frac{TP_c}{TP_c+FP_c},\qquad
\text{Recall}_c=\frac{TP_c}{TP_c+FN_c},
\]

\[
F1_c=2\frac{\text{Precision}_c\cdot\text{Recall}_c}
{\text{Precision}_c+\text{Recall}_c}.
\]

Accuracy, macro-F1 ve sınıf bazlı duyarlılık birlikte sunulmalıdır; ayrıca 0–4 dereceleri arasında ortalama mutlak derece hatası verilebilir:

\[
\mathrm{MAE}_{grade}=\frac{1}{N}\sum_{n=1}^{N}|y_n-\hat{y}_n|.
\]

ROC-AUC beş sınıfta one-vs-rest biçiminde sınıf bazında ve macro/weighted ortalama olarak belirtilmelidir. Klinik sevk kararına yönelik ikili ROC, ancak eşik tanımı açıkça verildiğinde eklenmelidir. Güven aralıkları hasta düzeyinde bootstrap ile hesaplanmalıdır. Tahmin olasılıklarının kalibrasyonu reliability diagram, Brier skoru veya Expected Calibration Error ile incelenebilir. Confusion matrix hem ham sayılarla hem satır-normalize yüzdelerle verilmelidir.

### 3.8. Klinik ve regülasyon notları

Bir araştırma prototipi, klinik tanı aracı veya onaylı tıbbi cihaz değildir. Klinik kullanıma yönelik iddia, amaçlanan kullanımın tanımını, temsil edici hasta ve cihaz örneklemini, dış merkez doğrulamasını, görüntü alınamaması/kalite yetersizliği akışını, insan gözetimini ve klinik iş akışındaki etkileri gerektirir.

FDA’nın IDx-DR De Novo kararı, 2018’de belirli bir cihazla (Topcon NW400) ve belirli bir popülasyonda (daha önce DR tanısı almamış diyabetli yetişkinler) *more-than-mild DR* saptama endikasyonu verdi. FDA değerlendirmesinde düzeltilmiş duyarlılık %87,2, özgüllük %90,7 ve görüntülenebilirlik %96,1 olarak raporlandı. Bu yetkilendirme, tüm kamera ve popülasyonlarda beş evreyi derecelendiren genel bir onay anlamına gelmez. Cihaz yetersiz görüntü veya sonuç üretemediğinde yeniden çekim/yönlendirme akışı da tanımlanmıştır. [11]

Avrupa Birliği’nde tıbbi amaçlı AI yazılımları AI Act ile MDR/IVDR gerekliliklerinin kesişiminde ele alınabilir. Avrupa Komisyonu, yüksek riskli sağlık AI sistemleri için risk yönetimi, yüksek kaliteli veri, kullanıcı bilgilendirmesi ve insan gözetimi gibi yükümlülükleri açıklar. Projede klinik kullanım iddiası kurulacaksa hedef pazar ve kullanım amacı temelinde güncel mevzuat, kalite yönetimi, klinik kanıt ve veri koruma gereklilikleri uzmanlarla değerlendirilmelidir. [12]

Raporlama açısından CLAIM 2024, veri bölümleme seviyesinin, referans standardın, model başlangıç ağırlıklarının, yazılım sürümlerinin, dış testlerin, belirsizlik aralıklarının ve sınıf dengesizliğinin belirtilmesini önerir. Klinik deney aşamasına geçilirse CONSORT-AI, AI müdahalesinin nasıl kullanıldığını, kullanıcı-model etkileşimini, girdileri/çıktıları ve hata örneklerini raporlamaya yardımcı olur. [9] [13]

## 4. Deneysel Sonuçlar

Bu rapor hazırlanırken proje veri dosyaları, çalıştırma kayıtları, tahminler veya confusion matrix sağlanmadı. Bu nedenle proje accuracy, QWK, ROC eğrisi ya da sınıf bazlı metrikleri için sayı üretilmemiştir. Aşağıdaki tablolar eğitim tamamlandığında gerçek test tahminleriyle doldurulmalıdır. Test kümesinin sonuçlarına bakarak hiperparametre seçilmemelidir.

**Tablo 1. Model karşılaştırma tablosu — test bölmesinde doldurulacak.**

| Model | Eğitim stratejisi | Accuracy | Macro-F1 | QWK | Grade-MAE | Macro AUC | Not |
|---|---|---:|---:|---:|---:|---:|---|
| EfficientNet-B0 | ImageNet + CE | — | — | — | — | — | Baseline |
| EfficientNet-B0 | ImageNet + sınıf-ağırlıklı CE | — | — | — | — | — | Dengesizlik ablation’ı |
| EfficientNet-B0 | ImageNet + ordinal loss | — | — | — | — | — | Sıralı hedef ablation’ı |
| ResNet-50 | ImageNet + CE | — | — | — | — | — | CNN karşılaştırması |

**Tablo 2. Sınıf bazında sonuçlar.**

| Gerçek sınıf | Precision | Recall / sensitivity | F1-score | Test örnek sayısı |
|---|---:|---:|---:|---:|
| No_DR | — | — | — | — |
| Mild | — | — | — | — |
| Moderate | — | — | — | — |
| Severe | — | — | — | — |
| Proliferative | — | — | — | — |

**Confusion matrix.** Satırlar gerçek sınıf, sütunlar tahmin edilen sınıf olmalıdır. Önce sayısal matris, ardından satır-normalize sürüm verilmelidir.

| Gerçek \ Tahmin | No_DR | Mild | Moderate | Severe | Proliferative |
|---|---:|---:|---:|---:|---:|
| No_DR | — | — | — | — | — |
| Mild | — | — | — | — | — |
| Moderate | — | — | — | — | — |
| Severe | — | — | — | — | — |
| Proliferative | — | — | — | — | — |

ROC eğrileri, her sınıf için one-vs-rest ve sınıflar arası ortalama yaklaşımı belirtilerek sunulmalıdır. Şekil açıklamasında kullanılan test kümesi, sınıf tanımı ve AUC güven aralığı yer almalıdır. Ayrıca en az 10–20 hatalı örnek incelenmeli; ardışık evre karışıklığı, görüntü kalitesi, retinal lezyonlar, kamera/aydınlatma ve olası veri etiketi sorunu ayrı kategorilerde not edilmelidir. ROC, confusion matrix ve metrik tablosu test sonuçları elde edilince rapora eklenmelidir; ekran görüntüleri tek başına sayısal tablo yerine kullanılmamalıdır.

2026 meta-analizinde 41 çalışmanın beş sınıflı görevleri bir araya getirildiğinde pooled sensitivity sınıflara göre değişmiştir: No DR için %95,19; hafif NPDR için %72,06; orta NPDR için %84,33; ağır NPDR için %75,84 ve PDR için %78,82. Bu değerler farklı çalışmaları birleştiren literatür özetidir; proje için hedef veya beklenen skor olarak kullanılmamalıdır. Komşu evrelerdeki güçlük ve protokol farklılıkları, dış test ve sınıf bazlı raporlamanın gereğini destekler. [4]

## 5. Sonuç değerlendirme

Beş sınıflı DR derecelendirme projesinde güçlü ve savunulabilir sonuç, tek bir benchmark üzerinde yüksek accuracy elde etmekten çok; hasta düzeyinde sızıntısız bölme, şeffaf etiket tanımı, QWK ve sınıf bazlı duyarlılık, güven aralıkları ve bağımsız dış testin birlikte sunulmasıyla elde edilir. Bu nedenle projede ilk olarak EfficientNet-B0 veya ResNet-50 transfer öğrenme baseline’ı kurulmalı; ardından ön işleme, sınıf ağırlığı/örnekleme ve ordinal hedefler kontrollü ablation’larla karşılaştırılmalıdır. APTOS küçük ölçekli beş sınıf kıyaslaması, EyePACS geniş ölçekli eğitim, Messidor-2 veya DeepDRiD ise dış test ve kalite/genelleme incelemesi için uygun seçeneklerdir.

**Proje için öncelikli iyileştirme planı:**

1. Etiket eşlemesini ve veri lisansını dondurun; hasta/iki göz kimliğiyle grup bazında bölün.
2. ImageNet ön-eğitimli EfficientNet-B0 ile temel modeli kurun. Seed, PyTorch/torchvision sürümü, çözünürlük ve bölme dosyalarını sabitleyin.
3. Accuracy yanında QWK, macro-F1, sınıf bazlı recall, grade-MAE ve hasta-bootstrap %95 güven aralıklarını raporlayın.
4. Baseline’a karşı sınıf-ağırlıklı CE, weighted sampler ve ordinal loss’u ayrı deneyler olarak sınayın. Nadir sınıfların duyarlılığında artış olup olmadığını kontrol edin.
5. RGB temel hattını CLAHE/renk normalizasyonu/çözünürlük varyantlarıyla ablasyon edin. Yalnız validation sonucuna dayanarak tercih yapın.
6. Kullanılmayan veri kümesinde dış test yapın. Performans düşüşünü sınıf, cihaz ve görüntü kalitesi katmanlarında çözümleyin.
7. Hatalı ve belirsiz örnekleri uzman incelemesine açın. Grad-CAM/attention haritalarını açıklama aracı olarak kullanın; klinik güvenilirliğin kanıtı gibi sunmayın.
8. Klinik araca dönüşüm hedefleniyorsa görüntü alınamaması iş akışını, insan gözetimini, önyargı değerlendirmesini, prospektif klinik performansı ve ilgili düzenleyici yolu ayrı çalışma paketleri olarak planlayın.

Bu protokol, eldeki PyTorch ve CPU/Colab kısıtlarıyla uygulanabilir bir araştırma başlangıcı sağlar. Gerçek proje sonuçları eklenmeden model üstünlüğü veya klinik yarar sonucu çıkarılamaz.

## 6. Kaynaklar

[1] Wu, L., Fernandez-Loaiza, P., Sauma, J., Hernandez-Bogantes, E., & Masis, M. (2013). Classification of diabetic retinopathy and diabetic macular edema. *World Journal of Diabetes, 4*(6), 290–294. DOI: 10.4239/wjd.v4.i6.290.

[2] Gulshan, V., Peng, L., Coram, M., Stumpe, M. C., Wu, D., Narayanaswamy, A., Venugopalan, S., Widner, K., Madams, T., Cuadros, J., Kim, R., Raman, R., Nelson, P. C., Mega, J. L., & Webster, D. R. (2016). Development and validation of a deep learning algorithm for detection of diabetic retinopathy in retinal fundus photographs. *JAMA, 316*(22), 2402–2410. DOI: 10.1001/jama.2016.17216.

[3] Papadopoulos, A., Topouzis, F., & Delopoulos, A. (2021). An interpretable multiple-instance approach for the detection of referable diabetic retinopathy in fundus images. *Scientific Reports, 11*, 14326. DOI: 10.1038/s41598-021-93632-8.

[4] Yan, X., Lei, S., Hu, L., Qin, M., & Wu, N. (2026). Diagnostic accuracy and clinical performance of deep learning models for grading diabetic retinopathy: A systematic review and meta-analysis. *Frontiers in Endocrinology, 17*, 1853785. DOI: 10.3389/fendo.2026.1853785.

[5] Chilukoti, S. V., Shan, L., Tida, V. S., Maida, A. S., & Hei, X. (2024). A reliable diabetic retinopathy grading via transfer learning and ensemble learning with quadratic weighted kappa metric. *BMC Medical Informatics and Decision Making, 24*, 37. DOI: 10.1186/s12911-024-02446-x.

[6] Liu, R., Wang, X., Wu, Q., Dai, L., Fang, X., Yan, T., et al. (2022). DeepDRiD: Diabetic retinopathy—Grading and image quality estimation challenge. *Patterns, 3*(6), 100512. DOI: 10.1016/j.patter.2022.100512.

[7] Asia Pacific Tele-Ophthalmology Society. (2019). *APTOS 2019 Blindness Detection: Competition data description*. Kaggle yarışma sayfası.

[8] Porwal, P., Pachade, S., Kamble, R., Kokare, M., Deshmukh, G., Sahasrabuddhe, V., & Meriaudeau, F. (2018). Indian diabetic retinopathy image dataset (IDRiD): A database for diabetic retinopathy screening research. *Data, 3*(3), 25. DOI: 10.3390/data3030025.

[9] Tejani, A. S., et al. (2024). Checklist for Artificial Intelligence in Medical Imaging (CLAIM): 2024 update. *Radiology: Artificial Intelligence*. DOI: 10.1148/ryai.240300.

[10] Rasta, S. H., Partovi, M. E., Seyedarabi, H., & Javadzadeh, A. (2015). A comparative study on preprocessing techniques in diabetic retinopathy retinal images: Illumination correction and contrast enhancement. *Journal of Medical Signals and Sensors, 5*(1), 40–48.

[11] U.S. Food and Drug Administration. (2018). *De Novo classification request for IDx-DR: DEN180001*. FDA.

[12] European Commission. (n.d.). *Artificial intelligence in healthcare*. Directorate-General for Health and Food Safety.

[13] Liu, X., Cruz Rivera, S., Moher, D., Calvert, M. J., & Denniston, A. K. (2020). Reporting guidelines for clinical trial reports for interventions involving artificial intelligence: The CONSORT-AI Extension. *BMJ, 370*, m3164. DOI: 10.1136/bmj.m3164.

---

**Raporlama notu:** Dataset erişim bağlantıları veri kümesi tablosunda doğrudan verilmiştir. Proje deney sonuçları gelmeden 4. bölümdeki tireli hücreler doldurulmamalıdır.
