SORUNLAR:

#

	

Cümle (ilk 12 kelime)

	

Durum

	

Kanıt (kaynaktan ≤20 kelime veya ölçüm anahtarı)

	

Önerilen düzeltme




1

	

Rasta ve arkadaşlarının verisi klinik retinal görüntüler ile DRIVE görüntülerinden oluşur.

	

ALINTIDA YOK

	

[3] “color retinal images”; DRIVE ve klinik veri ayrımı belirtilmemiş.

	

Veri kaynaklarını doğrulayan alıntıyı ekleyin veya DRIVE ayrıntısını kaldırın.




2

	

Karşılaştırma, retinal görüntünün aydınlatma ve kontrast özelliklerinin damarların ayrılmasına etkisini inceler;

	

ALINTIDA YOK

	

[3] Görüntü kalitesi ve damar bölütleme inceleniyor; beş dereceli sınıflandırma öncesi hazırlık hedefi belirtilmiyor.

	

Çalışmanın hedefini retinal görüntü kalitesinin iyileştirilmesiyle sınırlandırın.




3

	

Yeşil kanal üzerinde kontrast sınırlamalı uyarlamalı histogram eşitleme (contrast limited adaptive histogram

	

ALINTIDA YOK

	

[3] Yeşil bileşen belirtiliyor ancak CLAHE adı geçmiyor.

	

CLAHE kullanımını doğrulayan kaynak bölümünü ekleyin.




4

	

Dolayısıyla bildirilen sonuç, kullanılan ön işlemenin görev ve veriyle birlikte değerlendirilmesini

	

YORUM

	

[3] Böyle bir değerlendirme gerekliliği açıkça belirtilmemiş.

	

Yazar değerlendirmesi olarak ayırın.




5

	

Ölçütler damar bölütleme duyarlılığı ve doğruluğudur.

	

YANLIŞ

	

[3] “by calculating the sensitivity and specificity”

	

Doğruluk yerine özgüllük yazın; aydınlatma düzeltmesinde değişim katsayısının da kullanıldığını belirtin.




6

	

Sonuçta yeşil kanalda CLAHE kullanımının aynı doğruluk düzeyinde damar bölütleme duyarlılığını

	

ALINTIDA YOK

	

[3] %5 artış ve aynı doğruluk koşulu verilen alıntıda bulunmuyor.

	

İlgili sonuç alıntısını ekleyin veya sayısal iddiayı kaldırın.




7

	

Bu sonuç burada renk uyumunun gerekçesi olarak ele alınır; mevcut modellerin

	

YORUM

	

[3] Renk uyumuna ilişkin doğrudan gerekçe bulunmuyor.

	

Renk uyumu bağlantısını yazarların yöntemsel gerekçesi olarak açıkça belirtin.




8

	

Bu nedenle EyePACS adı hem klinik hizmetin hem sonraki araştırmalarda kullanılan

	

YORUM

	

[4] EyePACS klinik tarama sistemi olarak tanımlanıyor.

	

Sonraki araştırmalardaki veri kullanımı için [1] ve [9] kaynaklarını ayrıca gösterin.




9

	

Hizmet ölçeğiyle algoritmik ayrım gücünün birbirine karıştırılmaması, aynı veri kaynağından söz

	

YORUM

	

[4] Böyle bir karşılaştırma ilkesi belirtilmemiş.

	

Yazarların karşılaştırma sınırlılığı olarak ifade edin.




10

	

Bu oran bir sınıflandırma doğruluğu değildir ve mevcut deneylerin hasta başına

	

DOĞRULANAMAZ (kod)

	

Ölçümlerde hasta başına sevk oranı veya karşılaştırma kaydı yok.

	

Karşılaştırmanın yapılmadığına ilişkin deney kapsamını belgeleyin.




11

	

Retina verisinde beş dereceli bir etiketleme çalışması değildir; burada kullanılan omurgaların

	

DOĞRULANAMAZ (kod)

	

[5] ImageNet ve transfer öğrenme mevcut; kullanılan başlangıç ağırlıkları ölçümlerde belirtilmemiş.

	

Ön eğitim ağırlıklarını yöntem veya eğitim yapılandırmasıyla doğrulayın.




12

	

Burada B7 eğitilmediğinden bu değerler B0 veya B3 için deney sonucu

	

DOĞRULANAMAZ (kod)

	

ic_test_B0-*, ic_test_B3-*; B7 eğitim kaydı sunulmamış.

	

Eğitim kapsamını yapılandırma veya deney kayıtlarıyla doğrulayın.




13

	

Bu makalenin yalnız DR derecesi en az iki olan görüntüleri pozitif

	

DOĞRULANAMAZ (kod)

	

referable_roc_auc; pozitif sınıf oluşturma kuralı verilmemiş.

	

DR ≥ 2 koşulunu değerlendirme koduyla doğrulayın.




14

	

Böylece tek bir olasılık sıralamasından farklı sevk kararlarının üretilebildiği gösterilir; AUC

	

YORUM

	

[1] İki çalışma noktası bildirilmiş; olasılık sıralamasına ilişkin ifade doğrudan bulunmuyor.

	

İki farklı çalışma noktasının değerlendirildiğini belirtmekle yetinin.




15

	

Yöntem dikdörtgen yamalardan yerel bilgi çıkaran çoklu örnek öğrenmesidir.

	

ALINTIDA YOK

	

[7] “multiple-instanc”; yama bilgisi mevcut ancak dikdörtgen biçimi belirtilmemiş.

	

Dikdörtgen nitelemesini kaldırın veya yöntem alıntısını genişletin.




16

	

Dikkat mekanizması yerel bilgileri görüntü düzeyinde birleştirir ve dikkat ağırlıklarından lezyon

	

ALINTIDA YOK

	

[7] “leveraging the attention mechanism”; ısı haritaları destekleniyor, birleştirme işleminin ayrıntısı yok.

	

Yerel bilgilerin birleştirilmesine ilişkin yöntem alıntısını ekleyin.




17

	

Buradaki Grad-CAM uygulamasıysa son evrişim katmanındaki hedef sınıf gradyanlarını kullanır.

	

DOĞRULANAMAZ (kod)

	

Ölçümlerde Grad-CAM katmanı veya gradyan hesaplama bilgisi yok.

	

Grad-CAM uygulamasındaki hedef katmanı ve gradyan hesabını kodla doğrulayın.




18

	

Bu ayrım, sınıflandırma ölçütünün açıklama haritasının doğruluğunu tek başına göstermediğini belirtir.

	

YORUM

	

[7] Sınıflandırma AUC ve yerelleştirme AUPRC değerleri ayrı raporlanıyor.

	

Yazarların yöntemsel değerlendirmesi olarak sunun.




19

	

Mevcut sistemde harita üretimi bulunması aynı yerelleştirme sınamasının yapıldığı anlamına gelmez

	

DOĞRULANAMAZ (kod)

	

Ölçümlerde açıklama haritası üretimine ilişkin kayıt yok.

	

Harita üretimini kod veya deney çıktısıyla belgeleyin.




20

	

Mevcut araştırmada IDRiD lezyon karşılaştırması yapılmadığından doğrudan yerelleştirme farkı hesaplanmamıştır.

	

DOĞRULANAMAZ (kod)

	

Ölçümlerde IDRiD veya yerelleştirme AUPRC kaydı yok.

	

Deney kapsamıyla doğrulayın.




21

	

Ting ve arkadaşlarının değerlendirmesi toplam 494.661 retinal görüntüyü kapsar; DR eğitimi

	

ALINTIDA YOK

	

[8] 494.661, 76.370 ve 112.648 sayıları verilen alıntıda bulunmuyor.

	

Üç sayıyı içeren kaynak bölümünü ekleyin veya cümleyi kaldırın.




22

	

Burada topluluklar B0 ve B3 üyelerinin eşit ağırlıklı olasılık ortalamasıyla sınırlandırılmıştır

	

DOĞRULANAMAZ (kod)

	

topluluk_APTOS_dosyasi, topluluk_Messidor_dosyasi; birleştirme ağırlıkları belirtilmemiş.

	

Eşit ağırlıklı ortalama işlemini topluluk koduyla doğrulayın.




23

	

Birincil doğrulama değeri ile dış veri aralığının birlikte okunması, sonucun hangi

	

YORUM

	

[8] Birincil ve ek veri kümelerinin sonuçları ayrı verilmiş.

	

Yazarların karşılaştırma yaklaşımı olarak belirtin.




24

	

Özgün araştırmadaki halka açık olmayan eğitim görüntülerinin ve yeniden derecelendirilmiş çoklu

	

ALINTIDA YOK

	

[9] “one diabetic retinopathy grade per image”; özgün eğitim verisinin erişim durumu ve yeniden derecelendirme ayrıntısı açık değil.

	

Desteklenmeyen ayrıntıları kaldırın veya ilgili alıntıyı ekleyin.




25

	

Mevcut araştırmanın dış doğrulamasında da veri sayısı, hedef tanımı ve ön

	

DOĞRULANAMAZ (kod)

	

messidor_dagilim, APTOS_ham_B0-T42, APTOS_uyumlu_B0-T42; hedef ve ön işleme ayrıntıları yok.

	

İlgili yöntem bölümünü ve uygulama kayıtlarını gösterin.




26

	

Sonuç burada yalnız mimari seçimine bağlanmaz; veri ve etiket farkları kaynakta

	

YORUM

	

[9] “This may be caused by the use of a single grade per image, or different data.”

	

Olası nedenleri doğrudan Voets ve arkadaşlarına atfedin.




27

	

Yöntem transfer öğrenme, CLAHE, Gaussian bulanıklaştırma ve topluluğu birleştirir.

	

ALINTIDA YOK

	

[6] Transfer ve topluluk destekleniyor; CLAHE ve Gaussian bulanıklaştırma belirtilmemiş.

	

Ön işleme yöntemlerini doğrulayan kaynak alıntısını ekleyin.




28

	

Bu bileşenlerin birlikte kullanılması, tek bir omurga değişiminin etkisiyle bütün işlem

	

YORUM

	

[6] Böyle bir yöntemsel gereklilik açıkça belirtilmemiş.

	

Yazarların karşılaştırma sınırlılığı olarak ifade edin.




29

	

Mevcut çalışmada da renk uyumu, mimari, rastgelelik tohumu ve karar eşikleri

	

ALINTIDA YOK

	

APTOS_ham_B0-T42, ic_test_B3-T123, topluluk_APTOS_dosyasi; ölçümler mevcut, makaledeki ayrı tablolar sunulmamış.

	

İlgili tablo numaralarını gösterin.




30

	

QWK sınıf etiketlerinin sırasını kullanır; bu nedenle sevk edilebilir DR AUC'siyle

	

ALINTIDA YOK / YORUM

	

[6] “sensitivity to label discrepancies”; sıralı ağırlıklandırmanın tanımı verilmemiş.

	

QWK tanımını destekleyen alıntı ekleyin; karşılaştırma sınırlılığını yazar yorumu olarak ayırın.




31

	

Aynı adı taşıyan veri kümelerinde QWK karşılaştırılırken kullanılan sürüm ve bölmenin

	

YORUM

	

[6] Bu karşılaştırma ilkesi açıkça belirtilmemiş.

	

Yazarların karşılaştırma sınırlılığı olarak belirtin.




32

	

Veri ölçeği, burada kullanılan ImageNet başlangıç ağırlıkları ve denetimli DR eğitiminden

	

DOĞRULANAMAZ (kod)

	

ic_test_B0-T42, ic_test_B3-T42; başlangıç ağırlıkları belirtilmemiş.

	

ImageNet başlangıç ağırlıklarını eğitim yapılandırmasıyla doğrulayın.




33

	

Görmeyi tehdit eden göz hastalıklarının tanı ve prognozu ile kalp yetmezliği

	

ALINTIDA YOK

	

[10] “incident prediction of complex systemic disorders”; kalp yetmezliği ve miyokart enfarktüsü açıkça geçmiyor.

	

Hastalık adlarını doğrulayan alıntıyı ekleyin veya genel sistemik hastalık ifadesini kullanın.




34

	

Bu projede RETFound veya Vision Transformer eğitilmemiştir.

	

DOĞRULANAMAZ (kod)

	

Ölçümlerde B0 ve B3 sonuçları mevcut; tüm eğitim geçmişi sunulmamış.

	

Deney kapsamını eğitim kayıtlarıyla doğrulayın.




35

	

Daha az etiketli veriyle karşılaştırma, görevin kendi bağlamında okunmalıdır.

	

YORUM

	

[10] “label-efficient model adaptation”; karşılaştırmanın nasıl okunması gerektiği belirtilmemiş.

	

Yazar değerlendirmesi olarak ayırın.




36

	

Kaynak çalışma daha az etiketli veri kullanıldığında karşılaştırma modellerinden yüksek sonuçlar

	

ALINTIDA YOK

	

[10] “label-efficient model adaptation” ve “consistently outperforms several comparison models”; iki bulgunun doğrudan deneysel bağlantısı gösterilmemiş.

	

Etiket miktarına bağlı karşılaştırma alıntısını ekleyin veya iki iddiayı ayrı ifade edin.




37

	

Hedef en az bir gözde ETDRS düzeyi 35 veya üzeri ve/veya

	

ALINTIDA YOK

	

[2] “more than mild DR and diabetic macular edema”; ETDRS 35 ve en az bir göz koşulu bulunmuyor.

	

Hedef hastalığın ayrıntılı tanımını içeren kaynak bölümünü ekleyin.




38

	

Görüntülenebilirlik, sistemin değerlendirilebilir çıktı üretme boyutunu ele alır.

	

ALINTIDA YOK

	

[2] “imageability rate of 96.1%”; ölçütün operasyonel tanımı verilmemiş.

	

Görüntülenebilirlik ölçütünün kaynak tanımını ekleyin.




39

	

Buradaki retrospektif değerlendirmede aynı klinik çalışma tasarımı uygulanmadığından otonom kullanım için

	

DOĞRULANAMAZ (kod)

	

Ölçümlerde klinik çalışma protokolü bulunmuyor.

	

Mevcut araştırmanın retrospektif tasarımını yöntem bölümünde belgeleyin.




40

	

Tam analiz grubunda hedef hastalığı olanların 173/198'i, olmayanların 556/621'i doğru sınıflanmıştır.

	

ALINTIDA YOK

	

[2] 819, 198, %87,2 ve %90,7 mevcut; 173/198 ve 556/621 açıkça verilmemiş.

	

Kaynaktaki ham sınıflandırma sayılarını içeren alıntıyı ekleyin.




41

	

Bu ölçütler eşik seçimini ve değerlendirilemeyen görüntülerin ele alınmasını da klinik

	

YORUM

	

[11] Sevk nedenleri ve performans ölçütleri mevcut; eşik seçimiyle ilgili çıkarım belirtilmemiş.

	

Klinik eşik seçimi iddiasını kaldırın veya yazar değerlendirmesi olarak ayırın.




42

	

Mevcut araştırmada prospektif sevk veya üst okuma değerlendirmesi yapılmamıştır.

	

DOĞRULANAMAZ (kod)

	

Ölçümlerde prospektif sevk ve uzman üst okuma kayıtları bulunmuyor.

	

Araştırma protokolüyle doğrulayın.




43

	

### 2.1 Klasik görüntü işleme — Cuadros ve Bresnick'in EyePACS çalışması

	

BAŞLIK UYUMSUZ

	

[4] “license-free Web-based DRS system”

	

EyePACS tele-tarama çalışmasını 2.5 bölümüne taşıyın veya ayrı bir tele-tarama alt başlığı oluşturun.




44

	

### 2.4 Vision Transformer ve temel modeller

	

BAŞLIK UYUMSUZ

	

[10] Retinal temel model açıklanıyor; Vision Transformer mimarisi verilen alıntıda açıkça tanımlanmıyor.

	

Başlığı “Retinal temel modeller” olarak değiştirin veya Vision Transformer mimarisini doğrulayan alıntı ekleyin.




45

	

Tablo 1 — Voets [9]: Kaggle/Messidor-2; n kaynak özetinde verilmemiş

	

ALINTIDA YOK

	

[9] “Messidor-2 data set [...] consisting of 1748 images”; veri kümesinin toplam büyüklüğü mevcut, kullanılan kesin analiz örneklemi belirtilmemiş.

	

“Yeniden üretimde kullanılan kesin analiz örneklemi alıntıda belirtilmemiştir” şeklinde netleştirin.

ÖZET: Denetlenen cümle sayısı: 123. Sorunlu cümle sayısı: 42. Ek olarak 2 başlık uyumsuzluğu ve 1 tablo satırı sorunu olmak üzere toplam 45 bulgu bulunmaktadır. Denetime 8 literatür tablosu satırı da dahildir. Kod ve tam makale sunulmadığından yöntem uygulamalarına ilişkin doğrulama sınırlıdır.
