## 3. Mevcut Yöntemlerin Eksiklikleri

### 3.1 Hasta düzeyinde bağımsızlık ve veri sızıntısı

DeepDRiD veri kümesi 500 hastadan 2.000 standart DR görüntüsü ile 128 hastadan 256 ultra-geniş alan görüntüsü içerir; aynı hastanın iki gözü bulunduğundan görüntü düzeyinde rastgele bölme hasta düzeyinde bağımsızlık sağlamaz [12]. Bu projede incelenen Kaggle hazır bölmesinde testteki 3.374 hastanın 2.822'si eğitim bölümünde de bulunmuş ve 4.971 test görüntüsünün 3.365'i `_aug_` ekli kopya olarak sayılmıştır. Bu nedenle yeniden oluşturulan deney bölmesi hasta kimliğini grup değişkeni olarak kullanır.

### 3.2 Etiket değişkenliği ve referans standart

Krause ve arkadaşlarının retinal uzman uzlaşısını referans aldığı çalışmada uzman uzlaşısı ile göz hekimlerinin çoğunluk kararı arasında 193 uyuşmazlık bulunmuş; bunların %36'sı kaçırılan mikroanevrizma, %20'si artefakt ve %16'sı yanlış sınıflanan kanamayla ilişkilendirilmiştir [13]. Referansa göre QWK uzmanlarda 0,82–0,91, göz hekimlerinde 0,80–0,84 ve algoritmada 0,84 aralığında/değerinde bulunmuştur [13]. Etiket kaynağı ve uzlaşı süreci bu nedenle model ölçütünden ayrı bir belirsizlik kaynağıdır [13].

### 3.3 Sınıf dengesizliği ve komşu dereceler

Beş sınıflı DR çalışmalarını birleştiren meta-analizde duyarlılık No DR için %95,19, Hafif için %72,06, Orta için %84,33, Şiddetli için %75,84 ve PDR için %78,82 olarak raporlanmıştır [14]. Aynı analiz, bitişik non-proliferatif derecelerin ayrımında ölçütlerin sınıflar arasında farklılaştığını göstermektedir [14]. Bu çalışmada eğitim frekanslarından ters oranlı sınıf ağırlıkları hesaplanır ve değerlendirmede sınıf destekleriyle birlikte makro-F1 ve QWK raporlanır.

### 3.4 Tek ölçüt ve tek çalışma noktası

Doğruluk, 0→1 hatasıyla 0→4 hatasını aynı sayıda yanlış olarak değerlendirir; QWK ise sınıf uzaklığını karesel ağırlıkla hesaba katar. ROC-AUC çalışma noktasından bağımsız sıralama ölçütüdür; duyarlılık ve özgüllük ise seçilen eşiğe bağlıdır [1]. Bu çalışma QWK, makro-F1, derece-MAE, sevk edilebilir DR ROC-AUC, Brier ve ECE'yi birlikte üretir.

### 3.5 Dış veri, cihaz ve iş akışı kayması

Voets yeniden üretimindeki AUC düşüşü, farklı EyePACS dağıtımı, tek etiket ve farklı Messidor-2 dağıtımıyla birlikte gözlenmiştir [9]. Tayland prospektif çalışması ise yalnız algoritma doğruluğunu değil dokuz merkezde gerçek zamanlı sevk akışını ve görüntülerin uzmanlarca üst-okunmasını da değerlendirmiştir [11]. Bu çalışmada dış veri olarak APTOS ve Messidor-2 kullanılmış, iki veri kümesine de eğitim biçimine uyumlu ön işleme uygulanmıştır.

### 3.6 Açıklanabilirlik ve görüntü kalitesi

Grad-CAM, hedef sınıfın son evrişim katmanına akan gradyanlarını kanal ağırlıklarına dönüştürerek kaba bir sınıf-ayırıcı yerelleştirme haritası üretir ve mimariyi yeniden eğitmeyi gerektirmez [15]. DeepDRiD yarışmasında DR derecelendirme QWK'si 0,82–0,93, görüntü kalitesi doğruluğu 0,65–0,70 aralığında bildirilmiş ve kalite değerlendirmesi ayrı alt görev olarak ele alınmıştır [12]. Bu projenin Grad-CAM modülü bulunmaktadır, ancak bağımsız bir görüntü kalitesi modeli yoktur.