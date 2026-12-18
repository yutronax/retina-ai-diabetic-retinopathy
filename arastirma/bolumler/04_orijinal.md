## 3. Mevcut Yöntemlerin Eksiklikleri

### 3.1. Hasta düzeyinde bölme yapılmaması

EyePACS ve benzeri veri kümelerinde aynı hastanın sağ ve sol gözü bulunabilir. Görüntü düzeyinde rastgele bölme, bu iki görüntünün farklı veri bölümlerine atanmasına yol açabilir. Hasta özgü anatomik ve görüntüleme özellikleri nedeniyle bu durum test performansını yapay biçimde yükseltebilir. Bu nedenle eğitim, doğrulama ve test bölümleri hasta kimliği bakımından ayrık olmalıdır.

Hasta kimliğinin bulunmadığı koşullarda rastgele görüntü bölmesi kullanmak metodolojik bir tavizdir ve açıkça raporlanmalıdır. Mümkünse dosya adları, metadata veya ayrı bir görüntü–hasta eşleme tablosu kullanılmalıdır.

### 3.2. Sınıf dengesizliği

DR yok sınıfının baskın olması, yalnızca doğruluğa göre optimize edilen bir modelin azınlık evrelerini ihmal etmesine neden olabilir. Şiddetli NPDR ve PDR gibi sınıflarda düşük örnek sayısı, hem model eğitiminin kararsızlaşmasına hem de performans tahmininin geniş belirsizlik taşımasına yol açar. Sınıf-ağırlıklı kayıp, dengeli örnekleme ve focal loss gibi yöntemler olası çözümlerdir; ancak birden fazla dengeleme tekniğinin aynı anda kullanılması hangi bileşenin yarar sağladığını belirsizleştirebilir.

### 3.3. Yalnız doğruluk raporlanması

Doğruluk, dengesiz veri kümelerinde çoğunluk sınıfını tercih eden modeller için yanıltıcı olabilir. Ayrıca beş derecenin sıralı yapısını dikkate almaz. QWK, tahmin ile gerçek derece arasındaki uzaklığı karesel olarak cezalandırdığı için bu görev açısından daha uygun bir birincil ölçüttür:

\[
w_{ij}=\frac{(i-j)^2}{(K-1)^2},
\qquad
\kappa_Q=
1-\frac{\sum_{i,j}w_{ij}O_{ij}}
{\sum_{i,j}w_{ij}E_{ij}}.
\]

Bununla birlikte QWK de tek başına yeterli değildir. Makro-F1, sınıf bazlı duyarlılık ve özgüllük, derece ortalama mutlak hatası ve ROC-AUC gibi tamamlayıcı ölçütler verilmelidir. Klinik açıdan anlamlı ikili ROC-AUC hesaplanıyorsa pozitif olgu tanımı, örneğin sınıf \( \geq 2 \), açıkça belirtilmelidir.

### 3.4. Dış doğrulama eksikliği

Aynı veri kümesinden ayrılmış test bölümündeki başarı, farklı merkezlerde genellenebilirliği kanıtlamaz. EyePACS, APTOS, Messidor-2, IDRiD ve DeepDRiD; popülasyon, cihaz, çözünürlük, görüntü kalitesi ve etiketleme protokolü bakımından farklıdır [3,6–8]. Bu nedenle bir kaynak veri kümesinde geliştirilen sistemin, model seçimine dahil edilmemiş bağımsız bir veri kümesinde değerlendirilmesi gerekir.

### 3.5. Açıklanabilirlik ve görüntü kalitesi

Isı haritaları veya attention görselleştirmeleri modelin kararında etkili bölgeleri incelemek için yararlı olabilir. Ancak Grad-CAM benzeri bir görselleştirme tek başına klinik açıklama veya güvenilirlik kanıtı değildir. Modelin kamera kenarları, metin, pozlama kusurları ya da başka ilgisiz ipuçlarına yönelip yönelmediği uzman incelemesiyle değerlendirilmelidir.

Ayrıca düşük kaliteli veya derecelendirilemez görüntüler için ayrı bir kalite kontrol mekanizmasının bulunmaması önemli bir eksikliktir. DeepDRiD çalışması, görüntü kalitesi tahmininin DR derecelendirmesiyle birlikte ele alınmasının önemini göstermektedir [6].

### 3.6. Cihaz ve popülasyon kayması

Kameralar arasındaki renk üretimi, görüş alanı ve çözünürlük farklılıkları model performansını etkileyebilir. Hastalık prevalansı, eşlik eden retinal bozukluklar ve demografik özellikler de veri dağılımını değiştirebilir. Tek merkezli veya tek cihazlı bir test, bu değişkenliği kapsamaz. Ticari sistemlere ilişkin düzenleyici kararların belirli kamera ve popülasyonlarla sınırlandırılması, bu sorunun uygulamadaki önemini göstermektedir [11].

