SORUNLAR:

#

	

Cümle (ilk 12 kelime)

	

Durum

	

Kanıt

	

Önerilen düzeltme




1

	

EfficientNet-B3 rastgelelik tohumu 42 ve 123 iç testlerinde QWK 0,798 ve 0,805

	

YANLIŞ

	

ic_test_B3-T123.qwk: 0,8055 → 0,806. Topluluk dosyasındaki tek:b3s123.test.qwk ise 0,8050.

	

Bağımsız iç test sonuçları esas alınıyorsa 0,805 yerine 0,806 yazılmalı. Farklı değerlendirme kayıtları karıştırılmamalı.




2

	

Doğrulamada öğrenilen ordinal eşikler QWK değerlerini aynı sırayla 0,841, 0,856 ve 0,740

	

DOĞRULANAMAZ (kod)

	

topluluk+TTA+esik.esikler: 0,725; 1,5; 2,1; 3,0. QWK değerleri doğru; eşiklerin doğrulama kümesinde öğrenildiği belgelenmemiş.

	

Eşik optimizasyonunun yalnızca doğrulama kümesinde gerçekleştirildiği kodla doğrulanmalı.




3

	

Sistem; sabit ön işleme meta verisi, opset 17 ONNX modeli ve CPU

	

DOĞRULANAMAZ (kod)

	

Ölçümlerde ön işleme meta verisi, ONNX opset sürümü ve CPU ONNX Runtime doğrulamasına ilişkin kayıt bulunmuyor.

	

Model dışa aktarma kodu, ONNX meta verileri ve CPU doğrulama çıktıları incelenmeli; doğrulanamazsa cümle çıkarılmalı.

ÖZET: Denetlenen cümle sayısı: 5. Sorunlu cümle sayısı: 3 (1 sayısal tutarsızlık, 2 kod doğrulaması gerektiren iddia). Başlık uyumsuzluğu ve öznel yazar yorumu bulunmamaktadır. Formül bulunmamaktadır.
