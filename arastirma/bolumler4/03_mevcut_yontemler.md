## 2. Mevcut Yöntemler

### 2.1 Klasik görüntü işleme

Rasta ve arkadaşlarının verisi klinik retinal görüntüler ile DRIVE görüntülerinden oluşur. Karşılaştırma, retinal görüntünün aydınlatma ve kontrast özelliklerinin damarların ayrılmasına etkisini inceler; çalışmanın hedefi beş dereceli hastalık sınıflandırmasından önceki görüntü hazırlama basamağıdır [3].

Yöntem, aydınlatma düzeltme ve kontrast artırma seçeneklerini karşılaştırır. Yeşil kanal üzerinde kontrast sınırlamalı uyarlamalı histogram eşitleme (contrast limited adaptive histogram equalization, CLAHE) bu seçeneklerden biridir. Dolayısıyla bildirilen sonuç, kullanılan ön işlemenin görev ve veriyle birlikte değerlendirilmesini gerektirir [3].

Ölçütler damar bölütleme duyarlılığı ve doğruluğudur. Bu ölçütler, her görüntü için DR derecesi üretmek yerine damarların ayrılmasını değerlendirir. Damar düzeyindeki duyarlılık artışı, bu makaledeki sevk edilebilir DR duyarlılığı ya da beş sınıflı makro-F1 ile aynı nicelik değildir [3].

Sonuçta yeşil kanalda CLAHE kullanımının aynı doğruluk düzeyinde damar bölütleme duyarlılığını %5'e kadar artırdığı bildirilmiştir. Bu sonuç burada renk uyumunun gerekçesi olarak ele alınır; mevcut modellerin aynı artışı ürettiği veya aynı damar bölütleme deneyini tekrar ettiği ileri sürülmez [3].

Cuadros ve Bresnick'in EyePACS çalışması, Kaliforniya pilotundaki 2005–2006 döneminde 3.562 karşılaşmayı kapsayan bir tele-tarama uygulamasını tanımlar. Veri yalnız bir görüntü arşivi değildir; birinci basamak noktalarından görüntü aktarımı ve uzman değerlendirmesini birlikte içeren bir iş akışıdır [4].

Yöntemde hasta başına iki dış ve altı retinal olmak üzere sekiz yüksek çözünürlüklü görüntü güvenli sunucuya aktarılır. Görüntüler sertifikalı derecelendiriciler tarafından yorumlanır. Bu nedenle EyePACS adı hem klinik hizmetin hem sonraki araştırmalarda kullanılan görüntü kaynaklarının bağlamını ifade edebilir [4].

Ölçüt olarak tarama kapsamı ve görmeyi tehdit eden retinopati için sevk oranı raporlanır. Bunlar bir sinir ağının QWK veya ROC eğrisi altında kalan alanı değildir. Hizmet ölçeğiyle algoritmik ayrım gücünün birbirine karıştırılmaması, aynı veri kaynağından söz eden çalışmaların okunmasında gereklidir [4].

Sonuçlar, 2006 sonrasında 120'den fazla birinci basamak noktasına ve 34.000'den fazla taramaya genişlemeyi içerir. Görmeyi tehdit eden retinopati için sevk oranı %8,210 olarak bildirilmiştir. Bu oran bir sınıflandırma doğruluğu değildir ve mevcut deneylerin hasta başına sevk oranıyla karşılaştırılmamıştır [4].

### 2.2 CNN ve transfer öğrenme

Tan ve Le'nin EfficientNet çalışması ImageNet sınıflandırmasını kullanır. Retina verisinde beş dereceli bir etiketleme çalışması değildir; burada kullanılan omurgaların mimari kaynağını ve ön eğitim yaklaşımını açıklar [5].

Yöntem ağ derinliğini, genişliğini ve giriş çözünürlüğünü bileşik ölçekleme ile birlikte değiştirir. Bu makalede ailenin B0 ve B3 üyeleri seçilmiştir. Mimari ailesinin özgün ImageNet deneyiyle bu araştırmanın hasta düzeyinde ayrılmış retinal test deneyi ayrı değerlendirmelerdir [5].

Ölçüt olarak ImageNet top-1 doğruluğu, model büyüklüğü ve çıkarım hızı kullanılır. Retinal QWK bu çalışmanın özgün mimari karşılaştırmasının ölçütü değildir. Dolayısıyla ImageNet doğruluğu, DR sınıfları arasındaki uzaklığın ne kadar korunduğuna ilişkin doğrudan bir sonuç sağlamaz [5].

EfficientNet-B7 için top-1 doğruluk %84,300, karşılaştırılan en iyi evrişimli ağa göre model büyüklüğü 8,4 kat küçük ve çıkarım 6,1 kat hızlı raporlanmıştır. Burada B7 eğitilmediğinden bu değerler B0 veya B3 için deney sonucu olarak aktarılmamıştır [5].

Gulshan ve arkadaşları geliştirme için 128.175 retinal görüntü kullanmıştır. Değerlendirme EyePACS-1'de 9.963 görüntü ve 4.997 hasta, Messidor-2'de 1.748 görüntü ve 874 hasta üzerinde yapılmıştır. Bu sayılar mevcut araştırmanın 1.744 görüntülü Messidor-2 alt kümesinden ayrıdır [1].

Yöntem derin evrişimli ağla sevk edilebilir DR saptamasıdır. Hedef orta veya daha ileri DR, sevk edilebilir diyabetik maküla ödemi ya da ikisinden birinin varlığını içerir. Bu makalenin yalnız DR derecesi en az iki olan görüntüleri pozitif kabul eden hedefiyle tanımlar tam olarak örtüşmez [1].

Ölçütler ROC-AUC, duyarlılık ve özgüllüktür. Yüksek özgüllük ve yüksek duyarlılık çalışma noktaları ayrı raporlanmıştır. Böylece tek bir olasılık sıralamasından farklı sevk kararlarının üretilebildiği gösterilir; AUC tek başına klinik çalışma noktasını belirtmez [1].

EyePACS-1 ve Messidor-2 AUC değerleri 0,991 ve 0,990'dır. Yüksek özgüllük noktasındaki duyarlılık/özgüllük EyePACS-1 için %90,300/%98,100, Messidor-2 için %87,000/%98,500; yüksek duyarlılık noktasında sırasıyla %97,500/%93,400 ve %96,100/%93,900 olarak verilmiştir [1].

Chilukoti ve arkadaşlarının verisi EyePACS, APTOS ve Messidor veri kümelerini kapsar. Çalışmanın görevi beş dereceli DR sınıflandırmasıdır. Bu görev mevcut makalenin derecelendirme hedefiyle aynı türdedir; ancak veri bölmeleri, etiket kaynakları ve değerlendirme görüntüleri aynı kabul edilmemiştir [6].

Yöntem transfer öğrenme, CLAHE, Gaussian bulanıklaştırma ve topluluğu birleştirir. Bu bileşenlerin birlikte kullanılması, tek bir omurga değişiminin etkisiyle bütün işlem hattının etkisini ayırmayı gerektirir. Mevcut çalışmada da renk uyumu, mimari, rastgelelik tohumu ve karar eşikleri ayrı tablolarla raporlanır [6].

Ölçüt karesel ağırlıklı kappadır. QWK sınıf etiketlerinin sırasını kullanır; bu nedenle sevk edilebilir DR AUC'siyle aynı sütunda üstünlük sıralaması kurmaya uygun değildir. Aynı adı taşıyan veri kümelerinde QWK karşılaştırılırken kullanılan sürüm ve bölmenin de dikkate alınması gerekir [6].

EyePACS, APTOS ve Messidor QWK değerleri sırasıyla 0,901, 0,967 ve 0,944'tür. Bunlar kaynak çalışmanın sonuçlarıdır. Burada dış doğrulamada elde edilen APTOS ve Messidor-2 değerleriyle sayısal fark verilebilir, fakat aynı hastalarda yapılmış eşleştirilmiş deney sonucuna dönüştürülemez [6].

Papadopoulos ve arkadaşları Kaggle ve Messidor-2 üzerinde sevk edilebilir DR'yi değerlendirmiştir. Ayrıca piksel düzeyinde lezyon açıklaması bulunan 81 IDRiD görüntüsünü yerelleştirme değerlendirmesi için kullanmıştır. Görüntü düzeyindeki etiketlerle piksel düzeyindeki açıklamalar iki ayrı değerlendirme kaynağıdır [7].

Yöntem dikdörtgen yamalardan yerel bilgi çıkaran çoklu örnek öğrenmesidir. Dikkat mekanizması yerel bilgileri görüntü düzeyinde birleştirir ve dikkat ağırlıklarından lezyon ısı haritaları üretir. Buradaki Grad-CAM uygulamasıysa son evrişim katmanındaki hedef sınıf gradyanlarını kullanır [7].

Saptama için AUC, lezyon yerelleştirme için kesinlik-duyarlılık eğrisi altında kalan alan (area under the precision-recall curve, AUPRC) raporlanır. Bu ayrım, sınıflandırma ölçütünün açıklama haritasının doğruluğunu tek başına göstermediğini belirtir. Mevcut sistemde harita üretimi bulunması aynı yerelleştirme sınamasının yapıldığı anlamına gelmez [7].

Kaggle AUC'si 0,961, Messidor-2 AUC'si 0,976 ve IDRiD lezyon AUPRC'si 0,869'dur. Kaynaktaki bu değerler ayrı görevlerin sonuçları olarak korunmuştur. Mevcut araştırmada IDRiD lezyon karşılaştırması yapılmadığından doğrudan yerelleştirme farkı hesaplanmamıştır [7].

### 2.3 Topluluk yöntemleri

Ting ve arkadaşlarının değerlendirmesi toplam 494.661 retinal görüntüyü kapsar; DR eğitimi 76.370 ve DR değerlendirmesi 112.648 görüntüyle yürütülmüştür. Birincil doğrulama 14.880 hasta ve 71.896 görüntüden oluşur; on ek çok etnikli veri kümesinde 40.752 görüntü vardır [8].

Yöntem DR ve ilişkili göz hastalıkları için derin öğrenme sistemi geliştirilmesi ve farklı popülasyonlarda doğrulanmasıdır. Literatürdeki sistem düzeyindeki değerlendirme, tek bir mimarinin aynı veri bölmesinde yeniden eğitilmesiyle eşdeğer değildir. Burada topluluklar B0 ve B3 üyelerinin eşit ağırlıklı olasılık ortalamasıyla sınırlandırılmıştır [8].

Ölçütler sevk edilebilir ve görmeyi tehdit eden DR için AUC, duyarlılık ve özgüllüktür. Çok etnikli değerlendirmede farklı veri kümelerindeki AUC aralığı ayrıca verilir. Birincil doğrulama değeri ile dış veri aralığının birlikte okunması, sonucun hangi dağılımda ölçüldüğünü görünür kılar [8].

Birincil doğrulamada sevk edilebilir DR AUC'si 0,936, duyarlılık %90,500 ve özgüllük %91,600'dür. Görmeyi tehdit eden DR için değerler 0,958, %100,000 ve %91,100'dür. Ek veri kümelerinde sevk edilebilir DR AUC aralığı 0,889–0,983 olarak bildirilmiştir [8].

Voets ve arkadaşları halka açık Kaggle EyePACS ve Messidor-2 verisini kullanmıştır. Özgün araştırmadaki halka açık olmayan eğitim görüntülerinin ve yeniden derecelendirilmiş çoklu uzman etiketlerinin yerine halka açık dağıtım ve görüntü başına tek derece kullanılmıştır [9].

Yöntem Gulshan yaklaşımının yeniden üretimidir. Veri erişimi ve etiket yapısı değiştiğinden çalışma yalnız ağ kodunu tekrar çalıştırma değildir. Eğitim örnekleminin ve referans etiketlerin yeniden üretilebilirlik üzerindeki rolünü, bu iki veri kümesindeki gözlemlerle tartışır [9].

Ölçüt sevk edilebilir DR için ROC-AUC'dir. Aynı ölçüt adı kullanılsa da veri sürümünün farklı olması aynı örnekler üzerinde eşleştirilmiş ölçüm bulunduğunu göstermez. Mevcut araştırmanın dış doğrulamasında da veri sayısı, hedef tanımı ve ön işleme bu nedenle birlikte açıklanmıştır [9].

Kaggle EyePACS AUC'si 0,951, Messidor-2 AUC'si 0,853 bulunmuş; özgün çalışmanın yaklaşık 0,990 düzeyindeki AUC'si yeniden üretilememiştir. Sonuç burada yalnız mimari seçimine bağlanmaz; veri ve etiket farkları kaynakta belirtilen bağlamın bir parçasıdır [9].

### 2.4 Vision Transformer ve temel modeller

Zhou ve arkadaşlarının RETFound sistemi 1,6 milyon etiketsiz retinal görüntü üzerinde ön eğitilmiştir. Sonraki değerlendirmeler retinal hastalıklar yanında sistemik sonuçları da kapsar. Veri ölçeği, burada kullanılan ImageNet başlangıç ağırlıkları ve denetimli DR eğitiminden farklıdır [10].

Yöntem öz denetimli retinal temel model ön eğitimi ve ardından etiketli görevlere uyarlamadır. Görmeyi tehdit eden göz hastalıklarının tanı ve prognozu ile kalp yetmezliği ve miyokart enfarktüsü gibi sistemik sonuçlar incelenir. Bu projede RETFound veya Vision Transformer eğitilmemiştir [10].

Ölçütler göreve bağlı değerlendirmelerden oluşur; eldeki kaynak özetinde bütün görevleri temsil eden tek birleşik DR ölçütü verilmez. Bu nedenle literatür tablosuna doğrulanmamış bir QWK ya da AUC eklenmemiştir. Daha az etiketli veriyle karşılaştırma, görevin kendi bağlamında okunmalıdır [10].

Kaynak çalışma daha az etiketli veri kullanıldığında karşılaştırma modellerinden yüksek sonuçlar bildirmiştir. Bu nitel bulgu, mevcut B0/B3 deneyinde aynı kazanımın elde edildiği iddiası değildir. Temel modeller burada uygulanmış deneyden ayrı bir yöntem ailesi olarak konumlandırılmıştır [10].

### 2.5 Ticari ve otonom sistemler

Abràmoff ve arkadaşlarının birinci basamak çalışmasına 900 katılımcı kaydolmuş, 892'si işlemleri tamamlamış ve 819'u tam analiz edilebilmiştir. Tam analiz grubunda 198 katılımcıda hedef hastalık vardır. Katılımcı sayısıyla değerlendirilen görüntü sayısı aynı birim değildir [2].

Yöntem otonom tanı sisteminin klinik değerlendirilmesidir. Hedef en az bir gözde ETDRS düzeyi 35 veya üzeri ve/veya diyabetik maküla ödemi, yani hafiften fazla DR olarak tanımlanmıştır. Bu hasta düzeyindeki hedef, mevcut makalenin görüntü düzeyindeki beş sınıflı hedefinden ayrılır [2].

Ölçütler duyarlılık, özgüllük ve görüntülenebilirliktir. Görüntülenebilirlik, sistemin değerlendirilebilir çıktı üretme boyutunu ele alır. Buradaki retrospektif değerlendirmede aynı klinik çalışma tasarımı uygulanmadığından otonom kullanım için eşdeğer bir kanıt ileri sürülmez [2].

Duyarlılık %87,200, özgüllük %90,700 ve görüntülenebilirlik %96,100 bildirilmiştir. Tam analiz grubunda hedef hastalığı olanların 173/198'i, olmayanların 556/621'i doğru sınıflanmıştır. Bu sayılar mevcut deneyin test karışıklık matrisinin hücreleri olarak kullanılmamıştır [2].

Ruamviboonsuk ve arkadaşlarının Tayland ulusal tarama değerlendirmesi dokuz birinci basamak merkezini kapsar. Toplam 7.940 kişi taranmış, 7.651 kişi analize alınmıştır. Bu yapı yalnız önceden toplanmış bir görüntü arşivindeki geriye dönük sınıflandırmadan farklıdır [11].

Yöntem gerçek zamanlı sistemin prospektif, çok merkezli tarama akışında incelenmesidir. Sevk nedenleri DR, maküla ödemi, derecelendirilemeyen görüntü ve düşük görme keskinliğini içerir. Uzman üst okuyucularla değerlendirme de bu klinik iş akışının parçasıdır [11].

Ölçütler görmeyi tehdit eden DR için doğruluk, duyarlılık ve özgüllük ile sevk kapsamıdır. Bu ölçütler eşik seçimini ve değerlendirilemeyen görüntülerin ele alınmasını da klinik bağlamda görünür kılar. Mevcut araştırmada prospektif sevk veya üst okuma değerlendirmesi yapılmamıştır [11].

Sistemin doğruluğu %94,700, duyarlılığı %91,400 ve özgüllüğü %95,400; uzman üst okuyucuların değerleri %93,500, %84,800 ve %95,500'dür. Toplam 2.412 kişi, yani %31,500, belirtilen nedenlerle sevk edilmiştir. Bu oran mevcut veri kümelerindeki pozitif etiket sıklığıyla özdeş değildir [11].

### 2.6 Literatür karşılaştırma tablosu

Tablo 1, veri birimini ve hedefi sonuçla birlikte gösterir. Görüntü sayısı, hasta sayısı ve farklı hastalık hedefleri aynı örneklem büyüklüğü gibi yorumlanmamıştır.

**Tablo 1.** Literatürde veri, yöntem ve ölçütler; kaynak çalışmalar; örneklem büyüklükleri satırlarda

| Çalışma | Veri ve n | Yöntem/hedef | Ölçüt ve sonuç |
|---|---|---|---|
| Gulshan [1] | EyePACS-1 n=9.963; Messidor-2 n=1.748 | CNN; sevk edilebilir DR | AUC 0,991/0,990 |
| Abràmoff [2] | n=819 analiz edilebilir kişi | Otonom sistem; hafiften fazla DR | Duyarlılık %87,200; özgüllük %90,700 |
| Chilukoti [6] | EyePACS/APTOS/Messidor; n kaynak özetinde verilmemiş | Transfer ve topluluk; beş derece | QWK 0,901/0,967/0,944 |
| Papadopoulos [7] | Kaggle/Messidor-2; IDRiD n=81 | Çoklu örnek ve dikkat | AUC 0,961/0,976; AUPRC 0,869 |
| Ting [8] | Birincil doğrulama n=71.896 görüntü | Derin öğrenme; sevk edilebilir DR | AUC 0,936 |
| Voets [9] | Kaggle/Messidor-2; n kaynak özetinde verilmemiş | Halka açık veriyle yeniden üretim | AUC 0,951/0,853 |
| Zhou [10] | Ön eğitim n=1,6 milyon görüntü | Retinal temel model | Tek birleşik DR ölçütü verilmemiş |
| Ruamviboonsuk [11] | n=7.651 analiz edilen kişi | Prospektif tarama | Doğruluk %94,700; duyarlılık %91,400 |

Tablo 1'de sayısal AUC değerlerinin en yükseği Gulshan'ın EyePACS-1 sonucunda 0,991, en düşüğü Voets'in Messidor-2 sonucunda 0,853'tür; aradaki fark 0,138'dir. Bu aralık ortak testte model sıralaması değildir. QWK raporlanan Chilukoti çalışmasında en yüksek değer APTOS'ta 0,967, en düşük EyePACS'ta 0,901 ve fark 0,066'dır. Veri, görev ve ölçüt değiştiği için AUC, QWK ve klinik duyarlılık değerleri tek bir ortak başarı yüzdesine dönüştürülmemiştir.