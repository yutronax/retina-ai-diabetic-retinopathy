## 2. Mevcut Yöntemler

### 2.1. Klasik görüntü işleme yaklaşımları

Rasta ve arkadaşlarının retinal görüntü ön işleme karşılaştırmasında yeşil kanal üzerinde kontrast sınırlı adaptif histogram eşitleme (CLAHE) uygulanmış; ayrıca önceki retinal görüntü segmentasyonu çalışmalarında histogram belirtimi kullanıldığı aktarılmıştır [10].

Bu çalışmanın Ben Graham ön işleme uygulaması, siyah olmayan retinal içeriğin sınırlayıcı kutusunu kırpmakta ve Gaussian bulanıklaştırmayla elde edilen görüntüyü ağırlıklı olarak özgün görüntüden çıkarmaktadır.

### 2.2. CNN ve transfer öğrenme

EfficientNet ailesinde ağ derinliği, genişliği ve giriş çözünürlüğü birlikte ölçeklenmektedir [5]. Chilukoti ve arkadaşları, EyePACS üzerinde eğitilmiş EfficientNet-B3 modelini APTOS ve Messidor-2 veri kümelerinde ince ayarlamış ve topluluk stratejisiyle sırasıyla 0,967 ve 0,944 QWK bildirmiştir [5].

DR derecelendirme çalışmalarında çok ölçekli artık ağlar ve çapraz dikkat, lezyon dikkati ve model toplulukları kullanılmıştır [4,5]. Mevcut sistem EfficientNet-B0 omurgasını, çapraz entropi kaybını ve softmax olasılıklarını kullanmaktadır; ordinal regresyon veya kümülatif eşik tahmini uygulanmamıştır.

### 2.3. Vision Transformer ve retinal temel modeller

Mevcut çalışmada Vision Transformer veya retinal temel model uygulanmamıştır.

### 2.4. Ticari ve otonom sistemler

FDA'nın 2018 tarihli De Novo belgesinde IDx-DR, daha önce diyabetik retinopati tanısı almamış yetişkin diyabet hastalarında Topcon NW400 kamera ile hafiften ileri diyabetik retinopatinin saptanması için değerlendirilmiştir [11]. Belgede düzeltilmiş duyarlılık %87,2, düzeltilmiş özgüllük %90,7 ve görüntülenebilirlik %96,1 olarak bildirilmiştir [11].
