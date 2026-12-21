SORUNLAR:

#

	

Cümle (ilk 12 kelime)

	

Durum

	

Kanıt

	

Önerilen düzeltme




2

	

Veri hazırlama aşaması EyePACS biçimli dosya adlarından hasta kimliğini çıkarır; önce %15

	

DOĞRULANAMAZ (kod)

	

sizinti_analizi.hasta_kimligi_kurali, sizinti_analizi.yeni_bolme

	

Hasta kimliği çıkarma kuralı ve gerçekleşen bölüm dağılımı ölçümlerde bulunmaktadır. Ancak bölme işleminin sırası ve 0,15/0,85 parametresinin kullanımı kod üzerinden doğrulanmalıdır.




4

	

B3 rastgelelik tohumu 42 ve 123 iç testlerinde QWK sırasıyla 0,798 ve

	

YANLIŞ

	

ic_test_B3-T123.qwk = 0.8055

	

Standart üç ondalık yuvarlamayla 0,805 yerine 0,806 yazılmalıdır. Alternatif olarak 0,805 değerini içeren tek:b3s123 ölçümünün kullanıldığı açıkça belirtilmelidir.




5

	

Beş modelin TTA olasılıklarını ortalayan toplulukta test, APTOS ve Messidor-2 QWK değerleri

	

DOĞRULANAMAZ (kod)

	

topluluk+TTA, topluluk+TTA+esik

	

Altı QWK değeri de doğrudur. Ancak olasılıkların ortalanması ve eşiklerin yalnızca doğrulama bölümünde öğrenilmesi kod üzerinden doğrulanmalıdır.




6

	

Messidor-2'de sevk edilebilir DR derece ≥ 2 olarak tanımlandığında beş modelli TTA

	

DOĞRULANAMAZ (kod)

	

topluluk_Messidor_dosyasi → topluluk+TTA → messidor.referable_roc_auc = 0.9499

	

0,950 değeri doğrudur. Ancak sevk edilebilir DR için derece ≥ 2 koşulunun hesaplamada kullanıldığı ölçümlerde açıkça belirtilmemektedir. İlgili metrik hesaplama kodu doğrulanmalıdır.

ÖZET: Denetlenen cümle sayısı: 6. Sorunlu cümle sayısı: 4 (1 sayısal yuvarlama uyuşmazlığı, 3 kod doğrulaması gerektiren yöntem iddiası). Başlık uyumsuzluğu: 0. Yazar yorumu: 0. Formül tutarsızlığı: 0. Anahtar kelimeler içerikle uyumludur. Numaralı kaynak atfı bulunmamaktadır. Kod paylaşılmadığından yöntem uygulamaları bağımsız olarak doğrulanamamıştır.
