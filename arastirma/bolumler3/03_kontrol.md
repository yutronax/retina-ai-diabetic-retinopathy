| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (≤20 kelime alıntı veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Sınıflar 0–4 sabit klinik sırada kullanıldı. | Proje yapılandırması | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:6-7` |
| 2 | Yeni bölmeler 24.855/4.969/4.968 görüntü içerdi. | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:30-33` |
| 3 | Yeni bölmeler 7.367/1.472/1.475 hastadan oluştu. | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:24-28` |
| 4 | Dış değerlendirmede APTOS ve 1.744 görüntülü Messidor-2 kullanıldı. | Topluluk çıktıları | DOĞRU | `retina-ai-v2/outputs/ensemble/messidor_dagilim.txt:1`; `ensemble_sonuc_aptos.json:1` |
| 5 | Messidor-2 dağılımı 1.017/270/347/75/35'ti. | Messidor dağılımı | DOĞRU | `retina-ai-v2/outputs/ensemble/messidor_dagilim.txt:1` |
| 6 | Hasta kimliği ad ve göz tarafından çıkarıldı. | Bölme kodu | DOĞRU | `retina-ai-v2/src/prepare_data.py:52-55` |
| 7 | İsteğe bağlı görüntü-hasta eşleme alanları kabul edildi. | Bölme kodu | DOĞRU | `retina-ai-v2/src/prepare_data.py:58-73` |
| 8 | Kayıtlar alfabetik sıralandı. | Bölme kodu | DOĞRU | `retina-ai-v2/src/prepare_data.py:31,164` |
| 9 | Test için 0,15 oranla yedi katlı ilk bölüm alındı. | Bölme kodu | DOĞRU | `retina-ai-v2/src/prepare_data.py:80-83,93` |
| 10 | Doğrulama oranı 0,17647 ve altı katlı ilk bölümdü. | Bölme kodu | DOĞRU | `retina-ai-v2/src/prepare_data.py:95-98` |
| 11 | Bölme tohumları 42 ve 43'tü. | Bölme kodu/yapılandırma | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:1`; `prepare_data.py:98` |
| 12 | Tabakalı grup bölme başarısızsa grup karıştırmalı bölmeye geçildi. | Bölme kodu | DOĞRU | `retina-ai-v2/src/prepare_data.py:81-86` |
| 13 | Kimlik yoksa hata veya sınıf içi görüntü bölmesi kullanıldı. | Bölme kodu | DOĞRU | `retina-ai-v2/src/prepare_data.py:106-115,170-180` |
| 14 | Renk kararı kanal farkı ortalaması ve 8,0 eşiğiyle verildi. | Ön işleme kodu | DOĞRU | `retina-ai-v2/src/preprocess.py:20,61-64` |
| 15 | Renkli görüntüde yeşil kanal ve >10 kutusu kullanıldı. | Ön işleme kodu | DOĞRU | `retina-ai-v2/src/preprocess.py:67-72` |
| 16 | Görüntü 512×512'e ölçeklenip CLAHE(2,0; 8×8) uygulandı. | Ön işleme kodu | DOĞRU | `retina-ai-v2/src/preprocess.py:73-74` |
| 17 | Kanal üç kez yığılarak RGB biçimine getirildi. | Ön işleme kodu | DOĞRU | `retina-ai-v2/src/preprocess.py:75` |
| 18 | Siyah kenarlar gri eşik 10 ile kırpıldı. | Ön işleme kodu/yapılandırma | DOĞRU | `retina-ai-v2/src/preprocess.py:32-40`; `config_gpu.yaml:13` |
| 19 | Ben Graham düzeltmesinde σx=σy=10 kullanıldı. | Ön işleme kodu/yapılandırma | DOĞRU | `retina-ai-v2/src/preprocess.py:43-47`; `config_gpu.yaml:14` |
| 20 | Ben Graham formülü 4girdi−4bulanık+128'di. | Ön işleme kodu | DOĞRU | `retina-ai-v2/src/preprocess.py:46-47` |
| 21 | Tüm doğrulama/test/çıkarım görüntüleri 384×384'tü. | B0/B3 yapılandırmaları | YANLIŞ | B0 384, B3 448: `config_gpu.yaml:5`; `config_b3_ordinal.yaml:5` |
| 22 | ImageNet ortalama ve standart sapmasıyla normalleştirildi. | Veri dönüşümü | DOĞRU | `retina-ai-v2/src/dataset.py:37` |
| 23 | Eğitim kırpması ölçek aralığı 0,85–1,00 idi. | Veri dönüşümü | DOĞRU | `retina-ai-v2/src/dataset.py:44` |
| 24 | Yatay çevirme 0,5, döndürme ±15° idi. | Veri dönüşümü | DOĞRU | `retina-ai-v2/src/dataset.py:45-46` |
| 25 | Renk değişimi 0,2/0,2/0,1 idi. | Veri dönüşümü | DOĞRU | `retina-ai-v2/src/dataset.py:47` |
| 26 | Dikey çevirme, Mixup ve CutMix kullanılmadı. | Veri dönüşümü/eğitim kodu | DOĞRU | Eğitim zinciri yalnız `dataset.py:43-49`; karıştırma yoktur. |
| 27 | ImageNet başlangıçlı B0/B3 sınıflandırıcıları dropout+5 doğrusal çıktıydı. | Model kodu/yapılandırma | DOĞRU | `retina-ai-v2/src/model.py:5-23`; `config_gpu.yaml:6,17` |
| 28 | B0 giriş boyutu 384×384'tü. | B0 yapılandırması | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:5` |
| 29 | B0 dropout değeri 0,300'dü. | B0 yapılandırması | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:18` |
| 30 | B0 öğrenme oranı ve ağırlık azalması 0,0003/0,00001'di. | B0 yapılandırması | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:22-23` |
| 31 | B0 batch/epoch/sabır değerleri 24/25/5'ti. | B0 yapılandırması | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:8,21,24` |
| 32 | B0 ısınma ve omurga dondurma süreleri ikişer epoch'tu. | B0 yapılandırması | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:27-28` |
| 33 | B3 giriş boyutu 448×448 ve dropout 0,400'dü. | B3 yapılandırması | DOĞRU | `retina-ai-v2/configs/config_b3_ordinal.yaml:5,18` |
| 34 | B3 öğrenme oranı ve ağırlık azalması 0,0002/0,0001'di. | B3 yapılandırması | DOĞRU | `retina-ai-v2/configs/config_b3_ordinal.yaml:22-23` |
| 35 | B3 batch/epoch/sabır değerleri 16/20/4'tü. | B3 yapılandırması | DOĞRU | `retina-ai-v2/configs/config_b3_ordinal.yaml:8,21,24` |
| 36 | B3 ısınma ve omurga dondurma süreleri birer epoch'tu. | B3 yapılandırması | DOĞRU | `retina-ai-v2/configs/config_b3_ordinal.yaml:28-29` |
| 37 | Eğitim sınıf ağırlığı, zamanlayıcı ve karma hassasiyet kullandı. | Eğitim kodu/yapılandırma | DOĞRU | `retina-ai-v2/src/train.py:101-110` |
| 38 | En yüksek doğrulama QWK kontrol noktası saklandı. | Eğitim kodu/yapılandırma | DOĞRU | `config_gpu.yaml:20`; `train.py:122-131` |
| 39 | Sınıf ağırlığı αc=N/(C×nc) olarak hesaplandı. | Eğitim kodu | DOĞRU | `retina-ai-v2/src/train.py:40-43` |
| 40 | Ağırlıklı çapraz entropi formülü uygulamayla uyumluydu. | Eğitim kodu | DOĞRU | `retina-ai-v2/src/train.py:101-104`; ağırlıklı `CrossEntropyLoss` |
| 41 | B3 kaybına 1,0 ağırlıklı SmoothL1 eklendi. | Eğitim kodu/yapılandırma | DOĞRU | `config_b3_ordinal.yaml:26`; `train.py:32-36` |
| 42 | Beklenen derece Σpk×k olarak hesaplandı. | Eğitim kodu | DOĞRU | `retina-ai-v2/src/train.py:30,35` |
| 43 | TTA özgün ve yatay çevrilmiş olasılıkların ortalamasıydı. | Topluluk kodu | DOĞRU | `retina-ai-v2/src/ensemble.py:38-46,103` |
| 44 | Üç B0, iki B3 ve beş model aynı yöntemle birleştirildi. | Topluluk çıktısı/kodu | DOĞRU | `ensemble_sonuc_messidor.json:128,183,238`; `ensemble.py:103` |
| 45 | Eşiksiz tahmin en yüksek olasılıklı sınıftı. | Topluluk kodu | DOĞRU | `retina-ai-v2/src/ensemble.py:109-110` |
| 46 | Eşik araması 0,5/1,5/2,5/3,5'ten başladı. | Topluluk kodu | DOĞRU | `retina-ai-v2/src/ensemble.py:76-79` |
| 47 | Üç turda ±0,5 aralıkta 41 aday tarandı. | Topluluk kodu | DOĞRU | `retina-ai-v2/src/ensemble.py:80-86` |
| 48 | Eşikler doğrulama QWK'sine göre güncellendi. | Topluluk kodu | DOĞRU | `retina-ai-v2/src/ensemble.py:79-86,107` |
| 49 | B0×3 eşikleri 0,725/1,575/2,225/3,175'ti. | Topluluk sonucu | DOĞRU | `ensemble_sonuc_messidor.json:153-159` |
| 50 | B3×2 eşikleri 0,750/1,425/2,175/2,975'ti. | Topluluk sonucu | DOĞRU | `ensemble_sonuc_messidor.json:208-214` |
| 51 | Beş model eşikleri 0,725/1,500/2,100/3,000'dı. | Topluluk sonucu | DOĞRU | `ensemble_sonuc_messidor.json:263-269` |
| 52 | QWK formülünde karesel ağırlık kullanıldı. | Ölçüm kodu | DOĞRU | `retina-ai-v2/src/utils.py:65-67`; `weights="quadratic"` |
| 53 | Makro-F1 ağırlıksız sınıf F1 ortalamasıydı. | Ölçüm kodu | DOĞRU | `retina-ai-v2/src/utils.py:67`; `average="macro"` |
| 54 | Sevk edilebilir DR y≥2 ve p2+p3+p4'tü. | Ölçüm kodu | DOĞRU | `retina-ai-v2/src/utils.py:76-81` |
| 55 | Derece MAE formülü uygulamayla uyumluydu. | Ölçüm kodu | DOĞRU | `retina-ai-v2/src/utils.py:68` |
| 56 | Çok sınıflı Brier formülü uygulamayla uyumluydu. | Ölçüm kodu | DOĞRU | `retina-ai-v2/src/utils.py:42-45` |
| 57 | ECE en yüksek olasılığı ve 15 eşit kutuyu kullandı. | Ölçüm kodu/yapılandırma | DOĞRU | `retina-ai-v2/src/utils.py:48-59`; `config_gpu.yaml:34` |
| 58 | Hasta bootstrap'ı 1.000 kez yapıldı. | Ölçüm kodu/yapılandırma | DOĞRU | `retina-ai-v2/src/utils.py:109-123`; `config_gpu.yaml:33` |
| 59 | QWK, makro-F1 ve AUC için %2,5/%97,5 yüzdelikleri alındı. | Ölçüm kodu | DOĞRU | `retina-ai-v2/src/utils.py:115-131` |
| 60 | Grad-CAM son evrişim gradyanlarından kanal ağırlıkları üretti [15]. | [15] = e10.txt; Grad-CAM kodu | DOĞRU | “gradients…final convolutional layer”; `gradcam.py:17-34` |
| 61 | [15] doğru olarak Selvaraju vd. Grad-CAM kaynağını gösterdi. | e10.txt/kaynakça | DOĞRU | `e10.txt:1`: “TITLE: Grad-CAM… AUTHORS: Selvaraju…” |
| 62 | Model 5 olasılık, 1×3×384×384 girdi ve opset 17 ile dışa aktarıldı. | Dışa aktarma kodu/B0 yapılandırması | DOĞRU | `export_onnx.py:14-26`; `config_gpu.yaml:5-6` |
| 63 | CPU olasılıkları rtol=10⁻³, atol=10⁻⁴ ile karşılaştırıldı. | Dışa aktarma kodu | DOĞRU | `retina-ai-v2/src/export_onnx.py:27-30` |

Toplam: 63 cümle; DOĞRU: 62; YANLIŞ: 1; DESTEKSİZ: 0; KAYNAK YOK: 0.
