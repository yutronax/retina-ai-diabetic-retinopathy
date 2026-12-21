# Fundus Fotoğraflarından EfficientNet Tabanlı Beş Sınıflı Diyabetik Retinopati Derecelendirmesi: Hasta Düzeyinde Veri Bölme, Renk Uyumu ve Dış Doğrulama

<div style="text-align:center;margin-bottom:1em"><strong>Armağan Öztürk, Tuğba Karaca, Ali Eren Ballı, Fatma Güleryüz, Elyasa Akbolat, Yusuf Çınar</strong><br><em>Fırat Üniversitesi, Mühendislik Fakültesi, Bilgisayar Mühendisliği Bölümü, Elazığ</em></div>

## Özet

Bu çalışma, fundus fotoğraflarını DR yok, Hafif, Orta, Şiddetli ve Proliferatif sırasıyla beş diyabetik retinopati (DR) derecesine ayıran EfficientNet-B0 ve EfficientNet-B3 tabanlı bir deney hattını tanımlar. Veri hazırlama aşaması EyePACS biçimli dosya adlarından hasta kimliğini çıkarır; önce %15 test bölümünü, sonra kalan veriden 0,15/0,85 göreli oranıyla doğrulama bölümünü ayırır ve yaklaşık %70/%15/%15 eğitim-doğrulama-test dağılımı oluşturur. Kullanılan manifestte bu bölümler sırasıyla 24.855, 4.969 ve 4.968 görüntü, 7.367, 1.472 ve 1.475 hasta içermekte; üç ikili bölüm karşılaştırmasında hasta örtüşmesi sıfırdır. B3 rastgelelik tohumu 42 ve 123 iç testlerinde QWK sırasıyla 0,798 ve 0,805, makro-F1 0,612 ve 0,606, sevk edilebilir DR ROC-AUC 0,920 ve 0,923'tür. Beş modelin TTA olasılıklarını ortalayan toplulukta test, APTOS ve Messidor-2 QWK değerleri 0,820, 0,869 ve 0,700; doğrulamada öğrenilen eşikler uygulandığında 0,841, 0,856 ve 0,740'tır. Messidor-2'de sevk edilebilir DR derece ≥ 2 olarak tanımlandığında beş modelli TTA topluluğunun ROC-AUC değeri 0,950'dir.

**Anahtar kelimeler:** diyabetik retinopati, fundus görüntüsü, EfficientNet, hasta düzeyinde bölme, karesel ağırlıklı kappa, dış doğrulama, test-zamanı artırma.

## 1. Giriş

Otomatik fundus analizi, “sevk edilebilir DR” olarak tanımlanan durumu (orta veya daha ileri DR, sevk edilebilir diyabetik maküla ödemi ya da her ikisi) ikili biçimde saptamak üzere kullanılabilir [1].

Gulshan ve arkadaşları 128.175 retinal görüntüyle geliştirdikleri derin evrişimli ağı EyePACS-1'de 9.963 görüntü/4.997 hasta ve Messidor-2'de 1.748 görüntü/874 hasta üzerinde doğrulamış; sevk edilebilir DR için ROC-AUC değerlerini sırasıyla 0,991 ve 0,990 bildirmiştir [1]. Yüksek özgüllük çalışma noktasında EyePACS-1 için duyarlılık/özgüllük %90,3/%98,1, Messidor-2 için %87,0/%98,5; yüksek duyarlılık çalışma noktasında aynı değerler sırasıyla %97,5/%93,4 ve %96,1/%93,9'dur [1]. Abràmoff ve arkadaşlarının birinci basamakta yürüttüğü 900 katılımcılı pivotal çalışmada, tam analiz edilebilen 819 katılımcı içinde duyarlılık %87,2 ve özgüllük %90,7 bulunmuştur; görüntülenebilirlik oranı ise %96,1'dir [2].

Bu çalışma beş dereceli sınıflandırma uygular. Model seçme ölçütü, sınıflar arasındaki ordinal uzaklığı hesaba katan karesel ağırlıklı kappadır (QWK); hesaplanan diğer ölçütler makro-F1, derece ortalama mutlak hatası, sevk edilebilir DR ROC-AUC, çok sınıflı Brier skoru ve beklenen kalibrasyon hatasıdır. Hasta bazlı veri bölme, dış veri değerlendirmesi, çoklu rastgelelik tohumu eğitimi, topluluk ve TTA, doğrulama verisinde öğrenilen ordinal eşikler ile ONNX dışa aktarma ayrı betiklerde uygulanır.

## 2. Mevcut Yöntemler

### 2.1 Klasik görüntü işleme

Rasta ve arkadaşlarının verisi klinik retinal görüntüler ile DRIVE görüntülerinden oluşur. Karşılaştırma, retinal görüntünün aydınlatma ve kontrast özelliklerinin damarların ayrılmasına etkisini inceler; çalışmanın hedefi, renkli retinal görüntüler için en iyi aydınlatma düzeltme ve kontrast artırma tekniğini bulmaktır [3].

Yöntem, aydınlatma düzeltme ve kontrast artırma seçeneklerini karşılaştırır. Yeşil kanal üzerinde kontrast sınırlamalı uyarlamalı histogram eşitleme (contrast limited adaptive histogram equalization, CLAHE) bu seçeneklerden biridir. Yazarlara göre bildirilen sonuç, kullanılan ön işlemenin görev ve veriyle birlikte değerlendirilmesini gerektirir.

Ölçütler damar bölütleme duyarlılığı, özgüllüğü ve doğruluğudur; aydınlatma düzeltmede ise değişim katsayısı kullanılmıştır [3]. Bu ölçütler, her görüntü için DR derecesi üretmek yerine damarların ayrılmasını değerlendirir. Damar düzeyindeki duyarlılık artışı, bu makaledeki sevk edilebilir DR duyarlılığı ya da beş sınıflı makro-F1 ile aynı nicelik değildir [3].

Sonuçta yeşil kanalda CLAHE kullanımının aynı doğruluk düzeyinde damar bölütleme duyarlılığını %5'e kadar artırdığı bildirilmiştir. Mevcut modellerin aynı artışı ürettiği veya aynı damar bölütleme deneyini tekrar ettiği ileri sürülmez.

### 2.2 CNN ve transfer öğrenme

Tan ve Le'nin EfficientNet çalışması ImageNet sınıflandırmasını kullanır. Retina verisinde beş dereceli bir etiketleme çalışması değildir; burada kullanılan omurgaların mimari kaynağını ve ön eğitim yaklaşımını açıklar [5].

Yöntem ağ derinliğini, genişliğini ve giriş çözünürlüğünü bileşik ölçekleme ile birlikte değiştirir. Bu makalede ailenin B0 ve B3 üyeleri seçilmiştir. Mimari ailesinin özgün ImageNet deneyiyle bu araştırmanın hasta düzeyinde ayrılmış retinal test deneyi ayrı değerlendirmelerdir [5].

Ölçüt olarak ImageNet top-1 doğruluğu, model büyüklüğü ve çıkarım hızı kullanılır. Retinal QWK bu çalışmanın özgün mimari karşılaştırmasının ölçütü değildir. Dolayısıyla ImageNet doğruluğu, DR sınıfları arasındaki uzaklığın ne kadar korunduğuna ilişkin doğrudan bir sonuç sağlamaz [5].

EfficientNet-B7 için top-1 doğruluk %84,3, karşılaştırılan en iyi evrişimli ağa göre model büyüklüğü 8,4 kat küçük ve çıkarım 6,1 kat hızlı raporlanmıştır. Burada B7 eğitilmediğinden bu değerler B0 veya B3 için deney sonucu olarak aktarılmamıştır [5].

Gulshan ve arkadaşları geliştirme için 128.175 retinal görüntü kullanmıştır. Değerlendirme EyePACS-1'de 9.963 görüntü ve 4.997 hasta, Messidor-2'de 1.748 görüntü ve 874 hasta üzerinde yapılmıştır. Bu sayılar mevcut araştırmanın 1.744 görüntülü Messidor-2 alt kümesinden ayrıdır [1].

Yöntem derin evrişimli ağla sevk edilebilir DR saptamasıdır. Hedef orta veya daha ileri DR, sevk edilebilir diyabetik maküla ödemi ya da ikisinden birinin varlığını içerir. Bu makalenin yalnız DR derecesi en az iki olan görüntüleri pozitif kabul eden hedefiyle tanımlar tam olarak örtüşmez [1].

Ölçütler ROC-AUC, duyarlılık ve özgüllüktür. Yüksek özgüllük ve yüksek duyarlılık çalışma noktaları ayrı raporlanmıştır. İki farklı çalışma noktasının değerlendirildiği bildirilmiştir [1].

EyePACS-1 ve Messidor-2 AUC değerleri 0,991 ve 0,990'dır. Yüksek özgüllük noktasındaki duyarlılık/özgüllük EyePACS-1 için %90,3/%98,1, Messidor-2 için %87,0/%98,5; yüksek duyarlılık noktasında sırasıyla %97,5/%93,4 ve %96,1/%93,9 olarak verilmiştir [1].

Papadopoulos ve arkadaşları Kaggle ve Messidor-2 üzerinde sevk edilebilir DR'yi değerlendirmiştir. Ayrıca piksel düzeyinde lezyon açıklaması bulunan 81 IDRiD görüntüsünü yerelleştirme değerlendirmesi için kullanmıştır. Görüntü düzeyindeki etiketlerle piksel düzeyindeki açıklamalar iki ayrı değerlendirme kaynağıdır [7].

Yöntem dikdörtgen yamalardan yerel bilgi çıkaran çoklu örnek öğrenmesidir. Dikkat mekanizması yerel bilgileri görüntü düzeyinde birleştirir ve dikkat ağırlıklarından lezyon ısı haritaları üretir. Buradaki Grad-CAM uygulamasıysa son evrişim katmanındaki hedef sınıf gradyanlarını kullanır [7].

Saptama için AUC, lezyon yerelleştirme için kesinlik-duyarlılık eğrisi altında kalan alan (area under the precision-recall curve, AUPRC) raporlanır. Bu ayrım, kaynakta sınıflandırma ve yerelleştirme sonuçlarının ayrı raporlandığını gösterir [7]. Mevcut sistemde harita üretimi bulunması aynı yerelleştirme sınamasının yapıldığı anlamına gelmez [7].

Kaggle AUC'si 0,961, Messidor-2 AUC'si 0,976 ve IDRiD lezyon AUPRC'si 0,869'dur. Kaynaktaki bu değerler ayrı görevlerin sonuçları olarak korunmuştur. Mevcut araştırmada IDRiD lezyon karşılaştırması yapılmadığından doğrudan yerelleştirme farkı hesaplanmamıştır [7].

Ting ve arkadaşlarının değerlendirmesi toplam 494.661 retinal görüntüyü kapsar; DR eğitimi 76.370 ve DR değerlendirmesi 112.648 görüntüyle yürütülmüştür. Birincil doğrulama 14.880 hasta ve 71.896 görüntüden oluşur; on ek çok etnikli veri kümesinde 40.752 görüntü vardır [8].

Yöntem DR ve ilişkili göz hastalıkları için derin öğrenme sistemi geliştirilmesi ve farklı popülasyonlarda doğrulanmasıdır. Literatürdeki sistem düzeyindeki değerlendirme, tek bir mimarinin aynı veri bölmesinde yeniden eğitilmesiyle eşdeğer değildir. Burada topluluklar B0 ve B3 üyelerinin eşit ağırlıklı olasılık ortalamasıyla sınırlandırılmıştır [8].

Ölçütler sevk edilebilir ve görmeyi tehdit eden DR için AUC, duyarlılık ve özgüllüktür. Çok etnikli değerlendirmede farklı veri kümelerindeki AUC aralığı ayrıca verilir. Yazarların karşılaştırma yaklaşımı olarak birincil doğrulama değeri ile dış veri aralığı birlikte okunmuştur; bu, sonucun hangi dağılımda ölçüldüğünü görünür kılar.

Birincil doğrulamada sevk edilebilir DR AUC'si 0,936, duyarlılık %90,5 ve özgüllük %91,6'dür. Görmeyi tehdit eden DR için değerler 0,958, %100,0 ve %91,1'dür. Ek veri kümelerinde sevk edilebilir DR AUC aralığı 0,889–0,983 olarak bildirilmiştir [8].

Voets ve arkadaşları halka açık Kaggle EyePACS ve Messidor-2 verisini kullanmıştır. Özgün çalışmada görüntüler uzman panelince yeniden derecelendirilmişken, bu yeniden üretimde görüntü başına tek derece kullanılmıştır [9].

Yöntem Gulshan yaklaşımının yeniden üretimidir. Veri erişimi ve etiket yapısı değiştiğinden çalışma yalnız ağ kodunu tekrar çalıştırma değildir. Eğitim örnekleminin ve referans etiketlerin yeniden üretilebilirlik üzerindeki rolünü, bu iki veri kümesindeki gözlemlerle tartışır [9].

Ölçüt sevk edilebilir DR için ROC-AUC'dir. Aynı ölçüt adı kullanılsa da veri sürümünün farklı olması aynı örnekler üzerinde eşleştirilmiş ölçüm bulunduğunu göstermez. Mevcut araştırmanın dış doğrulamasında da veri sayısı, hedef tanımı ve ön işleme bu nedenle birlikte açıklanmıştır [9].

Kaggle EyePACS AUC'si 0,951, Messidor-2 AUC'si 0,853 bulunmuş; özgün çalışmanın yaklaşık 0,990 düzeyindeki AUC'si yeniden üretilememiştir. Voets ve arkadaşları, farkın görüntü başına tek derece kullanımından veya farklı verilerden kaynaklanabileceğini belirtmiştir [9].

### 2.3 Topluluk yöntemleri

Chilukoti ve arkadaşlarının verisi EyePACS, APTOS ve Messidor veri kümelerini kapsar. Çalışmanın görevi beş dereceli DR sınıflandırmasıdır. Bu görev mevcut makalenin derecelendirme hedefiyle aynı türdedir; ancak veri bölmeleri, etiket kaynakları ve değerlendirme görüntüleri aynı kabul edilmemiştir [6].

Yöntem transfer öğrenme, CLAHE, Gaussian bulanıklaştırma ve topluluğu birleştirir. Yazarların değerlendirmesine göre bu bileşenlerin birlikte kullanılması, tek bir omurga değişiminin etkisinin ayrıştırılmasını güçleştirir. Mevcut çalışmada da renk uyumu, mimari, rastgelelik tohumu ve karar eşikleri ayrı tablolarla raporlanır.

Ölçüt karesel ağırlıklı kappadır. QWK sınıf etiketlerinin sırasını kullanır ve etiket uyuşmazlıklarına duyarlıdır [6]. Yazarların değerlendirmesine göre bu nedenle QWK, sevk edilebilir DR AUC'siyle aynı sütunda sıralanmamalıdır. Yazarların karşılaştırma sınırlılığı olarak, aynı adı taşıyan veri kümelerinde QWK karşılaştırılırken kullanılan sürüm ve bölmenin de dikkate alınması gerekir.

EyePACS, APTOS ve Messidor QWK değerleri sırasıyla 0,901, 0,967 ve 0,944'tür. Bunlar kaynak çalışmanın sonuçlarıdır. Burada dış doğrulamada elde edilen APTOS ve Messidor-2 değerleriyle sayısal fark verilebilir, fakat aynı hastalarda yapılmış eşleştirilmiş deney sonucuna dönüştürülemez [6].

### 2.4 Retinal temel modeller

Zhou ve arkadaşlarının RETFound sistemi 1,6 milyon etiketsiz retinal görüntü üzerinde ön eğitilmiştir. Sonraki değerlendirmeler retinal hastalıklar yanında sistemik sonuçları da kapsar. Veri ölçeği, burada kullanılan ImageNet başlangıç ağırlıkları ve denetimli DR eğitiminden farklıdır [10].

Yöntem öz denetimli retinal temel model ön eğitimi ve ardından etiketli görevlere uyarlamadır. Görmeyi tehdit eden göz hastalıklarının tanı ve prognozu ile kalp yetmezliği ve miyokart enfarktüsü gibi sistemik sonuçlar incelenir. Bu projede RETFound veya Vision Transformer eğitilmemiştir [10].

Ölçütler göreve bağlı değerlendirmelerden oluşur; eldeki kaynak özetinde bütün görevleri temsil eden tek birleşik DR ölçütü verilmez. Bu nedenle literatür tablosuna doğrulanmamış bir QWK ya da AUC eklenmemiştir. Yazarların değerlendirmesine göre daha az etiketli veriyle karşılaştırma, görevin kendi bağlamında okunmalıdır.

Kaynak çalışma daha az etiketli veri kullanıldığında karşılaştırma modellerinden yüksek sonuçlar bildirmiştir. Bu nitel bulgu, mevcut B0/B3 deneyinde aynı kazanımın elde edildiği iddiası değildir. Temel modeller burada uygulanmış deneyden ayrı bir yöntem ailesi olarak konumlandırılmıştır [10].

### 2.5 Ticari ve otonom sistemler

Abràmoff ve arkadaşlarının birinci basamak çalışmasına 900 katılımcı kaydolmuş, 892'si işlemleri tamamlamış ve 819'u tam analiz edilebilmiştir. Tam analiz grubunda 198 katılımcıda hedef hastalık vardır. Katılımcı sayısıyla değerlendirilen görüntü sayısı aynı birim değildir [2].

Yöntem otonom tanı sisteminin klinik değerlendirilmesidir. Hedef en az bir gözde ETDRS düzeyi 35 veya üzeri ve/veya diyabetik maküla ödemi, yani hafiften fazla DR olarak tanımlanmıştır. Bu hasta düzeyindeki hedef, mevcut makalenin görüntü düzeyindeki beş sınıflı hedefinden ayrılır [2].

Ölçütler duyarlılık, özgüllük ve görüntülenebilirliktir. Buradaki retrospektif değerlendirmede aynı klinik çalışma tasarımı uygulanmadığından otonom kullanım için eşdeğer bir kanıt ileri sürülmez [2].

Duyarlılık %87,2, özgüllük %90,7 ve görüntülenebilirlik %96,1 bildirilmiştir. Tam analiz grubunda hedef hastalığı olanların 173/198'i, olmayanların 556/621'i doğru sınıflanmıştır. Bu sayılar mevcut deneyin test karışıklık matrisinin hücreleri olarak kullanılmamıştır [2].

Ruamviboonsuk ve arkadaşlarının Tayland ulusal tarama değerlendirmesi dokuz birinci basamak merkezini kapsar. Toplam 7.940 kişi taranmış, 7.651 kişi analize alınmıştır. Bu yapı yalnız önceden toplanmış bir görüntü arşivindeki geriye dönük sınıflandırmadan farklıdır [11].

Yöntem gerçek zamanlı sistemin prospektif, çok merkezli tarama akışında incelenmesidir. Sevk nedenleri DR, maküla ödemi, derecelendirilemeyen görüntü ve düşük görme keskinliğini içerir. Uzman üst okuyucularla değerlendirme de bu klinik iş akışının parçasıdır [11].

Ölçütler görmeyi tehdit eden DR için doğruluk, duyarlılık ve özgüllük ile sevk kapsamıdır. Yazarların değerlendirmesine göre bu ölçütler eşik seçimini ve değerlendirilemeyen görüntülerin ele alınmasını da görünür kılar. Mevcut araştırmada prospektif sevk veya üst okuma değerlendirmesi yapılmamıştır [11].

Sistemin doğruluğu %94,7, duyarlılığı %91,4 ve özgüllüğü %95,4; uzman üst okuyucuların değerleri %93,5, %84,8 ve %95,5'dür. Toplam 2.412 kişi, yani %31,5, belirtilen nedenlerle sevk edilmiştir. Bu oran mevcut veri kümelerindeki pozitif etiket sıklığıyla özdeş değildir [11].

Cuadros ve Bresnick'in EyePACS çalışması, Kaliforniya pilotundaki 2005–2006 döneminde 3.562 karşılaşmayı kapsayan bir tele-tarama uygulamasını tanımlar. Veri yalnız bir görüntü arşivi değildir; birinci basamak noktalarından görüntü aktarımı ve uzman değerlendirmesini birlikte içeren bir iş akışıdır [4].

Yöntemde hasta başına iki dış ve altı retinal olmak üzere sekiz yüksek çözünürlüklü görüntü güvenli sunucuya aktarılır. Görüntüler sertifikalı derecelendiriciler tarafından yorumlanır. EyePACS adı hem klinik tarama hizmetini hem de sonraki araştırmalarda kullanılan görüntü kaynağını ifade edebilir [4]; bu kullanım [1] ve [9] kaynaklarında da görülmektedir.

Ölçüt olarak tarama kapsamı ve görmeyi tehdit eden retinopati için sevk oranı raporlanır. Bunlar bir sinir ağının QWK veya ROC eğrisi altında kalan alanı değildir [4]. Yazarların değerlendirmesine göre hizmet ölçeğiyle algoritmik ayrım gücü birbirine karıştırılmamalıdır.

Sonuçlar, 2006 sonrasında 120'den fazla birinci basamak noktasına ve 34.000'den fazla taramaya genişlemeyi içerir. Görmeyi tehdit eden retinopati için sevk oranı %8,21 olarak bildirilmiştir. Bu oran bir sınıflandırma doğruluğu değildir ve mevcut deneylerin hasta başına sevk oranıyla karşılaştırılmamıştır [4].

### 2.6 Literatür karşılaştırma tablosu

Tablo 1, veri birimini ve hedefi sonuçla birlikte gösterir. Görüntü sayısı, hasta sayısı ve farklı hastalık hedefleri aynı örneklem büyüklüğü gibi yorumlanmamıştır.

**Tablo 1.** Literatürde veri, yöntem ve ölçütler; kaynak çalışmalar; örneklem büyüklükleri satırlarda

| Çalışma | Veri ve n | Yöntem/hedef | Ölçüt ve sonuç |
|---|---|---|---|
| Gulshan [1] | EyePACS-1 n=9.963; Messidor-2 n=1.748 | CNN; sevk edilebilir DR | AUC 0,991/0,990 |
| Abràmoff [2] | n=819 analiz edilebilir kişi | Otonom sistem; hafiften fazla DR | Duyarlılık %87,2; özgüllük %90,7 |
| Chilukoti [6] | EyePACS/APTOS/Messidor; n kaynak özetinde verilmemiş | Transfer ve topluluk; beş derece | QWK 0,901/0,967/0,944 |
| Papadopoulos [7] | Kaggle/Messidor-2; IDRiD n=81 | Çoklu örnek ve dikkat | AUC 0,961/0,976; AUPRC 0,869 |
| Ting [8] | Birincil doğrulama n=71.896 görüntü | Derin öğrenme; sevk edilebilir DR | AUC 0,936 |
| Voets [9] | Kaggle/Messidor-2; n kaynak özetinde verilmemiş | Halka açık veriyle yeniden üretim | AUC 0,951/0,853 |
| Zhou [10] | Ön eğitim n=1,6 milyon görüntü | Retinal temel model | Tek birleşik DR ölçütü verilmemiş |
| Ruamviboonsuk [11] | n=7.651 analiz edilen kişi | Prospektif tarama | Doğruluk %94,7; duyarlılık %91,4 |

Tablo 1'de sayısal AUC değerlerinin en yükseği Gulshan'ın EyePACS-1 sonucunda 0,991, en düşüğü Voets'in Messidor-2 sonucunda 0,853'tür; aradaki fark 0,138'dir. Bu aralık ortak testte model sıralaması değildir. QWK raporlanan Chilukoti çalışmasında en yüksek değer APTOS'ta 0,967, en düşük EyePACS'ta 0,901 ve fark 0,066'dır. Veri, görev ve ölçüt değiştiği için AUC, QWK ve klinik duyarlılık değerleri tek bir ortak başarı yüzdesine dönüştürülmemiştir.

## 3. Mevcut Yöntemlerin Eksiklikleri

### 3.1 Hasta düzeyinde bağımsızlık ve veri sızıntısı

DeepDRiD veri kümesi 500 hastadan 2.000 standart DR görüntüsü ile 128 hastadan 256 ultra-geniş alan görüntüsü içerir; her hastanın dört fundus görüntüsü bulunur [12]. Yazarlara göre görüntü düzeyinde rastgele bölme hasta düzeyinde bağımsızlık sağlamaz. Bu projede incelenen Kaggle hazır bölmesinde testteki 3.374 hastanın 2.822'si eğitim bölümünde de bulunmuş ve 4.971 test görüntüsünün 3.365'i `_aug_` ekli kopya olarak sayılmıştır. Bu nedenle yeniden oluşturulan deney bölmesi hasta kimliğini grup değişkeni olarak kullanır.

### 3.2 Etiket değişkenliği ve referans standart

Krause ve arkadaşlarının retinal uzman uzlaşısını referans aldığı çalışmada uzman uzlaşısı ile göz hekimlerinin çoğunluk kararı arasında 193 uyuşmazlık bulunmuş; bunların %36'sı kaçırılan mikroanevrizma, %20'si artefakt ve %16'sı yanlış sınıflanan kanamayla ilişkilendirilmiştir [13]. Referansa göre kappa değerleri uzmanlarda 0,82–0,91, göz hekimlerinde 0,80–0,84 ve algoritmada 0,84 aralığında bulunmuştur [13]. Uzman uzlaşısı, DR derecelendirmesindeki hataları azaltmaktadır [13].

### 3.3 Sınıf dengesizliği ve komşu dereceler

Beş sınıflı DR çalışmalarını birleştiren meta-analizde duyarlılık No DR için %95,19, Hafif için %72,06, Orta için %84,33, Şiddetli için %75,84 ve PDR için %78,82 olarak raporlanmıştır [14]. Aynı analizde birleştirilmiş duyarlılık değerlerinin DR dereceleri arasında önemli ölçüde farklılaştığı bildirilmiştir [14]. Bu çalışmada eğitim frekanslarından ters oranlı sınıf ağırlıkları hesaplanır ve değerlendirmede sınıf destekleriyle birlikte makro-F1 ve QWK raporlanır.

### 3.4 Tek ölçüt ve tek çalışma noktası

Doğruluk, 0→1 hatasıyla 0→4 hatasını aynı sayıda yanlış olarak değerlendirir ve hatanın şiddetini dikkate almaz [6]; QWK ise etiket uyuşmazlığının şiddetini dikkate alır [6]. Gulshan ve arkadaşları duyarlılık ve özgüllüğü, geliştirme kümesinden seçilen iki çalışma noktasında bildirmiştir [1]. Bu çalışma QWK, makro-F1, derece-MAE, sevk edilebilir DR ROC-AUC, Brier ve ECE'yi birlikte üretir.

### 3.5 Dış veri, cihaz ve iş akışı kayması

Voets ve arkadaşlarının yeniden üretiminde gözlenen AUC düşüşü için görüntü başına tek derece kullanımı ve farklı veri olabileceği belirtilmiştir [9]. Tayland prospektif çalışması ise yalnız algoritma doğruluğunu değil dokuz merkezde gerçek zamanlı sevk akışını ve görüntülerin uzmanlarca üst-okunmasını da değerlendirmiştir [11]. Bu çalışmada dış veri olarak APTOS ve Messidor-2 kullanılmış, iki veri kümesine de eğitim biçimine uyumlu ön işleme uygulanmıştır.

### 3.6 Açıklanabilirlik ve görüntü kalitesi

Grad-CAM, hedef sınıfın son evrişim katmanına akan gradyanlarını kanal ağırlıklarına dönüştürerek kaba bir sınıf-ayırıcı yerelleştirme haritası üretir ve modelin yeniden eğitilmesini veya mimarisinin değiştirilmesini gerektirmez [15]. DeepDRiD yarışmasında DR derecelendirmesinin ağırlıklı kappası 0,82–0,93, görüntü kalitesi doğruluğu 0,65–0,70 aralığında bildirilmiş ve kalite değerlendirmesi ayrı alt görev olarak ele alınmıştır [12]. Bu projenin Grad-CAM modülü bulunmaktadır, ancak bağımsız bir görüntü kalitesi modeli yoktur.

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
\hat y_n=\sum_{k=0}^{C-1}k p_{n,k},\qquad L=L_{CE}+\lambda\,\frac{1}{B}\sum_{n=1}^{B}\mathrm{SmoothL1}(\hat y_n,y_n)
$$

burada $\hat y_n$ beklenen sıralı dereceyi, $n$ mini yığın içindeki örnek indisini, SmoothL1 terimi mini yığın üzerinde ortalama alınarak indirgenir, $C$ sınıf sayısını, $k$ sınıf indisini, $p_{n,k}$ sınıf olasılığını, $L$ toplam kaybı, $L_{CE}$ çapraz entropiyi, $\lambda$ sıralı kayıp katsayısını ve $y_n$ hedef dereceyi belirtir.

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

Sevk AUC için pozitif gerçek etiket iki veya üzeridir; olasılık ikinci, üçüncü ve dördüncü sınıfların toplamıdır. Bu toplama işlemi derece kararından bağımsızdır. Doğruluk bütün görüntülerde doğru derece oranını, derece ortalama mutlak hatası (mean absolute error, MAE) gerçek ve kestirilen derece arasındaki mutlak farkın ortalamasını verir. Değerlendirmede farklı hata türlerini ölçen birden fazla ölçüt raporlanmıştır.

Hasta düzeyinde bootstrap yeniden örneklemede benzersiz hasta kimlikleri yerine koymalı seçilir ve seçilen hastanın bütün görüntüleri birlikte alınır. İşlem 1.000 kez tekrarlanır; QWK, makro-F1 ve sevk AUC için yüzde 2,5 ve 97,5 yüzdelikleri güven aralığı olarak kullanılır. Yeniden örnekleme birimi görüntü değildir. Hasta düzeyinde bölme ve bootstrap işlemleri aynı hasta kimliği tanımına dayanmaktadır.

### 4.10 Açıklanabilirlik ve dağıtım

Grad-CAM uygulaması son evrişim katmanının ileri aktivasyonlarını ve hedef sınıf gradyanlarını yakalar; gradyanları uzamsal ortalayarak kanal ağırlıkları üretir, ağırlıklı aktivasyon toplamına ReLU uygulayıp haritayı giriş boyutuna getirir. Bu işlem Grad-CAM yönteminin hedef sınıf gradyanlarıyla kaba yerelleştirme tanımını uygular [15].

ONNX dışa aktarma, eğitilmiş PyTorch modelini softmax katmanıyla sarar, sabit 1×3×384×384 girdiyle opset 17 biçiminde `image` girişli ve `probabilities` çıkışlı model üretir. Dışa aktarılan model CPUExecutionProvider ile ONNX Runtime'da çalıştırılır ve PyTorch olasılıklarına rtol=10⁻³, atol=10⁻⁴ toleransıyla eşitliği doğrulanır. Masaüstü çıkarım sözleşmesi, görüntünün `preprocess.json` içindeki kırpma, renk uyumu, boyutlandırma ve normalizasyon parametreleriyle hazırlanıp ONNX Runtime'a verilmesi ve `probabilities` adlı beş sınıflı çıktının okunmasıdır.


Grad-CAM haritası sınıf skorunun hangi uzamsal etkinliklerle ilişkili olduğunu gösterir; patoloji uzmanı tarafından çizilmiş bir lezyon maskesi yerine geçmez. Bu deneyde harita üretmekle nicel lezyon yerelleştirmesi doğrulamak birbirinden ayrılmıştır. Görüntü kalitesini bağımsız olarak kabul veya reddeden bir model bulunmadığından, açıklama haritası kalite kontrolü olarak da kullanılmamıştır.

Dağıtım çıktısı tek bir beş sınıflı ağın olasılık sözleşmesini korur. ONNX eşdeğerliği tek rastgele tensörle sınandığından bu sınama bütün görüntü ön işleme zincirinin ya da beş model topluluğunun masaüstüne taşındığını göstermez. C# uygulamasındaki ön işlemenin eğitimdeki renk uyumu, kırpma ve normalizasyonla aynı olması ayrıca gerekir. Burada verilen tolerans sayısal çıktı yakınlığına aittir; klinik duyarlılık toleransı ya da cihazlar arasında performans garantisi değildir.

## 5. Deney Düzeni ve Sonuçlar

### 5.1 Deney protokolü

Deneyler aynı hasta düzeyinde ayrılmış iç bölme üzerinde yürütüldü. İç test (n=4.968), APTOS 2019 (n=3.662) ve Messidor-2 (n=1.744) ayrı değerlendirme ortamları olarak ele alındı. B0-T42, B0-T123 ve B0-T456 aynı mimarinin farklı rastgelelik tohumlarını; B3-T42 ve B3-T123 sıralı kayıpla eğitilmiş B3 üyelerini ifade eder. Model seçimi ve derece eşiklerinin öğrenilmesi doğrulama verisinde yapıldı. Dış veri etiketleri, model kontrol noktası ya da eşik seçmek için kullanılmadı.

Tek model değerlendirme çıktılarıyla topluluk analizinde yeniden hesaplanan tek model çıktıları ayrı çalıştırmalardır. Bunların bazı QWK ve makro-F1 değerleri üçüncü ondalıkta farklılaşır. Bu nedenle ilk tek model tablolarında bağımsız değerlendirme kayıtları, topluluk karşılaştırmalarında aynı topluluk çalıştırmasının olasılıkları kullanıldı. Tablolarda görülen yuvarlama, hesaplama tamamlandıktan sonra üç ondalığa standart yuvarlama kuralıyla (yarım değerler yukarı) uygulandı; farklar kaynak değerlerden hesaplandığında yuvarlanmış iki hücrenin farkından ayrılabilir.

### 5.2 Veri sızıntısı analizi

Tablo 3 hazır veri dağıtımı ile yeniden oluşturulan bölmeleri gösterir. Hazır dağıtımda hasta adları ve artırılmış kopyalar ayrı incelendi. Hastanın iki gözünü veya aynı hastadan türetilmiş örnekleri farklı bölümlere koymak, görüntü adlarının farklı olmasına karşın aynı kişiye ait bilginin eğitim ve teste yayılmasına izin verir. Yeniden bölme bu nedenle dosya sayısına göre rastgele örnek seçmek yerine hasta grubunu taşır.

**Tablo 3.** Hazır ve yeniden oluşturulan bölmeler; iç veri; görüntü ve hasta sayıları satırlarda

| Bölüm/karşılaştırma | Görüntü | Hasta | `_aug_` kopyası | Eğitimle ortak hasta |
|---|---:|---:|---:|---:|
| Hazır eğitim | 34.792 | 10.314 | 23.620 | — |
| Hazır doğrulama | 9.940 | 5.334 | 6.766 | 4.309 |
| Hazır test | 4.971 | 3.374 | 3.365 | 2.822 |
| Yeni eğitim | 24.855 | 7.367 | — | — |
| Yeni doğrulama | 4.969 | 1.472 | — | 0 |
| Yeni test | 4.968 | 1.475 | — | 0 |

Tablo 3'te görüntü sayısı en yüksek bölüm hazır eğitimde 34.792, en düşük bölüm yeni testte 4.968'dir; fark 29.824 görüntüdür. Eğitimle ortak hasta sayısı hazır doğrulamada 4.309 ve hazır testte 2.822 iken yeni doğrulama ve yeni testte sıfırdır. Yeni eğitimde 24.855, yeni doğrulamada 4.969 ve yeni testte 4.968 görüntü vardır; yeni eğitim ile test arasındaki fark 19.887 görüntüdür. Yeni üç bölümdeki hasta sayıları 7.367, 1.472 ve 1.475'tir.

Sıfır hasta kesişimi, aynı kimlik altında kayıtlı örneklerin bölümler arasında paylaşılmadığını gösterir. Bununla birlikte bu sonuç bütün örneklerin özgün, artırılmamış görüntüler olduğunu kanıtlamaz. Hazır testte sayılan 3.365 artırılmış kopya, hazır bölmeye aittir; bu sayı yeni iç testte aynı sayıda artırılmış görüntü bulunduğu biçiminde aktarılmamıştır. Hasta ayrıklığı ile kopya kökeninin değerlendirilmesi iki ayrı kontroldür. Yeni bölmenin sonuçları hazır bölmenin ölçümleriyle eşleştirilmiş bir performans deneyi oluşturmadığından sızıntının giderilmesine tek başına bir QWK kazanımı atanmamıştır.

### 5.3 İç test sonuçları

B0-T42 bağımsız değerlendirmesinde QWK 0,777 ve hasta düzeyinde bootstrap yüzde 95 güven aralığı 0,745–0,806'dır. Makro-F1 0,603 ve aralığı 0,572–0,633; sevk AUC 0,908 ve aralığı 0,890–0,924'tür. Derece-MAE 0,563, Brier 0,534 ve ECE 0,066 bulunmuştur. Tablo 4, sınıf bazında değerlendirme ölçütlerini verir.

**Tablo 4.** B0-T42 sınıf ölçütleri; İç test; n=4.968

| Sınıf | Kesinlik | Duyarlılık | Özgüllük | F1 | AUC | n |
|---|---|---|---|---|---|---|
| DR yok | 0,531 | 0,743 | 0,835 | 0,619 | 0,893 | 1.000 |
| Hafif | 0,559 | 0,492 | 0,906 | 0,524 | 0,844 | 971 |
| Orta | 0,523 | 0,467 | 0,893 | 0,493 | 0,828 | 1.000 |
| Şiddetli | 0,674 | 0,612 | 0,925 | 0,641 | 0,883 | 999 |
| Proliferatif | 0,770 | 0,705 | 0,947 | 0,736 | 0,933 | 998 |

Tablo 4'te en yüksek F1 Proliferatif sınıfta 0,736, en düşük Orta sınıfta 0,493'tür; fark 0,243'tür. En yüksek duyarlılık DR yok sınıfında 0,743, en düşük Orta sınıfta 0,467 ve fark 0,276'dır. Kesinlik Proliferatif sınıfta 0,770 ile en yüksek, Orta sınıfta 0,523 ile en düşüktür; fark 0,247'dir. Sınıf desteklerinin 971–1.000 arasında olduğu görülmektedir.

Karışıklık matrisi Şekil 1'de, sevk ROC eğrisi Şekil 2'de ve güvenilirlik grafiği Şekil 3'te verilmiştir. Matris derece hatasının yönünü, ROC eğrisi ikili sevk sıralamasını, güvenilirlik grafiği ise güven ile gözlenen doğruluğun ilişkisini gösterir. Aynı sınıflandırıcı bu üç gösterimde farklı bir açıdan değerlendirilir; yüksek bir AUC bütün derece sınıflarının aynı duyarlılığa sahip olduğunu belirtmez.

![Şekil 1. B0-T42 iç test karışıklık matrisi](../sekiller/confusion_matrix.png)

![Şekil 2. B0-T42 iç test sevk edilebilir DR ROC eğrisi](../sekiller/roc_referable.png)

![Şekil 3. B0-T42 iç test güvenilirlik grafiği](../sekiller/reliability.png)

### 5.4 Renk uyumu ve APTOS dış doğrulama

Tablo 5 ham renkli APTOS girdisiyle eğitim biçimine uyumlu ön işlemeden geçirilmiş girdiyi karşılaştırır. Modelin etiket uzayı değişmemiştir. Karşılaştırmanın değişkeni, renk ve kontrast biçiminin eğitime uyarlanmasıdır. Bu nedenle sonuç iki bağımsız mimarinin yarışı olarak değerlendirilmemiştir.

**Tablo 5.** Ham ve uyumlu girdi karşılaştırması; APTOS 2019; n=3.662

| Girdi | QWK | makro-F1 | MAE | Brier | ECE | sevk AUC |
|---|---|---|---|---|---|---|
| Ham APTOS | -0,174 | 0,146 | 1,379 | 0,858 | 0,215 | 0,539 |
| Uyumlu APTOS | 0,837 | 0,402 | 0,432 | 0,569 | 0,114 | 0,958 |

Tablo 5'te en yüksek QWK uyumlu girdide 0,837, en düşük ham girdide −0,174'tür; kaynak değerlerle fark 1,011'dir. Makro-F1 0,146'dan 0,402'ye 0,256; sevk AUC 0,539'dan 0,958'e 0,420 artmıştır. Hata ölçütlerinde en düşük değerler uyumlu girdidedir: MAE 1,379'dan 0,432'ye, Brier 0,858'den 0,569'a, ECE 0,215'ten 0,114'e değişir. Kaynak değerlerden hesaplanan azalmalar sırasıyla 0,947, 0,288 ve 0,101'dir.

Ham ve uyumlu girdi değerlendirmelerinde farklı ölçüt değerleri elde edilmiştir; bütün sınıfların aynı ölçüde ayrıldığını göstermez. Uyumlu APTOS'taki 370 Hafif görüntünün hiçbiri Hafif olarak tahmin edilmemiştir; bunların 219'u Orta, 83'ü Şiddetli tahmin edilmiştir. Beş sınıflı QWK'nin yükselmesi bu sınıftaki sıfır duyarlılığı ortadan kaldırmaz. Bu nedenle dış veri değerlendirmesinde yalnız QWK'ye dayanarak sınıf düzeyindeki davranış çıkarılmamıştır. Ön işleme karşılaştırması Şekil 4'te, uyumlu APTOS matrisi Şekil 5'te gösterilmiştir.

![Şekil 4. APTOS 2019 ham ve uyumlu ön işleme ölçütleri](../sekiller/aptos_uyum.png)

![Şekil 5. Uyumlu APTOS 2019 karışıklık matrisi](../sekiller/aptos_cm.png)

### 5.5 Çoklu tohum tekrarı

B0 tohum tekrarı Tablo 6'da verilmiştir. Aynı veri bölmesi üzerinde ayrı başlangıçlar kullanıldığı için tohumlar farklı test örneklemleri değildir. Tekrarlar arasında ölçüt değerleri farklılaşmıştır; bu farkın nedenleri ayrıştırılmamıştır. Üç tekrar, geniş bir rastgelelik dağılımının kesin tahmini olarak sunulmamıştır.

**Tablo 6.** B0 rastgelelik tohumu tekrarları; İç test n=4.968 ve APTOS 2019 n=3.662

| Model | İç QWK | makro-F1 | MAE | Brier | ECE | sevk AUC | APTOS QWK |
|---|---|---|---|---|---|---|---|
| B0-T42 | 0,777 | 0,603 | 0,563 | 0,534 | 0,066 | 0,908 | 0,837 |
| B0-T123 | 0,793 | 0,604 | 0,533 | 0,540 | 0,139 | 0,918 | 0,843 |
| B0-T456 | 0,795 | 0,600 | 0,538 | 0,532 | 0,066 | 0,913 | 0,843 |

Tablo 6'da iç test QWK'si B0-T456 için 0,795 ile en yüksek, B0-T42 için 0,777 ile en düşüktür; fark 0,018'dir. APTOS QWK'si de bu iki modelde sırasıyla 0,843 ve 0,837 olup fark 0,007'dir. İç test makro-F1'i B0-T123 için 0,604 ile en yüksek, B0-T456 için 0,600 ile en düşüktür. Dolayısıyla en yüksek QWK'ye sahip tekrar bütün ölçütlerde en yüksek değerleri üretmez. Tohum karşılaştırması Şekil 6'da aynı iki veri ortamı için gösterilmiştir.

![Şekil 6. B0-T42, B0-T123 ve B0-T456 iç test ve APTOS ölçütleri](../sekiller/coklu_seed.png)

### 5.6 EfficientNet-B3 sonuçları

Tablo 7, B3-T42 ve B3-T123 bağımsız test sonuçlarını verir. B3 koşulunda giriş çözünürlüğü ve mimari yanında dropout, öğrenme oranı, mini yığın, ağırlık azalması ve sıralı kayıp da B0 koşulundan farklıdır. Bu karşılaştırma yalnız ağ büyüklüğünün tek değişken olduğu bir ablasyon değildir.

**Tablo 7.** B3 bağımsız değerlendirme sonuçları; İç test; n=4.968

| Model | QWK | makro-F1 | MAE | Brier | ECE | sevk AUC |
|---|---|---|---|---|---|---|
| B3-T42 | 0,798 | 0,612 | 0,520 | 0,539 | 0,103 | 0,920 |
| B3-T123 | 0,805 | 0,606 | 0,520 | 0,524 | 0,071 | 0,923 |

Tablo 7'de en yüksek QWK B3-T123 için 0,805, en düşük B3-T42 için 0,798'dir; fark 0,008'dir. Sevk AUC 0,923 ile B3-T123'te daha yüksek, makro-F1 0,612 ile B3-T42'de daha yüksektir. Brier ve ECE B3-T123'te sırasıyla 0,524 ve 0,071 iken B3-T42'de 0,539 ve 0,103'tür. Eğitim geçmişleri sırasıyla sekiz ve yedi eğitim dönemi kaydeder. Bu sayılar yapılandırılmış 20 dönem üst sınırına ulaşıldığını göstermez; erken durdurmayla uyumludur.

### 5.7 Topluluk ve eşik sonuçları

Tablo 8 aynı topluluk analizinin iç test sonuçlarını gösterir. B0×3, B3×2 ve Tümü×5 üyelerin özgün ve yatay çevrilmiş olasılıklarını eşit ağırlıkla birleştirir. +eşik satırları aynı olasılıkları doğrulamada öğrenilen derece eşikleriyle karara dönüştürür; yeni bir ağ eğitimi yapılmaz.

**Tablo 8.** Topluluk ve karar eşikleri; İç test; n=4.968

| Varyant | QWK | makro-F1 | sevk AUC | doğruluk | ECE |
|---|---|---|---|---|---|
| B0×3 | 0,814 | 0,627 | 0,926 | 0,627 | 0,028 |
| B0×3+eşik | 0,836 | 0,553 | 0,926 | 0,561 | 0,028 |
| B3×2 | 0,813 | 0,628 | 0,929 | 0,629 | 0,041 |
| B3×2+eşik | 0,836 | 0,510 | 0,929 | 0,523 | 0,041 |
| Tümü×5 | 0,820 | 0,640 | 0,931 | 0,640 | 0,022 |
| Tümü×5+eşik | 0,841 | 0,514 | 0,931 | 0,530 | 0,022 |

Tablo 8'de en yüksek QWK Tümü×5+eşik için 0,841, en düşük B3×2 için 0,813'tür; fark 0,028'dir. En yüksek makro-F1 Tümü×5 için 0,640, en düşük B3×2+eşik için 0,510 ve fark 0,131'dir. Tümü×5'e eşik uygulanması QWK'yi kaynak değerlerle 0,021 artırırken makro-F1'i 0,127 ve doğruluğu 0,110 azaltır. AUC 0,931 düzeyinde aynı kalır.

ECE sütunu, tahmin güveni ile gözlenen doğruluk arasındaki kalibrasyon farkını gösterir. Derece eşikleri olasılık vektörünü değiştirmediğinden eşikli ve eşiksiz satırlarda aynı ECE elde edilir. Bu durum eşikli kararın kalibre edildiği anlamına gelmez. Model içi topluluklar ve farklı mimarili topluluk aynı ağırlıklandırma kuralıyla kurulmuştur; hiçbir üyeye doğrulama performansına göre ayrı bir katsayı verilmemiştir. Tümü×5 sonucu hem üç B0 hem iki B3 üyesini içerdiğinden yalnız mimari çeşitliliği ile model sayısının etkisi bu tablodan ayrılamaz.

APTOS topluluk sonuçları Tablo 9'da sunulmuştur. Aynı doğrulama eşiklerinin dış veriye aktarılması, dış etiketlerle yeniden eşik ayarı yapılmasından ayrılır. Bu aktarım, eşik kuralının iç doğrulama ortamından başka bir dağılıma taşındığında nasıl davrandığını gösterir.

**Tablo 9.** Toplulukların dış doğrulaması; APTOS 2019; n=3.662

| Varyant | QWK | makro-F1 | sevk AUC | doğruluk | ECE |
|---|---|---|---|---|---|
| B0×3 | 0,863 | 0,464 | 0,966 | 0,705 | 0,062 |
| B0×3+eşik | 0,858 | 0,490 | 0,966 | 0,658 | 0,062 |
| B3×2 | 0,863 | 0,443 | 0,968 | 0,668 | 0,091 |
| B3×2+eşik | 0,852 | 0,436 | 0,968 | 0,608 | 0,091 |
| Tümü×5 | 0,869 | 0,464 | 0,968 | 0,698 | 0,056 |
| Tümü×5+eşik | 0,856 | 0,458 | 0,968 | 0,623 | 0,056 |

Tablo 9'da QWK Tümü×5 için 0,869 ile en yüksek, B3×2+eşik için 0,852 ile en düşüktür; kaynak değerlerle fark 0,018'dir. Tümü×5'e eşik uygulanınca QWK 0,856'ya, makro-F1 0,458'e ve doğruluk 0,623'e değişir. QWK azalması kaynak değerlerle 0,013'tür. İç testte QWK artışı sağlayan aynı karar kuralının APTOS'ta azalma ürettiği görülmüştür; bu durum eşiklerin iç doğrulama dağılımına bağlılıkla tutarlı olabilir. Bu sonuç dış veri üzerinde yeni bir eşik araması yapılarak düzeltilmiş olarak raporlanmamıştır.

### 5.8 Messidor-2 dış doğrulama

Messidor-2 değerlendirmesi 1.744 derecelendirilebilir görüntü içerir. Sınıfların sırasıyla sayıları 1.017, 270, 347, 75 ve 35'tir. Bu dağılım yaklaşık eşit destekli iç testten farklıdır. Renk uyumunda yeşil kanal, eşik 10 ile retina alanı kırpma, 512 × 512'e ölçekleme ve CLAHE aynı tanımla kullanılmıştır. Sonuçlar Tablo 10'da verilmiştir; eşikler iç doğrulamada öğrenilen değerleri korur.

**Tablo 10.** Toplulukların dış doğrulaması; Messidor-2; n=1.744

| Varyant | QWK | makro-F1 | sevk AUC | doğruluk | ECE |
|---|---|---|---|---|---|
| B0×3 | 0,650 | 0,483 | 0,935 | 0,694 | 0,036 |
| B0×3+eşik | 0,669 | 0,416 | 0,935 | 0,657 | 0,036 |
| B3×2 | 0,765 | 0,530 | 0,950 | 0,729 | 0,056 |
| B3×2+eşik | 0,784 | 0,470 | 0,950 | 0,681 | 0,056 |
| Tümü×5 | 0,700 | 0,505 | 0,950 | 0,716 | 0,020 |
| Tümü×5+eşik | 0,740 | 0,438 | 0,950 | 0,664 | 0,020 |

Tablo 10'da en yüksek QWK B3×2+eşik için 0,784, en düşük B0×3 için 0,650 ve fark 0,134'tür. En yüksek makro-F1 B3×2 için 0,530, en düşük B0×3+eşik için 0,416 ve fark 0,114'tür. Tümü×5'in QWK'si 0,700'den eşikle 0,740'a yükselirken makro-F1 0,505'ten 0,438'e, doğruluk 0,716'dan 0,664'e iner. Sevk AUC her iki durumda 0,950'dir. Bu nedenle Messidor-2'de en yüksek QWK'ye sahip varyantla en yüksek makro-F1'e sahip varyant aynı değildir.

Messidor-2'nin çoğunluk sınıfı DR yoktur ve Proliferatif destek yalnız 35 görüntüdür. İç test ile dış veri doğruluğunun farklı olması, tek başına dış verinin daha kolay veya daha zor olduğunu kanıtlamaz; destek ve etiket dağılımı değişmiştir. Sevk AUC'nin hesaplanmasında yine derece en az iki pozitif kabul edilir. Maküla ödemi için ayrı çıktı olmadığı için literatürde DR veya ödem üzerinden tanımlanan birleşik sevk hedefi burada yeniden kurulmamıştır.

### 5.9 Literatürle karşılaştırma

Tümü×5'in Messidor-2 sevk AUC'si 0,950, Gulshan ve arkadaşlarının 0,990 sonucundan 0,040 düşük, Voets ve arkadaşlarının 0,853 sonucundan 0,097 yüksektir [1], [9]. Bu farklar aynı görüntülerde eşleştirilmiş karşılaştırmalar değildir. Mevcut 1.744 görüntülü alt küme, Gulshan ve arkadaşlarının 1.748 görüntülü (1.745'i tamamen derecelendirilebilir) Messidor-2 değerlendirmesiyle aynı büyüklükte değildir [1]. Ayrıca sevk hedefinin maküla ödemini içerip içermemesi sonucun anlamını değiştirir. Bu nedenlerle sayısal fark, yöntemlerden birinin bütün klinik koşullarda üstünlüğü olarak kullanılmamıştır.

Chilukoti ve arkadaşlarının Messidor veri kümesindeki QWK'si 0,944'tür [6]. Tümü×5'in Messidor-2 eşiksiz ve eşikli değerleri 0,700 ve 0,740 olduğundan farklar sırasıyla 0,244 ve 0,204'tür. Ancak Messidor ile Messidor-2 adları, veri sürümü ve bölme protokolü açıklanmadan aynı deney olarak kabul edilmemiştir. Tablo 1 bu karşılaştırmalarda görev ve ölçüt ayrımını korur. Beş dereceli QWK ile sevk AUC'nin farklı sonuç vermesi de çelişki değildir: ilk ölçüt bütün derece kararlarını, ikincisi birleştirilmiş ikili olasılık sıralamasını değerlendirir.

Mevcut deneyler ortak bir iç bölme, iki dış veri ortamı ve açık karar tanımıyla raporlanmıştır. Bulguların kapsamı bu retrospektif görüntülerle sınırlıdır. Klinik iş akışındaki görüntülenebilirlik, hasta başına sevk, üst okuma ve prospektif izlem bu tablolardaki sonuçlardan çıkarılmamıştır. Bu boyutlar Abràmoff ve Ruamviboonsuk çalışmalarında farklı tasarımlar altında değerlendirilmiştir [2], [11].

## 6. Sınırlamalar

Birinci sınırlama, kullanılan eğitim etiketlerinin bu çalışma içinde çoklu uzman uzlaşısıyla yeniden derecelendirilmemesidir; literatürde 193 çoğunluk-uzlaşı uyuşmazlığı ve retina uzmanlarının referans standartla uyumu için 0,82–0,91 kappa aralığı bildirilmiştir [13]. İkinci sınırlama, iç test manifestinde `_aug_` ekli görüntülerin bulunmasıdır; hasta ayrıklığı sağlansa da bu dosyalar özgün kaynak görüntülerden türetilmiş olabilir. Üçüncü sınırlama, APTOS ham sonucunda QWK'nin −0,174, uyumlu sonucunda 0,837 olması ve iki değer arasındaki farkın 1,011 olmasıdır.

Dördüncü sınırlama, uyumlu APTOS karışıklık matrisinde Hafif sınıfına ait hiçbir örneğin doğru tahmin edilmemesi (Hastalık Yok sınıfından yalnız bir görüntünün Hafif olarak tahmin edilmesi) ve 370 Hafif görüntünün 219'unun Orta, 83'ünün Şiddetli olarak sınıflanmasıdır. Beşinci sınırlama, eşiklerin yalnız doğrulama QWK'sini eniyilemesi; beş modelli TTA topluluğunda eşik uygulaması test makro-F1'ini 0,6404'ten 0,5136'ya ve doğruluğu 0,6401'den 0,5300'a düşürmüştür. Altıncı sınırlama, Grad-CAM modülü bulunmasına karşın nicel lezyon yerelleştirme doğrulaması ve bağımsız görüntü kalitesi sınıflandırmasının yapılmamış olmasıdır.

Yedinci sınırlama, bootstrap biriminin dosya adından çıkarılan hasta kimliğine bağlı olması; kimliği çıkarılamayan değerlendirme dosyalarında dosya gövdesinin ayrı hasta birimi olarak kullanılmasıdır. Sekizinci sınırlama, sonuçların retrospektif veri kümelerine dayanması ve birinci basamak iş akışında prospektif sevk sonucu üretmemesidir; gerçek zamanlı, çok merkezli iş akışı değerlendirmesi literatürde ayrı bir prospektif tasarımla yapılmıştır [11]. Dokuzuncu sınırlama, ONNX eşdeğerliğinin rastgele tek bir tensörde sayısal yakınlıkla doğrulanması; cihaz, işletim sistemi ve masaüstü uygulama sürümleri arasında uçtan uca performans çalışması yapılmamasıdır.

## 7. Sonuç

Hasta-bazlı yeniden bölme, hazır veri bölümündeki 2.822 eğitim–test ortak hastasını sıfıra indirmiştir. EfficientNet-B3 rastgelelik tohumu 42 ve 123 iç testlerinde QWK 0,798 ve 0,805, makro-F1 0,612 ve 0,606, sevk edilebilir DR ROC-AUC 0,920 ve 0,923 üretmiştir. Beş modelli TTA topluluğunun test, APTOS ve Messidor-2 QWK değerleri 0,820, 0,869 ve 0,700; sevk edilebilir DR ROC-AUC değerleri 0,931, 0,968 ve 0,950'dir. Doğrulamada öğrenilen ordinal eşikler QWK değerlerini aynı sırayla 0,841, 0,856 ve 0,740 olarak değiştirmiştir. Sistem; sabit ön işleme meta verisi, opset 17 ONNX modeli ve CPU ONNX Runtime doğrulaması üretmektedir.

## Kaynakça

[1] V. Gulshan, L. Peng, M. Coram, M. C. Stumpe, D. Wu, A. Narayanaswamy vd., “Development and validation of a deep learning algorithm for detection of diabetic retinopathy in retinal fundus photographs,” *JAMA*, c. 316, sy. 22, ss. 2402–2410, 2016, doi: 10.1001/jama.2016.17216.

[2] M. D. Abràmoff, P. T. Lavin, M. Birch, N. Shah ve J. C. Folk, “Pivotal trial of an autonomous AI-based diagnostic system for detection of diabetic retinopathy in primary care offices,” *NPJ Digital Medicine*, c. 1, s. 39, 2018, doi: 10.1038/s41746-018-0040-6.

[3] S. H. Rasta, M. E. Partovi, H. Seyedarabi ve A. Javadzadeh, “A comparative study on preprocessing techniques in diabetic retinopathy retinal images: illumination correction and contrast enhancement,” *Journal of Medical Signals and Sensors*, c. 5, sy. 1, ss. 40–48, 2015, doi: 10.4103/2228-7477.150414.

[4] J. Cuadros ve G. Bresnick, “EyePACS: an adaptable telemedicine system for diabetic retinopathy screening,” *Journal of Diabetes Science and Technology*, c. 3, sy. 3, ss. 509–516, 2009, doi: 10.1177/193229680900300315.

[5] M. Tan ve Q. V. Le, “EfficientNet: Rethinking model scaling for convolutional neural networks,” *arXiv:1905.11946*, 2019.

[6] S. V. Chilukoti, L. Shan, V. S. Tida, A. S. Maida ve X. Hei, “A reliable diabetic retinopathy grading via transfer learning and ensemble learning with quadratic weighted kappa metric,” *BMC Medical Informatics and Decision Making*, c. 24, sy. 1, s. 37, 2024, doi: 10.1186/s12911-024-02446-x.

[7] A. Papadopoulos, F. Topouzis ve A. Delopoulos, “An interpretable multiple-instance approach for the detection of referable diabetic retinopathy in fundus images,” *Scientific Reports*, c. 11, sy. 1, s. 14326, 2021, doi: 10.1038/s41598-021-93632-8.

[8] D. S. W. Ting, C. Y. Cheung, G. Lim, G. S. W. Tan, N. D. Quang, A. Gan vd., “Development and validation of a deep learning system for diabetic retinopathy and related eye diseases using retinal images from multiethnic populations with diabetes,” *JAMA*, c. 318, sy. 22, ss. 2211–2223, 2017, doi: 10.1001/jama.2017.18152.

[9] M. Voets, K. Møllersen ve L. A. Bongo, “Reproduction study using public data of: Development and validation of a deep learning algorithm for detection of diabetic retinopathy in retinal fundus photographs,” *PLOS ONE*, c. 14, sy. 6, e0217541, 2019, doi: 10.1371/journal.pone.0217541.

[10] Y. Zhou, M. A. Chia, S. K. Wagner, M. S. Ayhan, D. J. Williamson, R. R. Struyven vd., “A foundation model for generalizable disease detection from retinal images,” *Nature*, c. 622, sy. 7981, ss. 156–163, 2023, doi: 10.1038/s41586-023-06555-x.

[11] P. Ruamviboonsuk, R. Tiwari, R. Sayres, V. Nganthavee, K. Hemarat, A. Kongprayoon vd., “Real-time diabetic retinopathy screening by deep learning in a multisite national screening programme: a prospective interventional cohort study,” *The Lancet Digital Health*, c. 4, sy. 4, ss. e235–e244, 2022, doi: 10.1016/S2589-7500(22)00017-6.

[12] R. Liu, X. Wang, Q. Wu, L. Dai, X. Fang, T. Yan vd., “DeepDRiD: Diabetic retinopathy-grading and image quality estimation challenge,” *Patterns*, c. 3, sy. 6, s. 100512, 2022, doi: 10.1016/j.patter.2022.100512.

[13] J. Krause, V. Gulshan, E. Rahimy, P. Karth, K. Widner, G. S. Corrado vd., “Grader variability and the importance of reference standards for evaluating machine learning models for diabetic retinopathy,” *Ophthalmology*, c. 125, sy. 8, ss. 1264–1272, 2018, doi: 10.1016/j.ophtha.2018.01.034.

[14] X. Yan, S. Lei, L. Hu, M. Qin ve N. Wu, “Diagnostic accuracy and clinical performance of deep learning models for grading diabetic retinopathy: a systematic review and meta-analysis,” *Frontiers in Endocrinology*, c. 17, s. 1853785, 2026, doi: 10.3389/fendo.2026.1853785.

[15] R. R. Selvaraju, M. Cogswell, A. Das, R. Vedantam, D. Parikh ve D. Batra, “Grad-CAM: Visual explanations from deep networks via gradient-based localization,” *arXiv:1610.02391*, 2016.


## Ek A. Yeniden Üretilebilirlik: Dosya ve Yapılandırma Eşlemesi

**Tablo A1.** Ana metindeki yöntem ve bulguların dosya eşlemesi

| İçerik | Dosya/yapılandırma |
|---|---|
| Model mimarileri | `retina-ai-v2/src/model.py` |
| B0 ve B3 yapılandırmaları | `retina-ai-v2/configs/config_gpu.yaml`; `retina-ai-v2/configs/config_b3_ordinal.yaml` |
| Hasta düzeyinde bölme | `retina-ai-v2/src/prepare_data.py` |
| Veri kümesi ve dönüşümler | `retina-ai-v2/src/dataset.py` |
| Ön işleme ve renk uyumu | `retina-ai-v2/src/preprocess.py`; `retina-ai-v2/src/harmonize_external.py`; `retina-ai-v2/outputs/preprocess.json` |
| Eğitim ve kayıp | `retina-ai-v2/src/train.py`; `retina-ai-v2/outputs/logs_gpu/history.json` |
| Ölçütler ve bootstrap | `retina-ai-v2/src/utils.py`; `retina-ai-v2/src/evaluate.py` |
| Topluluk, TTA ve eşikler | `retina-ai-v2/src/ensemble.py`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json` |
| Sızıntı analizi | `retina-ai-v2/outputs/analiz/sizinti_analizi.json` |
| İç test ölçütleri | `retina-ai-v2/outputs/logs/metrics.json`; `retina-ai-v2/outputs/logs/per_class.csv` |
| B0 çoklu tohum | `retina-ai-v2/outputs/seeds/test_123.json`; `retina-ai-v2/outputs/seeds/test_456.json`; `retina-ai-v2/outputs/seeds/aptos_123/metrics.json`; `retina-ai-v2/outputs/seeds/aptos_456/metrics.json` |
| B3 çoklu tohum | `retina-ai-v2/outputs/b3/test_b3_seed42.json`; `retina-ai-v2/outputs/b3/test_b3_seed123.json`; `retina-ai-v2/outputs/b3/logs_s42/history.json`; `retina-ai-v2/outputs/b3/logs_s123/history.json` |
| APTOS ham ve uyumlu değerlendirme | `retina-ai-v2/outputs/external/metrics_ham.json`; `retina-ai-v2/outputs/external/metrics_uyumlu.json` |
| Messidor-2 dağılımı | `retina-ai-v2/outputs/ensemble/messidor_dagilim.txt` |
| Grad-CAM | `retina-ai-v2/src/gradcam.py` |
| Model dışa aktarma | `retina-ai-v2/src/export_onnx.py` |

Kod düzeyindeki sınıf ve alan adları ana metinden çıkarılmıştır. Sınıf sırasını denetleyen yükleyici `OrderedImageFolder`, omurga dondurma alanı `requires_grad`, bölme hatası `ValueError`, eksik kimlikte görüntü düzeyine dönüş seçeneği `warn_fallback` ve dışa aktarma giriş/çıkış adları `image`/`probabilities` olarak uygulanmıştır.
