## 3. Mevcut Yöntemlerin Eksiklikleri

### 3.1. Hasta düzeyinde bölme yapılmaması

DeepDRiD veri kümesinde her hastanın sağ ve sol gözüne ait görüntüler bulunmaktadır [6]. Bu yapıdaki verilerin görüntü düzeyinde rastgele bölünmesi, aynı hastaya ait iki gözün farklı veri bölümlerine atanmasına izin verir. FDA'nın IDx-DR belgesi, aynı hastadan birden çok örnek kullanıldığında istatistiksel bağımsızlığın yeterli gerekçe olmadan varsayılmaması gerektiğini belirtmektedir [11]. Bu nedenle eğitim, doğrulama ve test bölümleri hasta kimliği bakımından ayrık oluşturulmalıdır.

### 3.2. Sınıf dengesizliği

DR evrelemesinde doğruluk gibi ölçütler, bütün evreler saptanmadığında da yüksek değer alabilir. QWK, dengesiz DR verileri için kullanılan ve gerçek etiket ile tahmin edilen etiket arasındaki uyuşmazlığı dikkate alan bir ölçüttür [5].

### 3.3. Yalnız doğruluk raporlanması

Doğruluk, gerçek ve tahmin edilen dereceler arasındaki uzaklığı dikkate almaz. QWK bu uzaklığı karesel ağırlıklarla hesaba katar ve DR sınıflandırmasında birincil ölçüt olarak kullanılabilir [5]:

\[
w_{ij}=\frac{(i-j)^2}{(K-1)^2},
\qquad
\kappa_Q=
1-\frac{\sum_{i,j}w_{ij}O_{ij}}
{\sum_{i,j}w_{ij}E_{ij}}.
\]

İkili ROC-AUC raporlandığında pozitif sınıf tanımı belirtilmelidir. Papadopoulos ve arkadaşları, yönlendirilebilir DR'yi hafif evrenin üzerindeki olgular, başka bir ifadeyle orta NPDR ve daha ileri evreler olarak tanımlamıştır [3].

### 3.4. Dış doğrulama eksikliği

Aynı veri kümesinden ayrılan test bölümündeki performans, farklı veri kümeleri ve klinik ortamlardaki genellenebilirliği göstermez. Bu genellenebilirliğin değerlendirilmesi için farklı gerçek yaşam veri kümelerinde ek değerlendirme yapılmalıdır [5].

### 3.5. Açıklanabilirlik ve görüntü kalitesi

Attention mekanizmasına dayalı ısı haritaları, tahmine katkıda bulunan görüntü bölgelerini gösterebilir [3]. DeepDRiD çalışması, DR derecelendirmesi ve görüntü kalitesi tahmini için ayrı alt görevler tanımlamış; görüntü kalitesi değerlendirmesinin ayrıca incelenebilecek bir hedef olduğunu bildirmiştir [6].

### 3.6. Cihaz ve popülasyon kayması

Retina görüntülerinin çözünürlüğü, aydınlatma koşulları ve görüş noktası farklı kameralar ve çekim koşulları arasında değişebilir; görüntü artefaktları model performansını engelleyebilir [3]. FDA'nın IDx-DR kararı, sistemi Topcon TRC-NW400 ile elde edilen görüntülerle sınırlandırmış ve klinik çalışmanın hedef popülasyonunu 22 yaş ve üzerindeki, diyabet tanısı bulunan ve daha önce diyabetik retinopati tanısı almamış asemptomatik kişiler olarak tanımlamıştır [11].
