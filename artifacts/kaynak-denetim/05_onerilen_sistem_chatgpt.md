SORUNLAR:

#

	

Cümle (ilk 12 kelime)

	

Durum

	

Kanıt (kaynaktan ≤20 kelime veya ölçüm anahtarı)

	

Önerilen düzeltme




1

	

OrderedImageFolder, klasör adlarını bu listeyle karşılaştırır; eksik veya beklenmeyen klasör olduğunda

	

DOĞRULANAMAZ (kod)

	

Sınıf yükleyicisinin kaynak kodu sunulmamış.

	

OrderedImageFolder uygulamasını ve hata koşullarını doğrulayın.




2

	

Bu sıra hem çapraz entropi hedefini hem QWK uzaklığını hem de

	

DOĞRULANAMAZ (kod)

	

per_class.csv sınıf sırasını destekliyor; bütün bileşenlerin aynı eşlemeyi kullandığı doğrulanamıyor.

	

Eğitim ve değerlendirme kodlarındaki sınıf eşlemelerini karşılaştırın.




3

	

Hasta kimliği, dosya gövdesinin başında bir kimlik, ardından _left, -left, _right

	

DOĞRULANAMAZ (kod)

	

sizinti_analizi.hasta_kimligi_kurali düzenli ifadeyi doğruluyor; CSV alanları doğrulanamıyor.

	

CSV eşleme kodunu kontrol edin.




4

	

Kayıtlar sınıf dizinleri ve dosya adları alfabetik sıralanarak toplanır; grup bölücünün

	

DOĞRULANAMAZ (kod)

	

Kayıt toplama ve sıralama kodu sunulmamış.

	

Dosya sıralamasını ve rastgelelik yönetimini doğrulayın.




5

	

İlk aşamada test hedef oranı h=0,15 için n_splits=max(2, round(1/h))=7 olan, shuffle=True

	

DOĞRULANAMAZ (kod)

	

sizinti_analizi.yeni_bolme yalnızca gerçekleşen bölme sayılarını içeriyor.

	

Bölücü türünü, parametrelerini ve ilk bölümün seçildiğini koddan doğrulayın. Matematiksel hesap doğrudur.




6

	

İkinci aşamada ilk bölmeden kalan kayıtlar için doğrulama hedef oranı 0,15/(1−0,15)=0,17647

	

DOĞRULANAMAZ (kod)

	

sizinti_analizi.yeni_bolme

	

Oran hesabı doğrudur; n_splits=6 ve random_state=43 değerlerini koddan doğrulayın.




7

	

StratifiedGroupKFold ValueError üretirse aynı oran ve rastgelelik tohumu ile tek bölümlü

	

DOĞRULANAMAZ (kod)

	

İstisna yönetimi kodu sunulmamış.

	

GroupShuffleSplit geri dönüş mekanizmasını doğrulayın.




8

	

Herhangi bir kimlik çıkarılamazsa GPU yapılandırmasındaki on_missing_id: error işlemi durdurur; warn_fallback

	

DOĞRULANAMAZ (kod)

	

sizinti_analizi.train.kimliksiz, val.kimliksiz, test.kimliksiz

	

Yapılandırma seçeneklerini ve eksik kimlik durumundaki davranışı doğrulayın.




9

	

is_color, R–G ve G–B kanal çiftlerindeki ortalama mutlak farkların ortalamasını hesaplar

	

DOĞRULANAMAZ (kod)

	

Renk tespit fonksiyonu sunulmamış.

	

Kanal farkı hesabını ve 8,0 eşiğini doğrulayın.




10

	

Renkli görüntüde yeşil kanal seçilir; değeri 10'dan büyük piksellerin sınırlayıcı kutusu

	

DOĞRULANAMAZ (kod)

	

Ön işleme kodu sunulmamış.

	

Kanal seçimini, kırpma eşiğini, 512 × 512 boyutunu ve CLAHE parametrelerini doğrulayın.




11

	

Tek kanal üç kez yığılarak üç kanallı RGB biçimine getirilir.

	

DOĞRULANAMAZ (kod)

	

Kanal dönüştürme kodu sunulmamış.

	

Üç kanala çoğaltma işlemini doğrulayın.




12

	

Renk uyumundan sonra gri eşik 10 üstündeki en büyük dış konturun

	

DOĞRULANAMAZ (kod)

	

Kontur tabanlı kırpma kodu sunulmamış.

	

Eşik değerini ve kontur seçim yöntemini doğrulayın.




13

	

Ben Graham düzeltmesinde σx=σy=10,0 Gaussian bulanık görüntü oluşturulur ve çıktı 4,0×girdi

	

DOĞRULANAMAZ (kod)

	

Gaussian filtre ve ağırlıklı toplama kodu sunulmamış.

	

Sigma değerlerini ve formül katsayılarını koddan doğrulayın.




14

	

Doğrulama, test ve çıkarım görüntüsü 384 × 384'e boyutlandırılır; tensöre çevrilip

	

DOĞRULANAMAZ (kod)

	

Bölüm 4.5'te B3 giriş boyutu 448 olarak belirtiliyor.

	

384 × 384 boyutunun B0'a özgü olup olmadığını açıklayın; B3 dönüşümlerini ayrıca doğrulayın.




15

	

Eğitim dönüşümleri sırasıyla ön işleme, ölçek aralığı 0,85–1,00 olan RandomResizedCrop(384), RandomHorizontalFlip,

	

DOĞRULANAMAZ (kod)

	

Eğitim dönüşümleri sunulmamış; B3 için 448 giriş boyutu belirtilmiş.

	

Dönüşüm sırasını ve parametreleri doğrulayın; B0/B3 giriş boyutlarını ayırın.




16

	

Torchvision varsayılanları nedeniyle yatay çevirme olasılığı 0,5, RandomRotation uygulanma olasılığı 1,0

	

DOĞRULANAMAZ (kod)

	

Torchvision sürümü ve dönüşüm kodu sunulmamış.

	

Kullanılan sürümü, varsayılanları ve dönüşümlerin koşulsuz uygulanıp uygulanmadığını doğrulayın.




17

	

Eğitim kodunda dikey çevirme, Mixup veya CutMix yoktur.

	

DOĞRULANAMAZ (kod)

	

Eğitim kodu sunulmamış.

	

Veri artırma ve eğitim döngüsünü inceleyin.




18

	

Model torchvision ImageNet ağırlıklarıyla başlatılan EfficientNet-B0 veya EfficientNet-B3'tür; özgün sınıflandırıcı, dropout

	

DOĞRULANAMAZ (kod)

	

ic_test_B0-T42, ic_test_B3-T42

	

Model adları destekleniyor; ön eğitim ağırlıkları ve sınıflandırıcı yapısı koddan doğrulanmalıdır.




19

	

B0 yapılandırmasında dropout 0,3, başlangıç öğrenme oranı 0,0003, ağırlık azalması 0,00001,

	

DOĞRULANAMAZ (kod)

	

B0 eğitim yapılandırması sunulmamış.

	

Bütün hiperparametreleri yapılandırma dosyasından doğrulayın.




20

	

B3 yapılandırmasında giriş boyutu 448, dropout 0,4, başlangıç öğrenme oranı 0,0002,

	

DOĞRULANAMAZ (kod)

	

B3 eğitim yapılandırması sunulmamış.

	

Bütün hiperparametreleri ve etkin seçenekleri doğrulayın.




21

	

B0 yapılandırmasında ilk iki eğitim dönemi'ta sınıflandırıcı dışındaki parametrelerin requires_grad değeri

	

DOĞRULANAMAZ (kod)

	

Omurga dondurma kodu sunulmamış.

	

Dondurma ve çözme dönemlerini doğrulayın.




22

	

İlk iki eğitim dönemi doğrusal ısınmada öğrenme oranı sırasıyla 0,5 ve

	

DOĞRULANAMAZ (kod)

	

Öğrenme oranı zamanlayıcısı sunulmamış.

	

Isınma çarpanlarını ve kosinüs zamanlayıcısına geçişi doğrulayın.




23

	

CUDA aygıtında torch.autocast ve GradScaler ile otomatik karma hassasiyet etkindir.

	

DOĞRULANAMAZ (kod)

	

AMP uygulama kodu sunulmamış.

	

CUDA koşulunu ve AMP kullanımını doğrulayın.




24

	

B0 yapılandırmasında en iyi model kontrol noktası doğrulama QWK'si arttığında yazılır

	

DOĞRULANAMAZ (kod)

	

Model kaydetme ve erken durdurma kodu sunulmamış.

	

QWK karşılaştırmasını ve beş dönemlik sabrı doğrulayın.




25

	

Eğitim bölümünde sınıf c için örnek sayısı n_c, toplam örnek sayısı

	

DOĞRULANAMAZ (kod)

	

Eğitim sınıf ağırlıkları ölçümlerde bulunmuyor.

	

Formül matematiksel olarak tutarlıdır; uygulamada bu formülün kullanıldığını doğrulayın.




26

	

Doğru sınıfı y_i olan örnekler için sınıf-ağırlıklı çapraz entropi, Σ_i α_(y_i)·[−ln p(y_i\|x_i)]

	

DOĞRULANAMAZ (kod)

	

Kayıp fonksiyonu uygulaması sunulmamış.

	

Formül doğrudur; ağırlıklı ortalama indirgemesinin kullanıldığını doğrulayın.




27

	

GPU yapılandırmasında use_class_weights: true olduğundan bu ağırlıklar etkindir.

	

DOĞRULANAMAZ (kod)

	

GPU yapılandırması sunulmamış.

	

Parametre değerini ve eğitim koduna aktarılmasını doğrulayın.




28

	

B3 deneyinde kayıp, sınıf-ağırlıklı çapraz entropi ile SmoothL1 teriminin toplamıdır.

	

DOĞRULANAMAZ (kod)

	

B3 kayıp fonksiyonu kodu sunulmamış.

	

Birleşik kayıp fonksiyonunu doğrulayın.




29

	

Beklenen derece, her sınıf olasılığının sınıf derecesiyle çarpımlarının toplamı, yani p0·0

	

DOĞRULANAMAZ (kod)

	

SmoothL1 uygulaması sunulmamış.

	

Beklenen derece formülü doğrudur; SmoothL1 uygulamasını doğrulayın.




30

	

Ordinal terimin ağırlığı 1,0'dır.

	

DOĞRULANAMAZ (kod)

	

Ordinal kayıp katsayısı ölçümlerde bulunmuyor.

	

λ=1,0 değerini yapılandırmadan doğrulayın.




31

	

burada ŷ_n beklenen sıralı dereceyi, n mini yığın içindeki örnek indisini

	

YANLIŞ

	

Toplam kayıp formülünde mini yığın ortalaması ile tek örneğe ait SmoothL1 terimi birleştirilmiş.

	

SmoothL1 teriminin mini yığın üzerindeki indirgemesini açıkça formüle ekleyin; kullanılan indirgemeyi koddan doğrulayın.




32

	

Her eğitim döneminde eğitim ve doğrulama ölçütleri ayrı hesaplanır.

	

DOĞRULANAMAZ (kod)

	

Dönem bazlı eğitim günlükleri sunulmamış.

	

Eğitim ve doğrulama döngülerini doğrulayın.




33

	

AdamW iyileştiricisi bütün model parametreleriyle başlatılır; omurganın dondurulması parametrelerin gradyan izni

	

DOĞRULANAMAZ (kod)

	

İyileştirici başlatma kodu sunulmamış.

	

AdamW parametre gruplarını ve dondurma mekanizmasını doğrulayın.




34

	

Isınma sonrasında kosinüs çarpanı, geçen eğitim dönemi ile toplam dönem sınırına

	

DOĞRULANAMAZ (kod)

	

Zamanlayıcı uygulaması sunulmamış.

	

Kosinüs çarpanının hesaplanmasını doğrulayın.




35

	

Doğrulama QWK değeri önceki en iyi değerden kesin olarak büyük olduğunda

	

DOĞRULANAMAZ (kod)

	

Kontrol noktası seçim kodu sunulmamış.

	

Kesin büyüklük karşılaştırmasını doğrulayın.




36

	

Eşit değerde kontrol noktası yenilenmez ve iyileşmesiz dönem sayacı artar.

	

DOĞRULANAMAZ (kod)

	

Eşitlik durumunu yöneten kod sunulmamış.

	

Eşit QWK durumundaki davranışı doğrulayın.




37

	

B0 için beş, B3 için dört ardışık iyileşmesiz dönem erken durdurmayı

	

DOĞRULANAMAZ (kod)

	

Erken durdurma parametreleri sunulmamış.

	

B0 ve B3 sabır değerlerini doğrulayın.




38

	

Bu seçim süreci test verisinden geri bildirim almaz.

	

DOĞRULANAMAZ (kod)

	

sizinti_analizi.yeni_bolme hasta örtüşmesinin olmadığını gösteriyor; model seçim sürecini göstermiyor.

	

Test verisinin model seçimine katılmadığını eğitim akışından doğrulayın.




39

	

Eğitim kaybındaki azalma tek başına model seçme koşulu değildir; saklanan ağ,

	

DOĞRULANAMAZ (kod)

	

Model seçim kodu sunulmamış.

	

Kontrol noktası seçim ölçütünü doğrulayın.




40

	

B0'da 25 ve B3'te 20 eğitim dönemi bir üst sınırdır, bütün

	

DOĞRULANAMAZ (kod)

	

Eğitim yapılandırmaları ve gerçekleşen dönem sayıları sunulmamış.

	

Üst sınırları ve erken durdurma uygulamasını doğrulayın.




41

	

CUDA üzerinde etkinleştirilen otomatik karma hassasiyet (automatic mixed precision, AMP), gradyan

	

DOĞRULANAMAZ (kod)

	

AMP ve gradyan ölçekleme kodu sunulmamış.

	

Karma hassasiyet uygulamasını doğrulayın.




42

	

Rastgelelik tohumu Python, NumPy ve PyTorch rastgele sayı üreticilerine uygulanır; farklı

	

DOĞRULANAMAZ (kod)

	

ic_test_B0-T42, ic_test_B0-T123, ic_test_B0-T456

	

Farklı tohumlu deneyler destekleniyor; üç rastgele sayı üreticisinin ayarlanmasını doğrulayın.




43

	

Her model kontrol noktası (checkpoint) için özgün görüntünün ve yatay çevrilmiş

	

DOĞRULANAMAZ (kod)

	

topluluk_APTOS_dosyasi: topluluk+TTA

	

TTA sonuçları mevcut; yatay çevirme, ayrı kaydetme ve ortalama işlemleri doğrulanamıyor.




44

	

Topluluk varyantları üç B0, iki B3 veya beş modelin seçilen özgün/TTA

	

DOĞRULANAMAZ (kod)

	

topluluk_APTOS_dosyasi: B0x3, B3x2, tumu5

	

Model sayıları doğrulanıyor; aritmetik ortalama işlemini koddan doğrulayın.




45

	

Eşiksiz tahmin argmax ile yapılır.

	

DOĞRULANAMAZ (kod)

	

Eşiksiz varyantların esikler değeri null; karar kodu sunulmamış.

	

Argmax kullanımını doğrulayın.




46

	

Eşikli tahminde önce beklenen derece s=p·[0,1,2,3,4] hesaplanır; başlangıç eşikleri (0,5; 1,5;

	

DOĞRULANAMAZ (kod)

	

topluluk_APTOS_dosyasi.esikler yalnızca nihai eşikleri içeriyor.

	

Başlangıç eşiklerini, koordinat inişi yöntemini ve üç turu doğrulayın.




47

	

Her eşik için mevcut değerin ±0,5 çevresindeki 41 eşit aday doğrulama

	

DOĞRULANAMAZ (kod)

	

topluluk_APTOS_dosyasi.esikler, topluluk_Messidor_dosyasi.esikler

	

Nihai eşiklerin dosyalar arasında aynı olduğu doğrulanıyor; arama yöntemi ve veri kümelerine uygulanması koddan doğrulanmalıdır.




48

	

Paydanın sıfır olduğu sınıf için F1 sıfır kabul edilir; bu kural

	

DOĞRULANAMAZ (kod)

	

APTOS_uyumlu_B0-T42_karisiklik

	

Sıfır payda yönetimini doğrulayın. Hafif sınıfına ilişkin ifadeyi ilgili deneyle sınırlandırın; matriste bu sınıfa ait bir yanlış pozitif tahmin vardır.




49

	

ECE hesabında güven, en yüksek sınıf olasılığı; doğruluk, en yüksek olasılıklı

	

DOĞRULANAMAZ (kod)

	

ic_test_B0-T42.ece

	

Tanım standart üst sınıf ECE ile tutarlıdır; uygulamayı doğrulayın.




50

	

Güven aralığı 15 eşit kutuya ayrılır.

	

DOĞRULANAMAZ (kod)

	

ECE kutu sayısı ölçümlerde bulunmuyor.

	

15 kutu parametresini doğrulayın; güven aralığı yerine tahmin güveni aralığı ifadesini kullanın.




51

	

Son kutu üst sınırını içerirken diğer kutular üst sınırını içermez.

	

DOĞRULANAMAZ (kod)

	

ECE kutulama kodu sunulmamış.

	

Kutu sınırlarının dahil edilme koşullarını doğrulayın.




52

	

Boş kutular katkı üretmez.

	

DOĞRULANAMAZ (kod)

	

ECE hesaplama kodu sunulmamış.

	

Boş kutuların atlandığını doğrulayın.




53

	

Eşikli derece tahmini sonradan değişse bile uygulamadaki ECE aynı olasılıkların argmax

	

DOĞRULANAMAZ (kod)

	

topluluk_APTOS_dosyasi: tumu5.ece = tumu5+esik.ece

	

ECE'nin değişmediği doğrulanıyor; argmax tabanlı hesaplama ve ayrı kalibrasyon yapılmadığı koddan doğrulanmalıdır.




54

	

Brier bütün sınıf olasılıklarını kullanır ve sınıf sayısına tekrar bölünmez.

	

DOĞRULANAMAZ (kod)

	

ic_test_B0-T42.brier

	

Formül tutarlıdır; uygulamadaki normalizasyonu doğrulayın.




55

	

Sevk AUC için pozitif gerçek etiket iki veya üzeridir; olasılık ikinci,

	

DOĞRULANAMAZ (kod)

	

ic_test_B0-T42.referable_roc_auc

	

Pozitif sınıf tanımını ve p₂+p₃+p₄ hesabını doğrulayın. Bunun yalnızca DR derecesine dayalı sevk tanımı olduğunu belirtin.




56

	

Böylece tek bir ölçütün örtük tercihleri yerine farklı hata görünümleri birlikte

	

YORUM

	

ic_test_B0-T42 birden fazla ölçüt içeriyor.

	

“Değerlendirmede farklı hata türlerini ölçen birden fazla ölçüt raporlanmıştır.”




57

	

Hasta düzeyinde bootstrap yeniden örneklemede benzersiz hasta kimlikleri yerine koymalı seçilir

	

DOĞRULANAMAZ (kod)

	

ic_test_B0-T42_bootstrapGA

	

Hasta bazlı örnekleme birimini ve yerine koymalı seçimi doğrulayın.




58

	

İşlem 1.000 kez tekrarlanır; QWK, makro-F1 ve sevk AUC için yüzde

	

DOĞRULANAMAZ (kod)

	

ic_test_B0-T42_bootstrapGA

	

Üç ölçütün güven aralıkları mevcut; 1.000 tekrar ve yüzdelik yöntemi doğrulanamıyor.




59

	

Yeniden örnekleme birimi görüntü değildir.

	

DOĞRULANAMAZ (kod)

	

ic_test_B0-T42_bootstrapGA örnekleme birimini belirtmiyor.

	

Bootstrap kodunda hasta kimliğinin örnekleme birimi olduğunu doğrulayın.




60

	

Kimlik eşlemesindeki bir hata bu güven aralığının anlamını da değiştirir; hasta

	

YORUM

	

sizinti_analizi.hasta_kimligi_kurali

	

“Hasta düzeyinde bölme ve bootstrap işlemleri aynı hasta kimliği tanımına dayanmaktadır.” ifadesini kodla doğruladıktan sonra kullanın.




61

	

Grad-CAM uygulaması son evrişim katmanının ileri aktivasyonlarını ve hedef sınıf gradyanlarını

	

DOĞRULANAMAZ (kod)

	

[15]: “flowing into the final convolutional layer to produce a coarse localization map”

	

Genel yöntem destekleniyor; uzamsal ortalama, ReLU ve yeniden boyutlandırma işlemlerini uygulama kodundan doğrulayın.




62

	

ONNX dışa aktarma, eğitilmiş PyTorch modelini softmax katmanıyla sarar, sabit 1×3×384×384

	

DOĞRULANAMAZ (kod)

	

ONNX modeli ve dışa aktarma kodu sunulmamış.

	

Girdi boyutunu, opset 17 değerini, giriş/çıkış adlarını ve dışa aktarılan model türünü doğrulayın.




63

	

Dışa aktarılan model CPUExecutionProvider ile ONNX Runtime'da çalıştırılır ve PyTorch olasılıklarına

	

DOĞRULANAMAZ (kod)

	

ONNX eşdeğerlik testi sonuçları ölçümlerde bulunmuyor.

	

Test çıktısını ve rtol=10⁻³, atol=10⁻⁴ toleranslarını sunun.




64

	

Masaüstü çıkarım sözleşmesi, görüntünün preprocess.json içindeki kırpma, renk uyumu, boyutlandırma ve

	

DOĞRULANAMAZ (kod)

	

preprocess.json ve masaüstü uygulama kodu sunulmamış.

	

Ön işleme sözleşmesini ve ONNX çıktı okuma işlemini doğrulayın.




65

	

Bu deneyde harita üretmekle nicel lezyon yerelleştirmesi doğrulamak birbirinden ayrılmıştır.

	

DOĞRULANAMAZ (kod)

	

Nicel yerelleştirme değerlendirmesine ilişkin deney kaydı sunulmamış.

	

Deney kapsamını doğrulayın ve nicel yerelleştirme değerlendirmesi yapılmadıysa açıkça belirtin.




66

	

Görüntü kalitesini bağımsız olarak kabul veya reddeden bir model bulunmadığından, açıklama

	

DOĞRULANAMAZ (kod)

	

Kalite kontrolü bileşenleri ve sistem kodu sunulmamış.

	

Bağımsız kalite kontrol modelinin bulunmadığını ve Grad-CAM'in kullanım amacını doğrulayın.




67

	

Dağıtım çıktısı tek bir beş sınıflı ağın olasılık sözleşmesini korur.

	

DOĞRULANAMAZ (kod)

	

ONNX model yapısı ve eşdeğerlik sonuçları sunulmamış.

	

Dışa aktarılan ağ sayısını ve beş sınıflı olasılık çıktısını doğrulayın.




68

	

ONNX eşdeğerliği tek rastgele tensörle sınandığından bu sınama bütün görüntü ön

	

DOĞRULANAMAZ (kod)

	

ONNX eşdeğerlik testi ölçümlerde bulunmuyor.

	

Tek rastgele tensör kullanıldığını doğrulayın. Belirtilen sınama kısıtlılığı mantıksal olarak doğrudur.

ÖZET: Denetlenen cümle sayısı: 84 (bağımsız formül açıklamaları dahil, başlıklar hariç). Sorunlu cümle sayısı: 68. Bunların 64'ü DOĞRULANAMAZ (kod), 3'ü YORUM, 1'i YANLIŞ kategorisindedir. ALINTIDA YOK: 0. BAŞLIK UYUMSUZ: 0. Kod ve yapılandırma dosyaları sunulmadığından yöntem iddialarının büyük bölümü doğrulanamamıştır; bu durum söz konusu iddiaların yanlış olduğunu göstermez.
