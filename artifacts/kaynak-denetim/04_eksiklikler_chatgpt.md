SORUNLAR:

#

	

Cümle (ilk 12 kelime)

	

Durum

	

Kanıt (kaynaktan ≤20 kelime veya ölçüm anahtarı)

	

Önerilen düzeltme




1

	

DeepDRiD veri kümesi 500 hastadan 2.000 standart DR görüntüsü ile 128 hastadan

	

ALINTIDA YOK

	

[12] Hasta ve görüntü sayıları doğrulanıyor; rastgele bölmenin hasta bağımsızlığına etkisi açıklanmıyor.

	

Sayısal bilgileri koru. Hasta düzeyinde bağımsızlık hakkındaki çıkarımı ayrı cümlede, yöntemsel gerekçe olarak belirt.




2

	

Bu projede incelenen Kaggle hazır bölmesinde testteki 3.374 hastanın 2.822'si eğitim bölümünde

	

DOĞRULANAMAZ (kod)

	

sizinti_analizi.test, sizinti_analizi.test_hasta_trainde_de: Tüm sayılar doğru; _aug_ tespit kuralı verilmemiş.

	

Sayıları koru; artırılmış görüntülerin dosya adından belirlenme yöntemini kod üzerinden doğrula.




3

	

Bu nedenle yeniden oluşturulan deney bölmesi hasta kimliğini grup değişkeni olarak kullanır.

	

DOĞRULANAMAZ (kod)

	

sizinti_analizi.yeni_bolme: Üç bölme arasındaki hasta örtüşmeleri sıfır; bölme algoritması verilmemiş.

	

Hasta kimliğinin grup değişkeni olarak kullanıldığını kodla doğrula veya yalnızca hasta örtüşmesinin bulunmadığını belirt.




4

	

Etiket kaynağı ve uzlaşı süreci bu nedenle model ölçütünden ayrı bir

	

YORUM / ALINTIDA YOK

	

[13] “Adjudication reduces the errors in DR grading.”

	

Kaynağın doğrudan sonucunu kullan: “Uzman uzlaşısı, DR derecelendirmesindeki hataları azaltmaktadır [13].”




5

	

Aynı analiz, bitişik non-proliferatif derecelerin ayrımında ölçütlerin sınıflar arasında farklılaştığını göstermektedir [14].

	

ALINTIDA YOK

	

[14] “the pooled sensitivities of DL-based models varied significantly across severity levels”

	

“Aynı analizde birleştirilmiş duyarlılık değerlerinin DR dereceleri arasında farklılaştığı bildirilmiştir [14].” Komşu sınıfların birbirleriyle karıştırıldığı alıntıdan doğrulanamıyor.




6

	

Bu çalışmada eğitim frekanslarından ters oranlı sınıf ağırlıkları hesaplanır ve değerlendirmede sınıf

	

DOĞRULANAMAZ (kod)

	

ic_test_B0-T42.qwk, ic_test_B0-T42.macro_f1, per_class.csv.support; sınıf ağırlıkları verilmemiş.

	

Ters frekanslı sınıf ağırlığı hesaplamasını eğitim kodundan doğrula. Ölçütlerin raporlanmasına ilişkin kısmı koru.




7

	

Doğruluk, 0→1 hatasıyla 0→4 hatasını aynı sayıda yanlış olarak değerlendirir; QWK ise

	

ALINTIDA YOK

	

[13] QWK adı geçiyor ancak karesel ağırlık formülü açıklanmıyor.

	

Matematiksel olarak tutarlı olan bu açıklamaya doğruluk ve QWK tanımlarını içeren uygun kaynak ekle.




8

	

ROC-AUC çalışma noktasından bağımsız sıralama ölçütüdür; duyarlılık ve özgüllük ise seçilen eşiğe

	

ALINTIDA YOK

	

[1] “The algorithm was evaluated at 2 operating points selected from the development set”

	

Duyarlılık ve özgüllüğün eşik bağımlılığı destekleniyor. ROC-AUC'nin sıralama ölçütü olduğu tanımı için doğrudan kaynak göster.




9

	

Voets yeniden üretimindeki AUC düşüşü, farklı EyePACS dağıtımı, tek etiket ve farklı

	

ALINTIDA YOK

	

[9] Sunulan alıntı yalnızca bibliyografik bilgiler, yazar bilgileri ve lisans açıklamalarını içeriyor.

	

AUC düşüşünü ve veri kümeleriyle etiketleme farklılıklarını açıklayan sonuç veya tartışma bölümünden alıntı sağla.




10

	

Bu çalışmada dış veri olarak APTOS ve Messidor-2 kullanılmış, iki veri kümesine

	

DOĞRULANAMAZ (kod)

	

APTOS_uyumlu_B0-T42, topluluk_APTOS_dosyasi, topluluk_Messidor_dosyasi

	

İki dış veri kümesinin kullanıldığı doğrulanıyor. Ön işleme uyumluluğunu her iki veri kümesinin değerlendirme kodundan doğrula.




11

	

Grad-CAM, hedef sınıfın son evrişim katmanına akan gradyanlarını kanal ağırlıklarına dönüştürerek kaba

	

ALINTIDA YOK

	

[15] “uses the gradients of any target concept, flowing into the final convolutional layer to produce a coarse localization map”

	

Kanal ağırlıklarının hesaplanmasını açıklayan yöntem bölümünü kaynak olarak göster. Ayrıca “mimariyi yeniden eğitmeyi” yerine “modelin yeniden eğitilmesini veya mimarisinin değiştirilmesini” kullan.




12

	

DeepDRiD yarışmasında DR derecelendirme QWK'si 0,82–0,93, görüntü kalitesi doğruluğu 0,65–0,70 aralığında bildirilmiş

	

ALINTIDA YOK

	

[12] “The weighted kappa for DR grading ranged from 0.93 to 0.82”

	

Sayısal aralıkları koru. Alıntıda ağırlığın karesel olduğu açıkça belirtilmediğinden QWK yerine “ağırlıklı kappa” yaz veya ölçüt tanımını doğrula.




13

	

Bu projenin Grad-CAM modülü bulunmaktadır, ancak bağımsız bir görüntü kalitesi modeli yoktur.

	

DOĞRULANAMAZ (kod)

	

ÖLÇÜMLER'de Grad-CAM modülü veya görüntü kalitesi modelinin varlığına ilişkin kayıt bulunmuyor.

	

Proje dosyalarından Grad-CAM modülünün varlığını ve bağımsız kalite modelinin bulunmadığını doğrula.

ÖZET: Denetlenen cümle sayısı: 18; sorunlu cümle sayısı: 13; sorun bulunmayan cümle sayısı: 5. Başlık uyumsuzluğu veya açık sayısal yanlışlık tespit edilmemiştir. Açık formül bulunmamaktadır. Denetim yalnızca sunulan kaynak alıntıları ve ölçümlerle sınırlıdır; kod incelemesi yapılmamıştır.
