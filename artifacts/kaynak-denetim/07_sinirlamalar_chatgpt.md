SORUNLAR:

#

	

Cümle (ilk 12 kelime)

	

Durum

	

Kanıt

	

Önerilen düzeltme




1

	

Birinci sınırlama, kullanılan eğitim etiketlerinin bu çalışma içinde çoklu uzman uzlaşısıyla yeniden

	

YANLIŞ

	

[13]: “Relative to the reference standard, the kappa for individual retinal specialists”

	

0,82–0,91 QWK aralığı uzmanların kendi aralarındaki değil, retina uzmanlarının referans standartla olan uyumunu göstermektedir. İfade buna göre düzeltilmeli. 193 uyuşmazlık sayısı doğrudur.




2

	

Birinci sınırlama, kullanılan eğitim etiketlerinin bu çalışma içinde çoklu uzman uzlaşısıyla yeniden

	

ALINTIDA YOK

	

Ölçümlerde eğitim etiketlerinin yeniden derecelendirilmesine ilişkin kayıt yok.

	

Çoklu uzman uzlaşısıyla yeniden derecelendirme yapılmadığı çalışma kayıtlarıyla doğrulanmalı.




3

	

İkinci sınırlama, iç test manifestinde _aug_ ekli görüntülerin bulunmasıdır; hasta ayrıklığı sağlansa

	

DOĞRULANAMAZ (kod)

	

sizinti_analizi.test.aug_kopya, sizinti_analizi.yeni_bolme

	

3365 artırılmış görüntü hazır test bölmesine aittir. Yeni test manifestindeki _aug_ ekli görüntülerin varlığı ayrıca doğrulanmalı. Hasta ayrıklığı ölçümlerle desteklenmektedir.




4

	

Üçüncü sınırlama, APTOS ham sonucunda QWK'nin −0,1745, uyumlu sonucunda 0,8367 olması ve

	

YANLIŞ

	

APTOS_ham_B0-T42.qwk, APTOS_uyumlu_B0-T42.qwk

	

Verilen değerlerin farkı 0,8367 − (−0,1745) = 1,0112'dir. 1,0111 yerine 1,0112 yazılmalı veya yuvarlanmamış ölçümlerle fark doğrulanmalı.




5

	

Dördüncü sınırlama, Hafif sınıfının uyumlu APTOS karışıklık matrisinde hiçbir örnekte tahmin edilmemesi

	

YANLIŞ

	

APTOS_uyumlu_B0-T42_karisiklik: Hafif tahmin sütunu: 1, 0, 0, 0, 0.

	

“Hafif sınıfına ait hiçbir örneğin doğru tahmin edilmemesi” şeklinde düzeltilmeli. Hastalık Yok sınıfından bir görüntü Hafif olarak tahmin edilmiştir. 370, 219 ve 83 sayıları doğrudur.




6

	

Beşinci sınırlama, eşiklerin yalnız doğrulama QWK'sini eniyilemesi; beş modelli TTA topluluğunda eşik

	

DOĞRULANAMAZ (kod)

	

topluluk_APTOS_dosyasi: topluluk+TTA, topluluk+TTA+esik

	

Eşik eniyilemesinin amaç fonksiyonunun yalnızca doğrulama QWK'si olduğu koddan doğrulanmalı. Dört performans değeri de ölçümlerle birebir uyumludur.




7

	

Altıncı sınırlama, Grad-CAM modülü bulunmasına karşın nicel lezyon yerelleştirme doğrulaması ve bağımsız

	

DOĞRULANAMAZ (kod)

	

Ölçümlerde Grad-CAM ve görüntü kalitesi değerlendirmesine ilişkin kayıt yok.

	

Grad-CAM modülünün varlığı koddan, belirtilen doğrulamaların yapılmadığı deney kayıtlarından doğrulanmalı.




8

	

Yedinci sınırlama, bootstrap biriminin dosya adından çıkarılan hasta kimliğine bağlı olması; kimliği

	

DOĞRULANAMAZ (kod)

	

sizinti_analizi.hasta_kimligi_kurali, ic_test_B0-T42_bootstrapGA

	

Bootstrap örnekleme biriminin hasta kimliği olduğu ve kimlik bulunamadığında dosya gövdesinin kullanıldığı koddan doğrulanmalı.




9

	

Sekizinci sınırlama, sonuçların retrospektif veri kümelerine dayanması ve birinci basamak iş akışında

	

ALINTIDA YOK

	

[11]: “We did a prospective interventional cohort study”

	

Kaynak [11] hakkındaki prospektif, gerçek zamanlı ve çok merkezli değerlendirme iddiası doğrudur. Ancak mevcut çalışmanın prospektif sevk sonucu üretmediği çalışma kayıtlarından doğrulanmalı.




10

	

Dokuzuncu sınırlama, ONNX eşdeğerliğinin rastgele tek bir tensörde sayısal yakınlıkla doğrulanması; cihaz,

	

DOĞRULANAMAZ (kod)

	

Ölçümlerde ONNX eşdeğerlik testi ve uçtan uca performans kayıtları yok.

	

Tek rastgele tensör kullanıldığı test kodundan doğrulanmalı. Cihazlar, işletim sistemleri ve uygulama sürümleri arasında performans çalışması yapılmadığı deney kayıtlarıyla desteklenmeli.




11

	

6. Sınırlamalar ve Gelecek Çalışmalar

	

BAŞLIK UYUMSUZ

	

Bölümde dokuz sınırlama bulunmasına rağmen gelecek çalışma önerisi bulunmamaktadır.

	

Başlık “6. Sınırlamalar” olarak değiştirilmeli veya gelecek çalışmalara ilişkin ayrı bir paragraf eklenmeli.

ÖZET: Denetlenen cümle sayısı: 9. Sorunlu cümle sayısı: 9. Toplam bulgu: 11 (3 YANLIŞ, 2 ALINTIDA YOK, 5 DOĞRULANAMAZ (kod), 1 BAŞLIK UYUMSUZ, 0 YORUM). Kod ve deney kayıtları sunulmadığından ilgili yöntem iddiaları doğrulanamamıştır.
