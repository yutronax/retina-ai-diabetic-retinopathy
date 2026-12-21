## 4. Önerilen Sistem

### 4.1 Veri kümesi ve sınıflar

Sabit sınıf sırası 0 – DR yok, 1 – Hafif NPDR, 2 – Orta NPDR, 3 – Şiddetli NPDR, 4 – Proliferatif DR'dir. `OrderedImageFolder`, klasör adlarını bu listeyle karşılaştırır; eksik veya beklenmeyen klasör olduğunda yüklemeyi hata ile durdurur. Bu sıra hem çapraz entropi hedefini hem QWK uzaklığını hem de beklenen derece hesabındaki 0–4 değerlerini belirler.

### 4.2 Hasta düzeyinde veri bölme

Hasta kimliği, dosya gövdesinin başında bir kimlik, ardından `_left`, `-left`, `_right` veya `-right` ve isteğe bağlı bir son ek arayan düzenli ifadeyle çıkarılır; isteğe bağlı CSV eşlemesi sağlanırsa `image/image_id/filename/id_code` ve `patient_id/patient/subject_id` alanları kullanılabilir. Kayıtlar sınıf dizinleri ve dosya adları alfabetik sıralanarak toplanır; grup bölücünün kendi karıştırması rastgelelik tohumu ile belirlenir.

İlk aşamada test hedef oranı h=0,15 için n_splits=max(2, round(1/h))=7 olan, `shuffle=True` ve `random_state=42` ayarlı StratifiedGroupKFold'un ilk bölümü alınır. İkinci aşamada ilk bölmeden kalan kayıtlar için doğrulama hedef oranı 0,15/(1−0,15)=0,17647 olarak hesaplanır; n_splits=6 ve `random_state=43` ile aynı yöntem uygulanır. StratifiedGroupKFold `ValueError` üretirse aynı oran ve rastgelelik tohumu ile tek bölümlü GroupShuffleSplit'e geçilir. Herhangi bir kimlik çıkarılamazsa GPU yapılandırmasındaki `on_missing_id: error` işlemi durdurur; `warn_fallback` seçeneği kullanılırsa her sınıf içinde rastgelelik tohumu'li görüntü düzeyi karıştırmaya dönülür.

### 4.3 Ön işleme ve renk uyumu

`is_color`, R–G ve G–B kanal çiftlerindeki ortalama mutlak farkların ortalamasını hesaplar ve değer 8,0'dan büyükse görüntüyü renkli kabul eder. Renkli görüntüde yeşil kanal seçilir; değeri 10'dan büyük piksellerin sınırlayıcı kutusu kırpılır, görüntü INTER_AREA ile 512 × 512'e ölçeklenir ve clipLimit=2,0, tileGridSize=8×8 CLAHE uygulanır. Tek kanal üç kez yığılarak üç kanallı RGB biçimine getirilir.

Renk uyumundan sonra gri eşik 10 üstündeki en büyük dış konturun sınırlayıcı kutusu alınarak siyah kenar kırpılır. Ben Graham düzeltmesinde σx=σy=10,0 Gaussian bulanık görüntü oluşturulur ve çıktı `4,0×girdi − 4,0×bulanık + 128,0` ile hesaplanır. Doğrulama, test ve çıkarım görüntüsü 384 × 384'e boyutlandırılır; tensöre çevrilip ImageNet ortalaması (0,485; 0,456; 0,406) ve standart sapması (0,229; 0,224; 0,225) ile normalize edilir.

### 4.4 Veri artırma

Eğitim dönüşümleri sırasıyla ön işleme, ölçek aralığı 0,85–1,00 olan RandomResizedCrop(384), RandomHorizontalFlip, ±15° RandomRotation, parlaklık 0,2/kontrast 0,2/doygunluk 0,1 ColorJitter, tensöre dönüşüm ve ImageNet normalizasyonudur. Torchvision varsayılanları nedeniyle yatay çevirme olasılığı 0,5, RandomRotation uygulanma olasılığı 1,0 ve ColorJitter uygulanma olasılığı 1,0'dır; RandomResizedCrop en-boy oranı kodda değiştirilmediği için kitaplık varsayılanını kullanır. Eğitim kodunda dikey çevirme, Mixup veya CutMix yoktur.

### 4.5 Model mimarisi

Model torchvision ImageNet ağırlıklarıyla başlatılan EfficientNet-B0 veya EfficientNet-B3'tür; özgün sınıflandırıcı, dropout ve omurganın son özellik sayısından beş logite giden doğrusal katmanla değiştirilir. B0 yapılandırmasında dropout 0,3, başlangıç öğrenme oranı 0,0003, ağırlık azalması 0,00001, mini yığın büyüklüğü 24, üst sınır 25 eğitim dönemi ve erken durdurma sabrı beş eğitim dönemi'tur. B3 yapılandırmasında giriş boyutu 448, dropout 0,4, başlangıç öğrenme oranı 0,0002, ağırlık azalması 0,0001, mini yığın büyüklüğü 16, üst sınır 20 eğitim dönemi, erken durdurma sabrı dört eğitim dönemi, ısınma ve omurga dondurma süresi birer eğitim dönemi'tur; sınıf ağırlıkları, zamanlayıcı ve karma hassasiyet etkindir.

B0 yapılandırmasında ilk iki eğitim dönemi'ta sınıflandırıcı dışındaki parametrelerin `requires_grad` değeri kapatılır; üçüncü eğitim dönemi başında omurga açılır. İlk iki eğitim dönemi doğrusal ısınmada öğrenme oranı sırasıyla 0,5 ve 1,0 çarpanına getirilir; sonraki eğitim dönemi'larda kosinüs zamanlayıcı kullanılır. CUDA aygıtında `torch.autocast` ve GradScaler ile otomatik karma hassasiyet etkindir. B0 yapılandırmasında en iyi model kontrol noktası doğrulama QWK'si arttığında yazılır ve beş ardışık iyileşmesiz eğitim dönemi sonunda eğitim durur.

### 4.6 Kayıp fonksiyonları

Eğitim bölümünde sınıf c için örnek sayısı n_c, toplam örnek sayısı N ve sınıf sayısı C=5 olmak üzere ağırlık α_c=N/(C·n_c) biçiminde hesaplanır. Doğru sınıfı y_i olan örnekler için sınıf-ağırlıklı çapraz entropi, `Σ_i α_(y_i)·[−ln p(y_i|x_i)] / Σ_i α_(y_i)` biçiminde hesaplanır. GPU yapılandırmasında `use_class_weights: true` olduğundan bu ağırlıklar etkindir.

B3 deneyinde kayıp, sınıf-ağırlıklı çapraz entropi ile SmoothL1 teriminin toplamıdır. Beklenen derece, her sınıf olasılığının sınıf derecesiyle çarpımlarının toplamı, yani p0·0 + p1·1 + p2·2 + p3·3 + p4·4 olarak hesaplanır; SmoothL1 bu beklenen derece ile gerçek etiket arasında uygulanır. Ordinal terimin ağırlığı 1,0'dır.


$$
\alpha_c=\frac{N}{C n_c}
$$

burada $\alpha_c$ sınıf ağırlığını, $N$ eğitim örneği sayısını, $C$ sınıf sayısını ve $n_c$ sınıf $c$ içindeki örnek sayısını belirtir.

$$
L_{CE}=-\frac{\sum_{n=1}^{B}\alpha_{y_n}\log p_{n,y_n}}{\sum_{n=1}^{B}\alpha_{y_n}}
$$

burada $L_{CE}$ PyTorch ağırlıklı ortalama çapraz entropisini, $B$ mini yığın büyüklüğünü, $n$ örnek indisini, $y_n$ hedef sınıfı, $\alpha_{y_n}$ hedef ağırlığını ve $p_{n,y_n}$ hedef sınıfa verilen olasılığı belirtir.

$$
\hat y_n=\sum_{k=0}^{C-1}k p_{n,k},\qquad L=L_{CE}+\lambda\,\mathrm{SmoothL1}(\hat y_n,y_n)
$$

burada $\hat y_n$ beklenen sıralı dereceyi, $n$ mini yığın içindeki örnek indisini, $C$ sınıf sayısını, $k$ sınıf indisini, $p_{n,k}$ sınıf olasılığını, $L$ toplam kaybı, $L_{CE}$ çapraz entropiyi, $\lambda$ sıralı kayıp katsayısını ve $y_n$ hedef dereceyi belirtir.

### 4.7 Eğitim ve model seçimi

Her eğitim döneminde eğitim ve doğrulama ölçütleri ayrı hesaplanır. AdamW iyileştiricisi bütün model parametreleriyle başlatılır; omurganın dondurulması parametrelerin gradyan izni üzerinden yapılır. Isınma sonrasında kosinüs çarpanı, geçen eğitim dönemi ile toplam dönem sınırına bağlıdır. Doğrulama QWK değeri önceki en iyi değerden kesin olarak büyük olduğunda model kontrol noktası kaydedilir. Eşit değerde kontrol noktası yenilenmez ve iyileşmesiz dönem sayacı artar. B0 için beş, B3 için dört ardışık iyileşmesiz dönem erken durdurmayı tetikler.

Bu seçim süreci test verisinden geri bildirim almaz. Eğitim kaybındaki azalma tek başına model seçme koşulu değildir; saklanan ağ, doğrulama QWK'siyle seçilir. B0'da 25 ve B3'te 20 eğitim dönemi bir üst sınırdır, bütün deneylerin bu sınıra ulaştığı anlamına gelmez. CUDA üzerinde etkinleştirilen otomatik karma hassasiyet (automatic mixed precision, AMP), gradyan ölçekleme ile birlikte kullanılır. Rastgelelik tohumu Python, NumPy ve PyTorch rastgele sayı üreticilerine uygulanır; farklı tohumlar ayrı model üyeleri oluşturur.

### 4.8 Topluluk, TTA ve eşik ayarı

Her model kontrol noktası (checkpoint) için özgün görüntünün ve yatay çevrilmiş tensörün softmax olasılıkları ayrı kaydedilir; TTA olasılığı bu iki vektörün aritmetik ortalamasıdır. Topluluk varyantları üç B0, iki B3 veya beş modelin seçilen özgün/TTA olasılıklarını aritmetik olarak ortalar.

Eşiksiz tahmin argmax ile yapılır. Eşikli tahminde önce beklenen derece s=p·[0,1,2,3,4] hesaplanır; başlangıç eşikleri (0,5; 1,5; 2,5; 3,5) üç koordinat inişi turunda sırayla güncellenir. Her eşik için mevcut değerin ±0,5 çevresindeki 41 eşit aday doğrulama QWK'sine göre taranır; öğrenilen sıralı eşikler test, APTOS ve Messidor-2'ye değiştirilmeden uygulanır. B0×3 için eşikler (0,725; 1,575; 2,225; 3,175), B3×2 için (0,750; 1,425; 2,175; 2,975), beş modelli topluluk için (0,725; 1,500; 2,100; 3,000)'dır.


$$
\bar p_c=\frac{1}{MT}\sum_{m=1}^{M}\sum_{t=1}^{T}p_c^{(m,t)}
$$

burada $\bar p_c$ topluluk olasılığını, $c$ sınıf indisini, $m$ model ve $t$ görünüm indislerini, $M$ model sayısını, $T$ test zamanı veri artırma (TTA) görünümü sayısını ve $p_c^{(m,t)}$ model $m$ ile görünüm $t$ için sınıf $c$ olasılığını belirtir.

$$
\hat y=\sum_{r=1}^{C-1}\mathbb{1}\!\left[\sum_{k=0}^{C-1}k\bar p_k\geq\tau_r\right]
$$

burada $\hat y$ eşikli derece kararını, $C$ sınıf sayısını, $k$ sınıf indisini, $\bar p_k$ topluluk olasılığını, $\tau_r$ doğrulama kümesinde seçilen eşikleri ve $\mathbb{1}$ eşik indisi $r$ ile birlikte gösterge fonksiyonunu belirtir.

### 4.9 Değerlendirme ölçütleri

QWK, gözlenen karışıklık matrisini gerçek ve tahmin etiketlerinin marjinallerinden elde edilen beklenen matrisle karşılaştırır. Burada sınıf sayısı beştir ve karesel uzaklık, yakın derecelerle uzak derecelerin hatalarını farklı ağırlıklandırır. Makro-F1, her sınıfın kesinlik ve duyarlılığı üzerinden hesaplanan F1 değerlerine eşit ağırlık verir. Paydanın sıfır olduğu sınıf için F1 sıfır kabul edilir; bu kural özellikle hiç tahmin edilmeyen hafif sınıfının yorumunda kullanılır.

$$
w_{ij}=\frac{(i-j)^2}{(C-1)^2},\qquad \mathrm{QWK}=1-\frac{\sum_{i=0}^{C-1}\sum_{j=0}^{C-1}w_{ij}O_{ij}}{\sum_{i=0}^{C-1}\sum_{j=0}^{C-1}w_{ij}E_{ij}}
$$

burada $i$ ve $j$ gerçek ve kestirilen sınıf indislerini, $C$ sınıf sayısını, $w_{ij}$ karesel uzaklık ağırlığını, $O$ gözlenen ve $E$ beklenen matrisi belirtir.

$$
\mathrm{Makro\mbox{-}F1}=\frac{1}{C}\sum_{c=0}^{C-1}\frac{2P_cR_c}{P_c+R_c}
$$

burada $C$ sınıf sayısını, $c$ sınıf indisini, $P_c$ sınıf kesinliğini ve $R_c$ sınıf duyarlılığını belirtir.

$$
\mathrm{ECE}=\sum_{b=1}^{M}\frac{|B_b|}{N}\left|\mathrm{acc}(B_b)-\mathrm{conf}(B_b)\right|
$$

burada $M$ güven kutusu sayısını, $b$ kutu indisini, $B_b$ kutu $b$ içindeki örnekleri, $N$ örnek sayısını, $\mathrm{acc}$ kutu doğruluğunu ve $\mathrm{conf}$ kutu ortalama güvenini belirtir.

$$
\mathrm{Brier}=\frac{1}{N}\sum_{n=1}^{N}\sum_{c=0}^{C-1}(p_{n,c}-\mathbb{1}[y_n=c])^2
$$

burada $N$ örnek sayısını, $n$ örnek ve $c$ sınıf indislerini, $C$ sınıf sayısını, $p_{n,c}$ sınıf olasılığını, $y_n$ hedefi ve $\mathbb{1}$ gösterge fonksiyonunu belirtir.

$$
p_{\mathrm{sevk}}=p_2+p_3+p_4
$$

burada $p_{\mathrm{sevk}}$ sevk edilebilir DR olasılığını, $p_2$ Orta NPDR, $p_3$ Şiddetli NPDR ve $p_4$ Proliferatif DR olasılığını belirtir.

ECE hesabında güven, en yüksek sınıf olasılığı; doğruluk, en yüksek olasılıklı sınıfın gerçek sınıfa eşitliğidir. Güven aralığı 15 eşit kutuya ayrılır. Son kutu üst sınırını içerirken diğer kutular üst sınırını içermez. Boş kutular katkı üretmez. Eşikli derece tahmini sonradan değişse bile uygulamadaki ECE aynı olasılıkların argmax kararını kullanır; dolayısıyla eşikli kararın ayrı kalibrasyonu ölçülmüş değildir. Brier bütün sınıf olasılıklarını kullanır ve sınıf sayısına tekrar bölünmez.

Sevk AUC için pozitif gerçek etiket iki veya üzeridir; olasılık ikinci, üçüncü ve dördüncü sınıfların toplamıdır. Bu toplama işlemi derece kararından bağımsızdır. Doğruluk bütün görüntülerde doğru derece oranını, derece ortalama mutlak hatası (mean absolute error, MAE) gerçek ve kestirilen derece arasındaki mutlak farkın ortalamasını verir. Böylece tek bir ölçütün örtük tercihleri yerine farklı hata görünümleri birlikte raporlanır.

Hasta düzeyinde bootstrap yeniden örneklemede benzersiz hasta kimlikleri yerine koymalı seçilir ve seçilen hastanın bütün görüntüleri birlikte alınır. İşlem 1.000 kez tekrarlanır; QWK, makro-F1 ve sevk AUC için yüzde 2,5 ve 97,5 yüzdelikleri güven aralığı olarak kullanılır. Yeniden örnekleme birimi görüntü değildir. Kimlik eşlemesindeki bir hata bu güven aralığının anlamını da değiştirir; hasta ayrıklığı ile istatistiksel belirsizlik bu nedenle aynı kimlik sözleşmesine bağlıdır.

### 4.10 Açıklanabilirlik ve dağıtım

Grad-CAM uygulaması son evrişim katmanının ileri aktivasyonlarını ve hedef sınıf gradyanlarını yakalar; gradyanları uzamsal ortalayarak kanal ağırlıkları üretir, ağırlıklı aktivasyon toplamına ReLU uygulayıp haritayı giriş boyutuna getirir. Bu işlem Grad-CAM yönteminin hedef sınıf gradyanlarıyla kaba yerelleştirme tanımını uygular [15].

ONNX dışa aktarma, eğitilmiş PyTorch modelini softmax katmanıyla sarar, sabit 1×3×384×384 girdiyle opset 17 biçiminde `image` girişli ve `probabilities` çıkışlı model üretir. Dışa aktarılan model CPUExecutionProvider ile ONNX Runtime'da çalıştırılır ve PyTorch olasılıklarına rtol=10⁻³, atol=10⁻⁴ toleransıyla eşitliği doğrulanır. Masaüstü çıkarım sözleşmesi, görüntünün `preprocess.json` içindeki kırpma, renk uyumu, boyutlandırma ve normalizasyon parametreleriyle hazırlanıp ONNX Runtime'a verilmesi ve `probabilities` adlı beş sınıflı çıktının okunmasıdır.


Grad-CAM haritası sınıf skorunun hangi uzamsal etkinliklerle ilişkili olduğunu gösterir; patoloji uzmanı tarafından çizilmiş bir lezyon maskesi yerine geçmez. Bu deneyde harita üretmekle nicel lezyon yerelleştirmesi doğrulamak birbirinden ayrılmıştır. Görüntü kalitesini bağımsız olarak kabul veya reddeden bir model bulunmadığından, açıklama haritası kalite kontrolü olarak da kullanılmamıştır.

Dağıtım çıktısı tek bir beş sınıflı ağın olasılık sözleşmesini korur. ONNX eşdeğerliği tek rastgele tensörle sınandığından bu sınama bütün görüntü ön işleme zincirinin ya da beş model topluluğunun masaüstüne taşındığını göstermez. C# uygulamasındaki ön işlemenin eğitimdeki renk uyumu, kırpma ve normalizasyonla aynı olması ayrıca gerekir. Burada verilen tolerans sayısal çıktı yakınlığına aittir; klinik duyarlılık toleransı ya da cihazlar arasında performans garantisi değildir.
