SORUNLAR:

#

	

Cümle (ilk 12 kelime)

	

Durum

	

Kanıt (kaynaktan ≤20 kelime veya ölçüm anahtarı)

	

Önerilen düzeltme




1

	

Otomatik fundus analizi, orta ve üzeri diyabetik retinopatiyi “sevk edilebilir DR” olarak

	

YANLIŞ

	

[1]: “moderate and worse diabetic retinopathy, referable diabetic macular edema, or both”

	

Kaynak [1]'deki sevk edilebilir DR tanımına sevk gerektiren diyabetik maküla ödemini de ekleyin. Mevcut tanım eksiktir.




4

	

Abràmoff ve arkadaşlarının birinci basamakta yürüttüğü 900 katılımcılı pivotal çalışmada analiz edilebilen

	

YANLIŞ

	

[2]: “analyzable fraction of 92%”; “imageability rate of 96.1%”

	

Görüntülenebilirlik oranını 819 analiz edilebilir katılımcıya bağlamayın. Duyarlılık ve özgüllük ile görüntülenebilirlik oranını ayrı ifade edin. Sayısal değerler doğrudur.




6

	

Model seçme ölçütü, sınıflar arasındaki ordinal uzaklığı hesaba katan karesel ağırlıklı kappadır

	

DOĞRULANAMAZ (kod)

	

ic_test_B0-T42.qwk, macro_f1, grade_mae, referable_roc_auc, brier, ece

	

Altı ölçütün hesaplandığı ölçüm kayıtlarıyla desteklenmektedir. Ancak QWK'nin model seçme ölçütü olarak kullanıldığı ve Brier skorunun çok sınıflı hesaplama biçimi ilgili kod üzerinden doğrulanmalıdır.




7

	

Hasta bazlı veri bölme, dış veri değerlendirmesi, çoklu rastgelelik tohumu eğitimi, topluluk

	

DOĞRULANAMAZ (kod)

	

sizinti_analizi.yeni_bolme, topluluk_APTOS_dosyasi, topluluk_Messidor_dosyasi, esikler

	

Ölçümler hasta bazlı bölmeyi, dış değerlendirmeyi, farklı tohum varyantlarını, topluluk, TTA ve eşik sonuçlarını desteklemektedir. Eşiklerin yalnızca doğrulama verisinde öğrenildiği, ONNX dışa aktarma ve işlemlerin ayrı betiklerde uygulandığı kod olmadan doğrulanamaz.

ÖZET: Denetlenen cümle sayısı: 7, sorunlu cümle sayısı: 4 (2 YANLIŞ, 2 DOĞRULANAMAZ (kod)). Sayısal değer uyuşmazlığı: 0. Başlık uyumsuzluğu: 0. Yazar yorumu: 0. Formül bulunmamaktadır.
