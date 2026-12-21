## 4. Önerilen Sistem

### 4.1. Görev, sınıf sırası ve veri sözleşmesi

Sabit sınıf sırası 0=No_DR, 1=Mild, 2=Moderate, 3=Severe ve 4=Proliferate_DR'dir (`retina-ai-v2/configs/config_gpu.yaml`). `OrderedImageFolder`, klasör adlarını bu listeyle karşılaştırır; eksik veya beklenmeyen klasör olduğunda yüklemeyi hata ile durdurur (`retina-ai-v2/src/dataset.py`). Bu sıra hem çapraz entropi hedefini hem QWK uzaklığını hem de beklenen derece hesabındaki 0–4 değerlerini belirler (`retina-ai-v2/src/utils.py`; `retina-ai-v2/src/ensemble.py`).

### 4.2. Hasta-bazlı bölme algoritması

Hasta kimliği, dosya gövdesinin başında bir kimlik, ardından `_left`, `-left`, `_right` veya `-right` ve isteğe bağlı bir son ek arayan düzenli ifadeyle çıkarılır; isteğe bağlı CSV eşlemesi sağlanırsa `image/image_id/filename/id_code` ve `patient_id/patient/subject_id` alanları kullanılabilir (`retina-ai-v2/src/prepare_data.py`). Kayıtlar sınıf dizinleri ve dosya adları alfabetik sıralanarak toplanır; grup bölücünün kendi karıştırması seed ile belirlenir (`retina-ai-v2/src/prepare_data.py`).

İlk aşamada test oranı h=0,15 için n_splits=max(2, round(1/h))=7 olan, `shuffle=True` ve `random_state=42` ayarlı StratifiedGroupKFold'un ilk bölümü alınır (`retina-ai-v2/src/prepare_data.py`). İkinci aşamada kalan %85 içinde doğrulama oranı 0,15/(1−0,15)=0,17647 olarak hesaplanır; n_splits=6 ve `random_state=43` ile aynı yöntem uygulanır (`retina-ai-v2/src/prepare_data.py`). StratifiedGroupKFold `ValueError` üretirse aynı oran ve seed ile tek bölümlü GroupShuffleSplit'e geçilir (`retina-ai-v2/src/prepare_data.py`). Herhangi bir kimlik çıkarılamazsa GPU yapılandırmasındaki `on_missing_id: error` işlemi durdurur; `warn_fallback` seçeneği kullanılırsa her sınıf içinde seed'li görüntü düzeyi karıştırmaya dönülür (`retina-ai-v2/configs/config_gpu.yaml`; `retina-ai-v2/src/prepare_data.py`).

### 4.3. Ön işleme ve renk uyumu

`is_color`, R–G ve G–B kanal çiftlerindeki ortalama mutlak farkların ortalamasını hesaplar ve değer 8,0'dan büyükse görüntüyü renkli kabul eder (`retina-ai-v2/src/preprocess.py`; `retina-ai-v2/outputs/preprocess.json`). Renkli görüntüde yeşil kanal seçilir; değeri 10'dan büyük piksellerin sınırlayıcı kutusu kırpılır, görüntü INTER_AREA ile 512 × 512'e ölçeklenir ve clipLimit=2,0, tileGridSize=8×8 CLAHE uygulanır (`retina-ai-v2/src/preprocess.py`). Tek kanal üç kez yığılarak üç kanallı RGB biçimine getirilir (`retina-ai-v2/src/preprocess.py`).

Renk uyumundan sonra gri eşik 10 üstündeki en büyük dış konturun sınırlayıcı kutusu alınarak siyah kenar kırpılır (`retina-ai-v2/src/preprocess.py`). Ben Graham düzeltmesinde σx=σy=10,0 Gaussian bulanık görüntü oluşturulur ve çıktı `4,0×girdi − 4,0×bulanık + 128,0` ile hesaplanır (`retina-ai-v2/src/preprocess.py`; `retina-ai-v2/configs/config_gpu.yaml`). Doğrulama, test ve çıkarım görüntüsü 384 × 384'e boyutlandırılır; tensöre çevrilip ImageNet ortalaması (0,485; 0,456; 0,406) ve standart sapması (0,229; 0,224; 0,225) ile normalize edilir (`retina-ai-v2/src/dataset.py`).

### 4.4. Çevrim içi veri artırma

Eğitim dönüşümleri sırasıyla ön işleme, ölçek aralığı 0,85–1,00 olan RandomResizedCrop(384), RandomHorizontalFlip, ±15° RandomRotation, parlaklık 0,2/kontrast 0,2/doygunluk 0,1 ColorJitter, tensöre dönüşüm ve ImageNet normalizasyonudur (`retina-ai-v2/src/dataset.py`). Torchvision varsayılanları nedeniyle yatay çevirme olasılığı 0,5, RandomRotation uygulanma olasılığı 1,0 ve ColorJitter uygulanma olasılığı 1,0'dır; RandomResizedCrop en-boy oranı kodda değiştirilmediği için kitaplık varsayılanını kullanır (`retina-ai-v2/src/dataset.py`). Eğitim kodunda dikey çevirme, Mixup veya CutMix yoktur (`retina-ai-v2/src/dataset.py`; `retina-ai-v2/src/train.py`).

### 4.5. Mimari ve optimizasyon

Model torchvision ImageNet ağırlıklarıyla başlatılan EfficientNet-B0 veya EfficientNet-B3'tür; özgün sınıflandırıcı, dropout ve omurganın son özellik sayısından beş logite giden doğrusal katmanla değiştirilir (`retina-ai-v2/src/model.py`). B0 yapılandırmasında dropout 0,3, başlangıç öğrenme oranı 0,0003, ağırlık azalması 0,00001, batch büyüklüğü 24, üst sınır 25 epoch ve erken durdurma sabrı beş epoch'tur (`retina-ai-v2/configs/config_gpu.yaml`). B3 yapılandırmasında giriş boyutu 448, dropout 0,4, başlangıç öğrenme oranı 0,0002, ağırlık azalması 0,0001, batch büyüklüğü 16, üst sınır 20 epoch, erken durdurma sabrı dört epoch, ısınma ve omurga dondurma süresi birer epoch'tur; sınıf ağırlıkları, zamanlayıcı ve karma hassasiyet etkindir (`retina-ai-v2/configs/config_b3_ordinal.yaml`).

İlk iki epoch'ta sınıflandırıcı dışındaki parametrelerin `requires_grad` değeri kapatılır; üçüncü epoch başında omurga açılır (`retina-ai-v2/src/train.py`). İlk iki epoch doğrusal ısınmada öğrenme oranı sırasıyla 0,5 ve 1,0 çarpanına getirilir; sonraki epoch'larda kosinüs zamanlayıcı kullanılır (`retina-ai-v2/src/train.py`; `retina-ai-v2/outputs/logs_gpu/history.json`). CUDA aygıtında `torch.autocast` ve GradScaler ile otomatik karma hassasiyet etkindir (`retina-ai-v2/src/train.py`; `retina-ai-v2/configs/config_gpu.yaml`). En iyi checkpoint doğrulama QWK'si arttığında yazılır ve beş ardışık iyileşmesiz epoch sonunda eğitim durur (`retina-ai-v2/src/train.py`).

EfficientNet-B3 deneyleri seed 42 ve 123 ile, B0 deneyleriyle aynı `split_manifest.csv` hasta bölmesi kullanılarak Kaggle GPU'da yürütülmüştür (`retina-ai-v2/configs/split_manifest.csv`; `retina-ai-v2/outputs/b3/logs_s42/history.json`; `retina-ai-v2/outputs/b3/logs_s123/history.json`).

### 4.6. Sınıf ağırlıkları ve kayıp

Eğitim bölümünde sınıf c için örnek sayısı n_c, toplam örnek sayısı N ve sınıf sayısı C=5 olmak üzere ağırlık α_c=N/(C·n_c) biçiminde hesaplanır (`retina-ai-v2/src/train.py`). Batch büyüklüğü B, doğru sınıf y_i ve softmax olasılığı p(y_i|x_i) için kayıp L=−(1/B)Σ_i α_(y_i)·ln p(y_i|x_i) sınıf-ağırlıklı çapraz entropidir (`retina-ai-v2/src/train.py`). GPU yapılandırmasında `use_class_weights: true` olduğundan bu ağırlıklar etkindir (`retina-ai-v2/configs/config_gpu.yaml`).

B3 deneyinde kayıp, sınıf-ağırlıklı çapraz entropi ile SmoothL1 teriminin toplamıdır. Beklenen derece, her sınıf olasılığının sınıf derecesiyle çarpımlarının toplamı, yani p0·0 + p1·1 + p2·2 + p3·3 + p4·4 olarak hesaplanır; SmoothL1 bu beklenen derece ile gerçek etiket arasında uygulanır. Ordinal terimin ağırlığı 1,0'dır (`retina-ai-v2/src/train.py`; `retina-ai-v2/configs/config_b3_ordinal.yaml`).

### 4.7. Ölçütler ve güven aralıkları

K sınıf için gözlenen karışıklık matrisi O ve marjinallerden beklenen matris E kullanılarak ağırlık w_ij=(i−j)²/(K−1)² ve QWK κ_Q=1−[Σ_i,j w_ij O_ij]/[Σ_i,j w_ij E_ij] biçiminde tanımlanır; uygulama `cohen_kappa_score(..., weights="quadratic")` çağrısını kullanır (`retina-ai-v2/src/utils.py`). Makro-F1, her sınıfın F1_c=2·precision_c·recall_c/(precision_c+recall_c) değerlerinin ağırlıksız ortalamasıdır (`retina-ai-v2/src/utils.py`). Sevk edilebilir DR ikili hedefi y≥2, olasılığı p_2+p_3+p_4 olarak tanımlanır (`retina-ai-v2/src/utils.py`).

Derece-MAE=(1/N)Σ_i|y_i−ŷ_i| biçimindedir (`retina-ai-v2/src/utils.py`). Çok sınıflı Brier skoru (1/N)Σ_iΣ_c(p_ic−1[y_i=c])² olarak hesaplanır (`retina-ai-v2/src/utils.py`). ECE için en yüksek sınıf olasılığı güven, argmax doğruluğu sonuç olarak alınır; [0,1] aralığı 15 eşit kutuya bölünür ve ECE=Σ_b(|B_b|/N)·|acc(B_b)−conf(B_b)| hesaplanır (`retina-ai-v2/src/utils.py`; `retina-ai-v2/configs/config_gpu.yaml`).

Hasta-bootstrap yöntemi benzersiz hasta kimliklerinden yerine koymalı N_hasta seçim yapar, seçilen hastalara ait bütün görüntüleri birlikte örnekler ve bu işlemi 1.000 kez tekrarlar (`retina-ai-v2/src/utils.py`; `retina-ai-v2/configs/config_gpu.yaml`). QWK, makro-F1 ve sevk edilebilir DR ROC-AUC için nokta tahmini ile bootstrap dağılımının %2,5 ve %97,5 yüzdelikleri raporlanır (`retina-ai-v2/src/utils.py`).

### 4.8. Topluluk, TTA ve ordinal eşikler

Her checkpoint için özgün görüntünün ve yatay çevrilmiş tensörün softmax olasılıkları ayrı kaydedilir; TTA olasılığı bu iki vektörün aritmetik ortalamasıdır (`retina-ai-v2/src/ensemble.py`). Topluluk varyantları üç B0, iki B3 veya beş modelin seçilen özgün/TTA olasılıklarını aritmetik olarak ortalar (`retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json`).

Eşiksiz tahmin argmax ile yapılır (`retina-ai-v2/src/ensemble.py`). Eşikli tahminde önce beklenen derece s=p·[0,1,2,3,4] hesaplanır; başlangıç eşikleri (0,5; 1,5; 2,5; 3,5) üç koordinat inişi turunda sırayla güncellenir (`retina-ai-v2/src/ensemble.py`). Her eşik için mevcut değerin ±0,5 çevresindeki 41 eşit aday doğrulama QWK'sine göre taranır; öğrenilen sıralı eşikler test, APTOS ve Messidor-2'ye değiştirilmeden uygulanır (`retina-ai-v2/src/ensemble.py`). B0x3 için eşikler (0,725; 1,575; 2,225; 3,175), B3x2 için (0,750; 1,425; 2,175; 2,975), beş modelli topluluk için (0,725; 1,500; 2,100; 3,000)'dır (`retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`).

### 4.9. Grad-CAM, ONNX ve masaüstü çıkarımı

Grad-CAM uygulaması son evrişim katmanının ileri aktivasyonlarını ve hedef sınıf gradyanlarını yakalar; gradyanları uzamsal ortalayarak kanal ağırlıkları üretir, ağırlıklı aktivasyon toplamına ReLU uygulayıp haritayı giriş boyutuna getirir (`retina-ai-v2/src/gradcam.py`). Bu işlem Grad-CAM yönteminin hedef sınıf gradyanlarıyla kaba yerelleştirme tanımını uygular [16].

ONNX dışa aktarma, eğitilmiş PyTorch modelini softmax katmanıyla sarar, sabit 1×3×384×384 girdiyle opset 17 biçiminde `image` girişli ve `probabilities` çıkışlı model üretir (`retina-ai-v2/src/export_onnx.py`). Dışa aktarılan model CPUExecutionProvider ile ONNX Runtime'da çalıştırılır ve PyTorch olasılıklarına rtol=10⁻³, atol=10⁻⁴ toleransıyla eşitliği doğrulanır (`retina-ai-v2/src/export_onnx.py`). Masaüstü çıkarım sözleşmesi, görüntünün `preprocess.json` içindeki kırpma, renk uyumu, boyutlandırma ve normalizasyon parametreleriyle hazırlanıp ONNX Runtime'a verilmesi ve `probabilities` adlı beş sınıflı çıktının okunmasıdır (`retina-ai-v2/src/export_onnx.py`; `retina-ai-v2/outputs/preprocess.json`).

