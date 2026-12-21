SORUNLAR:

#

	

Cümle (ilk 12 kelime)

	

Durum

	

Kanıt

	

Önerilen düzeltme




1

	

Deneyler aynı hasta düzeyinde ayrılmış iç bölme üzerinde yürütüldü.

	

DOĞRULANAMAZ (kod)

	

sizinti_analizi.yeni_bolme hasta ayrıklığını doğruluyor; bütün modellerin aynı bölmeyi kullandığını doğrulamıyor.

	

Model eğitimlerinde kullanılan bölme kayıtlarıyla doğrula.




2

	

B0-T42, B0-T123 ve B0-T456 aynı mimarinin farklı rastgelelik tohumlarını; B3-T42 ve

	

DOĞRULANAMAZ (kod)

	

Model adları mevcut; eğitim yapılandırmaları ve kayıp fonksiyonları yok.

	

Tohum ve kayıp fonksiyonu bilgilerini eğitim yapılandırmalarıyla doğrula.




3

	

Model seçimi ve derece eşiklerinin öğrenilmesi doğrulama verisinde yapıldı.

	

DOĞRULANAMAZ (kod)

	

topluluk_APTOS_dosyasi.esikler, val

	

Model ve eşik seçiminde kullanılan kodu doğrula.




4

	

Dış veri etiketleri, model kontrol noktası ya da eşik seçmek için

	

DOĞRULANAMAZ (kod)

	

Ölçümlerde seçim sürecinin kayıtları yok.

	

Dış etiketlerin seçim sürecine katılmadığını kod üzerinden doğrula.




5

	

Tek model değerlendirme çıktılarıyla topluluk analizinde yeniden hesaplanan tek model çıktıları ayrı

	

DOĞRULANAMAZ (kod)

	

Bağımsız model ve topluluk ölçümleri mevcut; çalıştırma kayıtları yok.

	

Ayrı çalıştırma kayıtlarını göster.




6

	

Aynı sayıyı farklı kaynaklardan seçerek daha yüksek sonuç elde etme yoluna

	

YORUM

	

Sonuç seçiminin amacı ölçümlerden belirlenemez.

	

Cümleyi kaldır; kullanılan ölçüm kayıtlarını belirtmekle yetin.




7

	

Tablolarda görülen yuvarlama, hesaplama tamamlandıktan sonra üç ondalıkla uygulandı; farklar kaynak

	

YANLIŞ

	

APTOS_ham_B0-T42.qwk, ic_test_B3-T123.qwk, topluluk_APTOS_dosyasi

	

Tam yarım değerlerde kullanılan yuvarlama kuralını açıkla ve bütün tablolarda tutarlı uygula.




8

	

Yeniden bölme bu nedenle dosya sayısına göre rastgele örnek seçmek yerine

	

DOĞRULANAMAZ (kod)

	

sizinti_analizi.yeni_bolme

	

Hasta gruplarına göre bölme algoritmasını koddan doğrula.




9

	

B0-T42 bağımsız değerlendirmesinde QWK 0,777 ve hasta düzeyinde bootstrap yüzde 95

	

DOĞRULANAMAZ (kod)

	

ic_test_B0-T42_bootstrapGA

	

Sayılar doğru; bootstrap örnekleme birimini ve %95 güven düzeyini koddan doğrula.




10

	

Tablo 4, toplu değerlerin hangi sınıf örüntülerini örttüğünü göstermek için sınıf

	

YORUM

	

per_class.csv

	

“Tablo 4, sınıf bazında değerlendirme ölçütlerini verir.”




11

	

Sınıf desteklerinin 971–1.000 arasında olması, bu örüntünün yalnız büyük bir test

	

YORUM

	

per_class.csv.support

	

Yalnız sınıf desteklerinin 971–1.000 arasında değiştiğini belirt.




12

	

Karışıklık matrisi Şekil 1'de, sevk ROC eğrisi Şekil 2'de ve güvenilirlik

	

ALINTIDA YOK

	

Şekillerin dosya yolları mevcut; görseller sunulmamış.

	

Şekil içeriklerini doğrula.




13

	

Modelin etiket uzayı değişmemiştir.

	

DOĞRULANAMAZ (kod)

	

APTOS_ham_B0-T42, APTOS_uyumlu_B0-T42

	

Her iki değerlendirmedeki sınıf eşlemelerini doğrula.




14

	

Karşılaştırmanın değişkeni, renk ve kontrast biçiminin eğitime uyarlanmasıdır.

	

DOĞRULANAMAZ (kod)

	

Ön işleme yapılandırmaları sunulmamış.

	

Diğer deney değişkenlerinin sabit tutulduğunu doğrula.




15

	

Tablo 5'te en yüksek QWK uyumlu girdide 0,837, en düşük ham

	

YANLIŞ

	

APTOS_ham_B0-T42.qwk = -0.1745; tabloda −0,174, metinde −0,175

	

Tablo ve metinde aynı yuvarlama kuralını kullan. Kaynak değerlerden hesaplanan 1,011 farkı doğrudur.




16

	

Bu farklar ön işlemenin değerlendirme sonucunu değiştirdiğini gösterir; bütün sınıfların aynı

	

YORUM

	

APTOS_ham_B0-T42, APTOS_uyumlu_B0-T42

	

“Ham ve uyumlu girdi değerlendirmelerinde farklı ölçüt değerleri elde edilmiştir.”




17

	

Ön işleme karşılaştırması Şekil 4'te, uyumlu APTOS matrisi Şekil 5'te gösterilmiştir.

	

ALINTIDA YOK

	

Şekillerin içerikleri sunulmamış.

	

Şekil 4 ve 5'i doğrula.




18

	

Aynı veri bölmesi üzerinde ayrı başlangıçlar kullanıldığı için tohumlar farklı test

	

DOĞRULANAMAZ (kod)

	

ic_test_B0-T42, ic_test_B0-T123, ic_test_B0-T456

	

Bölme ve rastgelelik tohumu yapılandırmalarını doğrula.




19

	

Değişim, eğitimdeki rastgelelik ve seçilen kontrol noktasının etkisini içerir.

	

YORUM

	

Tohum bazlı sonuçlar mevcut; etkileri ayrıştıran deney yok.

	

“Tekrarlar arasında ölçüt değerleri farklılaşmıştır.”




20

	

Tohum karşılaştırması Şekil 6'da aynı iki veri ortamı için gösterilmiştir.

	

ALINTIDA YOK

	

Şekil 6'nın içeriği sunulmamış.

	

Görseli doğrula.




21

	

B3 koşulunda giriş çözünürlüğü ve mimari yanında dropout, öğrenme oranı, mini

	

DOĞRULANAMAZ (kod)

	

B0 ve B3 eğitim parametreleri ölçümlerde yok.

	

Eğitim yapılandırmalarını karşılaştırarak doğrula.




22

	

Bu karşılaştırma yalnız ağ büyüklüğünün tek değişken olduğu bir ablasyon değildir.

	

DOĞRULANAMAZ (kod)

	

Değiştirilen eğitim parametreleri sunulmamış.

	

Birden fazla deney değişkeninin değiştiğini yapılandırmalarla doğrula.




23

	

Tablo 7'de en yüksek QWK B3-T123 için 0,805, en düşük B3-T42

	

YANLIŞ

	

ic_test_B3-T123.qwk = 0.8055; ic_test_B3-T42.qwk = 0.7977; fark 0,0078

	

Standart ondalık yuvarlamayla QWK 0,806, fark 0,008 olmalıdır. Tablo 7'yi de güncelle.




24

	

Eğitim geçmişleri sırasıyla yedi ve sekiz eğitim dönemi kaydeder.

	

ALINTIDA YOK

	

Eğitim geçmişleri ölçümlerde bulunmuyor.

	

Eğitim geçmişlerini ekle veya cümleyi kaldır.




25

	

Bu sayılar yapılandırılmış 20 dönem üst sınırına ulaşıldığını göstermez; erken durdurmayla

	

DOĞRULANAMAZ (kod)

	

Dönem üst sınırı, erken durdurma ayarları ve eğitim geçmişleri yok.

	

Eğitim yapılandırmasını ve durdurma nedenini doğrula.




26

	

B0×3, B3×2 ve Tümü×5 üyelerin özgün ve yatay çevrilmiş olasılıklarını eşit

	

DOĞRULANAMAZ (kod)

	

topluluk_APTOS_dosyasi

	

Yatay çevirme ve eşit ağırlıklı birleştirme işlemlerini koddan doğrula.




27

	

+eşik satırları aynı olasılıkları doğrulamada öğrenilen derece eşikleriyle karara dönüştürür; yeni

	

DOĞRULANAMAZ (kod)

	

topluluk_APTOS_dosyasi.esikler

	

Eşik optimizasyonu ve yeniden eğitim yapılmadığı iddiasını koddan doğrula.




28

	

Tablo 8'de en yüksek QWK Tümü×5+eşik için 0,841, en düşük B3×2

	

YANLIŞ

	

tumu5+esik.test.qwk = 0.8412; B3x2.test.qwk = 0.8134

	

Cümledeki fark doğru; ancak Tablo 8'de B0×3 QWK 0,8135 standart yuvarlamayla 0,814, makro-F1 0,6275 ise 0,628 olmalıdır. Makro-F1 hücresini düzelt.




29

	

Tümü×5'e eşik uygulanması QWK'yi kaynak değerlerle 0,022 artırırken makro-F1'i 0,127 ve

	

YANLIŞ

	

tumu5.test.qwk = 0.8201; tumu5+esik.test.qwk = 0.8412

	

QWK artışı 0,0211, üç ondalıkla 0,021'dir. Diğer farklar doğrudur.




30

	

AUC 0,932 düzeyinde aynı kalır.

	

YANLIŞ

	

Her iki varyant için test.referable_roc_auc = 0.9315; Tablo 8'de 0,931

	

Metin ve Tablo 8'i tutarlı hâle getir. Standart ondalık yuvarlamayla 0,932 kullan.




31

	

Böylece QWK için öğrenilen kararın bütün ölçütlerde eş yönlü bir değişim

	

YORUM

	

tumu5.test, tumu5+esik.test

	

Önceki cümlede sayısal değişimler zaten verildiğinden kaldırılabilir.




32

	

ECE sütunu aynı olasılıkların güvenini ölçer.

	

YANLIŞ

	

ece ölçüm anahtarı

	

“ECE, tahmin güveni ile gözlenen doğruluk arasındaki kalibrasyon farkını ölçer.”




33

	

Derece eşikleri olasılık vektörünü değiştirmediğinden eşikli ve eşiksiz satırlarda aynı ECE

	

DOĞRULANAMAZ (kod)

	

Eşikli ve eşiksiz varyantların ece değerleri eşit.

	

ECE'nin eşik öncesi olasılıklardan hesaplandığını koddan doğrula.




34

	

Model içi topluluklar ve farklı mimarili topluluk aynı ağırlıklandırma kuralıyla kurulmuştur;

	

DOĞRULANAMAZ (kod)

	

Üye ağırlıkları ölçümlerde yok.

	

Topluluk birleştirme kodunu doğrula.




35

	

Aynı doğrulama eşiklerinin dış veriye aktarılması, dış etiketlerle yeniden eşik ayarı

	

DOĞRULANAMAZ (kod)

	

topluluk_APTOS_dosyasi.esikler

	

Eşiklerin dış veri etiketleri kullanılmadan öğrenildiğini doğrula.




36

	

İç testte QWK artışı sağlayan aynı karar kuralının APTOS'ta azalma üretmesi,

	

YORUM

	

tumu5.test.qwk, tumu5.aptos.qwk ve eşikli karşılıkları

	

“Aynı karar kuralı iç testte QWK'yi artırırken APTOS'ta azaltmıştır.” Nedensel dağılım yorumunu sınırla.




37

	

Bu sonuç dış veri üzerinde yeni bir eşik araması yapılarak düzeltilmiş

	

DOĞRULANAMAZ (kod)

	

Eşik arama geçmişi sunulmamış.

	

Dış veri üzerinde eşik araması yapılmadığını koddan doğrula.




38

	

Messidor-2 değerlendirmesi 1.744 derecelendirilebilir görüntü içerir.

	

ALINTIDA YOK

	

messidor_dagilim toplam 1.744 görüntüyü doğruluyor; derecelendirilebilirlik kontrolü yok.

	

“Messidor-2 değerlendirmesi 1.744 görüntü içerir.”




39

	

Renk uyumunda yeşil kanal, eşik 10 ile retina alanı kırpma, 512

	

DOĞRULANAMAZ (kod)

	

Ön işleme parametreleri ölçümlerde yok.

	

Yeşil kanal, eşik 10, 512 × 512 çözünürlük ve CLAHE işlemlerini koddan doğrula.




40

	

Sonuçlar Tablo 10'da verilmiştir; eşikler iç doğrulamada öğrenilen değerleri korur.

	

DOĞRULANAMAZ (kod)

	

APTOS ve Messidor topluluk dosyalarındaki esikler eşit.

	

Eşiklerin iç doğrulamada öğrenildiğini koddan doğrula.




41

	

Tablo 10. Toplulukların dış doğrulaması; Messidor-2; n=1.744

	

YANLIŞ

	

B0x3.messidor.macro_f1 = 0.4825; B3x2+esik.messidor.macro_f1 = 0.4705

	

Standart ondalık yuvarlamayla ilgili makro-F1 hücrelerini sırasıyla 0,483 ve 0,471 olarak yaz veya alternatif yuvarlama kuralını açıkla.




42

	

Sevk AUC'nin hesaplanmasında yine derece en az iki pozitif kabul edilir.

	

DOĞRULANAMAZ (kod)

	

referable_roc_auc mevcut; ikili etiket oluşturma kuralı yok.

	

DR derecesi ≥2 olan örneklerin pozitif kabul edildiğini koddan doğrula.




43

	

Maküla ödemi için ayrı çıktı olmadığı için literatürde DR veya ödem

	

DOĞRULANAMAZ (kod)

	

Model çıktı tanımı sunulmamış; [1] birleşik sevk hedefini doğruluyor.

	

Modelin çıktı uzayını doğrula.




44

	

Bu farklar aynı görüntülerde eşleştirilmiş karşılaştırmalar değildir.

	

DOĞRULANAMAZ (kod)

	

Veri kümesi büyüklükleri mevcut; görüntü kimliği eşleştirmeleri yok.

	

Görüntü düzeyinde eşleştirilmiş deney yapılmadığını değerlendirme protokolüyle doğrula.




45

	

Mevcut 1.744 görüntülü alt küme, Gulshan'ın 1.748 görüntülü değerlendirmesiyle aynı büyüklükte

	

YANLIŞ

	

[1] “1748 images”; “1745 fully gradable images”

	

Toplam görüntü sayısı ile tamamen derecelendirilebilir görüntü sayısını ayır. Gulshan'da toplam 1.748, tamamen derecelendirilebilir 1.745 görüntü vardır.




46

	

Chilukoti ve arkadaşlarının Messidor QWK'si 0,944'tür [6].

	

YANLIŞ

	

[6] “Messidor-2 0.944” — Tablo 7

	

“Chilukoti ve arkadaşlarının Messidor-2 QWK'si 0,944'tür [6].” Sayı doğru; veri kümesi adı düzeltilmeli.




47

	

Ancak Messidor ile Messidor-2 adları, veri sürümü ve bölme protokolü açıklanmadan

	

YANLIŞ

	

[6] Tablo 6: “Messidor2”; Tablo 7: “Messidor-2”

	

Her iki çalışmanın Messidor-2 kullandığını, ancak değerlendirme protokollerinin eşdeğerliğinin doğrulanmadığını belirt.




48

	

Tablo 1 bu karşılaştırmalarda görev ve ölçüt ayrımını korur.

	

ALINTIDA YOK

	

Tablo 1 sunulmamış.

	

Tablo 1'in içeriğini doğrula.




49

	

Mevcut deneyler ortak bir iç bölme, iki dış veri ortamı ve

	

DOĞRULANAMAZ (kod)

	

İki dış veri ortamı doğrulanıyor; ortak bölmenin bütün modellerde kullanımı doğrulanamıyor.

	

Bölme ve karar mekanizması kayıtlarını doğrula.




50

	

Bulguların kapsamı bu retrospektif görüntülerle sınırlıdır.

	

ALINTIDA YOK

	

Ölçümlerde veri toplama tasarımına ilişkin kayıt yok.

	

Veri kümelerinin retrospektif niteliğini kaynaklandır.




51

	

Bu boyutlar Abràmoff ve Ruamviboonsuk çalışmalarında farklı tasarımlar altında değerlendirilmiştir [2],

	

ALINTIDA YOK

	

[11] “regional retina specialists over-read each image”; [2] alıntısında ilgili klinik değerlendirme ayrıntıları eksik.

	

[11] ile desteklenen prospektif değerlendirme, hasta sevki, derecelendirilemeyen görüntüler ve üst okumayı ayrı belirt. [2] için ilgili yöntem ve sonuç alıntılarını ekle.




52

	

Böylece literatür karşılaştırması yalnız sayıları yan yana vermekle kalmaz, hangi iddianın

	

YORUM

	

Yazarın kendi sunumuna ilişkin değerlendirmesi.

	

Cümleyi kaldır.

ÖZET:

Denetlenen cümle sayısı: 96 (tablo hücreleri ayrıca denetlenmiştir).

Sorunlu cümle sayısı: 50.

Toplam sorun kaydı: 52 (tablo bulguları dâhil).

Başlık uyumsuzluğu: 0.

Açık formül hatası: 0.

Denetim sınırlılığı: Eğitim kodları, yapılandırmalar, eğitim geçmişleri ve şekiller sunulmadığından bunlara bağlı iddialar bağımsız olarak doğrulanamamıştır.

Yuvarlama değerlendirmesinde standart ondalık yuvarlama esas alınmıştır. Tam yarım değerlerde farklı yuvarlama kuralları uygulanabilse de tablo ve metin arasındaki tutarsızlıkların giderilmesi gerekir.
