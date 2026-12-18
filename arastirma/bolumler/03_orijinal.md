## 2. Mevcut Yöntemler

### 2.1. Klasik görüntü işleme yaklaşımları

Derin öğrenme öncesindeki fundus analizi yaklaşımlarında retinal alanın belirlenmesi, siyah kenarların kırpılması, aydınlatma normalizasyonu, damar ve lezyon kontrastının artırılması gibi işlemler önemli yer tutmuştur. Yeşil kanalın damarlar ve hemorajiler bakımından yüksek kontrast sağlaması nedeniyle kanal seçimi, histogram eşitleme ve kontrast sınırlı adaptif histogram eşitleme (CLAHE) gibi yöntemler kullanılmıştır [10].

Ben Graham ön işleme yaklaşımında retinal alan dışındaki siyah bölgeler kırpılmakta; Gaussian bulanıklaştırmayla elde edilen düşük frekanslı aydınlatma bileşeni görüntüden çıkarılarak damar ve küçük lezyonların görünürlüğü artırılmaktadır. Bununla birlikte, raporlarda da belirtildiği üzere, CLAHE veya benzeri kontrast artırma tekniklerinin bütün fundus sınıflandırma görevlerinde evrensel yarar sağladığı varsayılamaz. Bu işlemlerin temel RGB hattına karşı kontrollü ablasyonlarla sınanması gerekir [10,14].

Klasik yaklaşımlar daha yorumlanabilir ara işlemler sağlayabilse de lezyon segmentasyonu, özellik çıkarımı ve sınıflandırma aşamalarının ayrı ayrı tasarlanmasını gerektirir. Kamera ve görüntü kalitesi değişimleri, elle tanımlanan eşik ve özelliklerin farklı veri kümelerine aktarılmasını güçleştirebilir.

### 2.2. CNN ve transfer öğrenme

Konvolüsyonel sinir ağları, fundus görüntülerinden uçtan uca temsil öğrenebilmesi nedeniyle DR analizinde yaygınlaşmıştır. ResNet, DenseNet ve EfficientNet aileleri, çoğunlukla ImageNet üzerinde önceden eğitilmiş ağırlıklarla başlatılmakta ve retinal veri üzerinde ince ayarlanmaktadır. Bu yaklaşım, özellikle etiketli tıbbi görüntü sayısının sınırlı olduğu koşullarda sıfırdan eğitime göre uygulanabilir bir başlangıç noktasıdır.

EfficientNet ailesi, ağ derinliği, genişliği ve giriş çözünürlüğünü bileşik ölçekleme yoluyla dengelemesi bakımından öne çıkmaktadır. Chilukoti ve arkadaşları, EyePACS üzerinde eğitilen EfficientNet modellerini APTOS ve Messidor-2 veri kümelerine aktarmış; kendi deney protokollerinde EfficientNet-B3 ve model topluluğu için APTOS’ta 0,967, Messidor-2’de 0,944 QWK bildirmiştir [5]. Bu değerler veri alt kümeleri, etiket sürümleri, bölme stratejileri ve ön işleme farklılıklarından bağımsız, evrensel performans değerleri olarak yorumlanmamalıdır.

Güncel CNN çalışmalarında çok ölçekli özellik birleştirme, dikkat mekanizmaları, topluluk modelleri ve lezyon odaklı başlıklar da kullanılmaktadır [4,5]. Beş sınıfın sıralı niteliği nedeniyle standart softmax sınıflandırmasına alternatif olarak ordinal regresyon, kümülatif eşik tahmini ve QWK ile daha uyumlu amaç fonksiyonları araştırılmaktadır. Ancak bu alternatifler mevcut sistemin gerçek uygulamasında yer almamaktadır.

### 2.3. Vision Transformer ve retinal temel modeller

Vision Transformer (ViT) tabanlı yöntemler, görüntüyü yama dizileri olarak işleyerek uzun menzilli ilişkileri modellemeyi amaçlar. Swin Transformer gibi hiyerarşik mimariler, kaydırılmış pencere dikkati aracılığıyla hem yerel hem de daha geniş bağlamı kullanmaktadır. Araştırma raporlarında Swin-Tiny ve EVA-02 gibi modellerin küçük retinal lezyonları temsil etme potansiyeline dikkat çekilmiştir [14].

Retinal temel modeller bu yönelimi büyük miktarda etiketsiz görüntü üzerinde öz-gözetimli ön eğitime taşımaktadır. Raporda RETFound’un masked autoencoder yaklaşımıyla, Global RETFound genişlemesinin ise çok daha büyük ölçekli retinal veri ve DINOv2 benzeri yöntemlerle ilişkilendirildiği belirtilmektedir [14]. Bu modellerin temel vaadi, daha az etiketli veriyle hedef görevlere uyarlanabilmeleridir. Buna karşılık büyük ViT tabanlı modellerin bellek ve hesaplama gereksinimleri, Colab veya CPU sınırlı deneylerde önemli bir engel oluşturabilir. Mevcut çalışmada ViT veya retinal temel model uygulanmamıştır.

### 2.4. Ticari ve otonom sistemler

Ticari sistemlerin büyük bölümü doğrudan beş sınıflı derece üretmekten çok sevk gerektiren veya hafiften ileri DR olgularını saptamaya odaklanmaktadır. IDx-DR, daha sonraki adıyla LumineticsCore, bu alanın önde gelen örneklerinden biridir. FDA’nın 2018 tarihli De Novo kararında sistem, daha önce DR tanısı almamış diyabetli yetişkinlerde ve belirli bir kamera olan Topcon NW400 ile “more-than-mild DR” saptama amacıyla değerlendirilmiştir. FDA raporunda düzeltilmiş duyarlılık %87,2, özgüllük %90,7 ve görüntülenebilirlik %96,1 olarak verilmiştir [11].

Araştırma raporunda ayrıca EyeArt ve AEYE-DS gibi otonom sistemlerden söz edilmektedir [14]. Bununla birlikte bu ürünlerin belirli kullanım amacı, kamera uyumluluğu ve düzenleyici değerlendirme koşulları, genel amaçlı beş sınıflı derecelendirme yetkisi olarak yorumlanmamalıdır. Ticari sistemlerde görüntü kalitesi yetersiz olduğunda yeniden çekim veya yönlendirme akışının tanımlanması da yalnızca bir sınıflandırma skoru üretmenin yeterli olmadığını göstermektedir.

