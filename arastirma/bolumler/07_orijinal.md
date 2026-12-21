## 6. Sınırlamalar ve Gelecek Çalışmalar

İlk sınırlama, kullanılan Kaggle veri dağıtımının hasta kimliği ve kaynak veri kökeninin eksiksiz biçimde doğrulanmasına duyulan gereksinimdir. Kod hasta kimliği bulunamazsa varsayılan olarak bölmeyi durdursa da hasta eşleme bilgilerinin doğruluğu ayrıca denetlenmelidir. Dengelenmiş bir türev veri kümesinin oluşturulma süreci de tekrar görüntü veya kaynak bölmeleri arasında sızıntı bulunup bulunmadığı açısından incelenmelidir.

İkinci sınırlama, \(224\times224\) giriş çözünürlüğünün mikroanevrizma gibi küçük lezyonları yeterince korumayabilmesidir. Gelecekte 384 veya 512 piksel girişler, aynı veri bölmesi korunarak karşılaştırılmalıdır. Bununla birlikte daha yüksek çözünürlüğün hesaplama maliyeti ve aşırı uyum riski birlikte değerlendirilmelidir.

Üçüncü olarak mevcut uygulamada siyah kenar kırpma, aydınlatma düzeltmesi, Ben Graham dönüşümü veya CLAHE bulunmamaktadır. Bu işlemler temel RGB hattına karşı tek tek ablasyon deneyleriyle sınanmalıdır. Çoklu seed tekrarı üç seed ile sınırlıdır; daha geniş tekrar ve çapraz doğrulama ile varyans tahmini güçlendirilmelidir.

Dördüncü olarak sistem standart beş çıkışlı nominal çapraz entropi kullanmaktadır. Ordinal regresyon, CORAL benzeri kümülatif hedefler veya uzak derece hatalarını doğrudan dikkate alan kayıplar aynı omurga ve veri bölmesiyle karşılaştırılabilir. Bu yöntemlerin yararı yalnızca QWK değil, nadir sınıf duyarlılığı ve kalibrasyon bakımından da incelenmelidir.

Beşinci ve en önemli sınırlama, bağımsız dış doğrulamanın bulunmamasıdır. Model seçimine dahil edilmeyen APTOS, Messidor-2, IDRiD veya DeepDRiD üzerinde değerlendirme yapılmalıdır. Sonuçlar cihaz, merkez, görüntü kalitesi ve mümkünse demografik alt gruplar bakımından ayrıştırılmalıdır. Etiket ölçekleri tam uyumlu değilse beş sınıflı skor zorlanmamalı; uyumlu bir ikili görev ayrıca tanımlanmalıdır.

Mevcut sistem derecelendirilemez görüntüleri saptayan bir kalite kontrol modülü veya açıklanabilirlik çıktısı içermemektedir. Gelecekte gradable/ungradable sınıflandırması, Grad-CAM veya Integrated Gradients gibi inceleme araçları ve IDRiD lezyon maskeleriyle konumsal değerlendirme araştırılabilir. Açıklama haritaları klinik doğruluk kanıtı olarak değil, hata analizi aracı olarak kullanılmalıdır.

Son olarak, tek merkezli retrospektif testlerden klinik kullanıma ilişkin çıkarım yapılamaz. Böyle bir hedef için prospektif değerlendirme, temsil edici cihaz ve popülasyon örneklemi, görüntü alınamaması akışı, insan gözetimi, veri koruma, önyargı analizi ve ilgili düzenleyici gereklilikler ayrı çalışma paketleri olarak ele alınmalıdır [9,11–13].

