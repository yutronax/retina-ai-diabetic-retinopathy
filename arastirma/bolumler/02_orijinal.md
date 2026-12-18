## 1. Giriş

Diyabetik retinopati, diyabete bağlı retinal mikrovasküler hasarın ilerleyici bir komplikasyonudur. Uluslararası klinik şiddet ölçeğinde hastalık; DR yok, hafif non-proliferatif DR (NPDR), orta NPDR, şiddetli NPDR ve proliferatif DR (PDR) olarak beş düzeyde ele alınmaktadır [1]. Bu düzeyler nominal değil, sıralı bir yapı gösterir. Örneğin proliferatif DR örneğinin şiddetli NPDR olarak sınıflandırılması ile DR yok olarak sınıflandırılması aynı hata maliyetine sahip değildir.

Fundus fotoğraflarının otomatik analizi, geniş hasta topluluklarının taranmasını destekleme potansiyeli nedeniyle önemli bir araştırma alanıdır. Gulshan ve arkadaşları, 128.175 görüntüyle geliştirilen derin öğrenme sistemlerini EyePACS-1 ve Messidor-2 üzerinde değerlendirmiş; sevk edilebilir DR saptanmasında sırasıyla 0,991 ve 0,990 ROC-AUC bildirmiştir [2]. Bununla birlikte söz konusu görev, beş sınıflı evre derecelendirmesinden farklı bir ikili sınıflandırma problemidir. Dolayısıyla ikili ROC-AUC sonuçlarının beş sınıflı QWK veya makro-F1 değerleriyle doğrudan karşılaştırılması uygun değildir.

Beş sınıflı derecelendirmede üç temel sorun öne çıkmaktadır. Birincisi, EyePACS ve APTOS gibi veri kümelerinde DR yok sınıfının çoğunlukta, şiddetli NPDR ve PDR sınıflarının ise görece az olmasıdır. İkincisi, aynı hastanın sağ ve sol gözüne ait görüntülerin farklı veri bölümlerine yerleştirilmesiyle ortaya çıkabilen veri sızıntısıdır. Üçüncüsü, kamera, çözünürlük, aydınlatma, popülasyon ve referans etiketleme protokollerindeki farklılıkların neden olduğu dağılım kaymasıdır [3,4,6].

Bu çalışma, yalnızca doğruluğu artırmaya yönelik yeni bir mimari önermekten ziyade, bu metodolojik riskleri azaltan tekrarlanabilir bir deney hattı ortaya koymayı amaçlamaktadır. Önerilen sistemin başlıca özellikleri hasta-bazlı veri bölme, sınıf-ağırlıklı öğrenme, QWK temelli model seçimi ve çok yönlü test değerlendirmesidir.

