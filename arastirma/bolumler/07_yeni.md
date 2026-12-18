## 6. Sınırlamalar ve Gelecek Çalışmalar

Hasta kimliği, dosya adındaki sol veya sağ göz belirtecinden önce gelen bölümden çıkarılmaktadır. Yapılandırma, hasta kimliği çıkarılamadığında veri bölme işlemini hatayla durdurmaktadır. Bölme kaydı; dosya yolu, hasta kimliği, etiket ve veri bölümünü içermektedir.

Model 384×384 piksel girdi kullanmaktadır. Ön işleme hattında siyah kenar kırpma ve Ben Graham yerel aydınlatma düzeltmesi etkindir. Kodda ayrıca CLAHE işlemi bulunmakta; renkli girdilerin uyumlandırılmasında yeşil kanal, retina kırpma, 512×512 yeniden boyutlandırma ve CLAHE uygulanmaktadır.

Test değerlendirmesi 42, 123 ve 456 seed'leri için kaydedilmiştir. Bu sırada QWK değerleri 0,777, 0,793 ve 0,795; makro F1 değerleri 0,603, 0,604 ve 0,600; referans verilebilir diyabetik retinopati ROC-AUC değerleri 0,908, 0,918 ve 0,913'tür.

Sınıflandırıcı beş çıkış üretmekte ve sınıf ağırlıklı çapraz entropi kaybıyla eğitilmektedir. Kodda ordinal regresyon, CORAL veya derece uzaklığına dayalı bir kayıp uygulanmamıştır.

Model seçiminde kullanılmayan APTOS verileriyle dış değerlendirme yapılmıştır. Uyumlandırılmış APTOS girdilerinde 42, 123 ve 456 seed'leri için QWK 0,837, 0,843 ve 0,843; makro F1 0,402, 0,470 ve 0,475; referans verilebilir diyabetik retinopati ROC-AUC 0,958, 0,962 ve 0,967'dir. Seed 42 için ham APTOS girdilerinde aynı ölçütler sırasıyla -0,174, 0,146 ve 0,539'dur. Mevcut çıktılar cihaz, merkez, görüntü kalitesi veya demografik alt gruplara göre ayrıştırılmamıştır.

Kodda derecelendirilebilir ve derecelendirilemez görüntüleri ayıran bir kalite sınıflandırıcısı bulunmamaktadır. Buna karşılık, bir model kontrol noktası ve fundus görüntüsünden Grad-CAM katmanı üreten bir uygulama bulunmaktadır; Integrated Gradients uygulaması yoktur.

Mevcut proje çıktıları retrospektif görüntü sınıflandırma sonuçlarıdır. FDA belgesinde retinal tanı yazılımı için klinik performansın beklenen kullanım koşullarında ve farklı görüntü edinim cihazlarından kaynaklanan değişkenlik bakımından değerlendirilmesi istenmektedir [11].
