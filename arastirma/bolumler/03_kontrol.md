## 2. Mevcut Yöntemler — Kaynak Denetimi

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (kaynaktan kısa alıntı ≤20 kelime veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Klasik fundus analizinde kırpma, normalizasyon ve kontrast artırma kullanılmıştır. | [10] | DESTEKSİZ | “illumination correction and contrast enhancement”; retinal alan belirleme ve siyah kenar kırpma bu kaynakta gösterilmiyor. |
| 2 | Yeşil kanal, histogram eşitleme ve CLAHE kullanılmıştır. | [10] | DOĞRU | “CLAHE on the green component of RGB space”; “histogram specification technique was used”. |
| 3 | Ben Graham yöntemi siyah alanı kırpar ve Gaussian arka planı görüntüden çıkarır. | Sistem kodu | DOĞRU | `retina-ai-v2/src/preprocess.py:32-47`, `retina-ai-v2/src/preprocess.py:83-86`. |
| 4 | CLAHE bütün fundus sınıflandırmalarında evrensel yarar sağlamaz. | [10], [14] | DESTEKSİZ | [10] damar segmentasyonunu inceliyor; evrensel sınıflandırma yararına ilişkin karşılaştırma vermiyor. |
| 5 | Ön işlemler RGB hattına karşı kontrollü ablasyonlarla sınanmalıdır. | [10], [14] | DESTEKSİZ | [10] böyle bir sınıflandırma ablasyonu gerekliliği bildirmiyor. |
| 6 | Klasik yöntemler yorumlanabilir, fakat ayrı segmentasyon, özellik ve sınıflandırma tasarımı gerektirir. | Atıf yok | DESTEKSİZ | Verilen kaynaklardan birine bağlanmamış genelleyici yöntem iddiası. |
| 7 | Kamera ve kalite değişimleri el yapımı özelliklerin aktarımını güçleştirir. | Atıf yok | DESTEKSİZ | Verilen kaynaklardan birine bağlanmamış aktarılabilirlik iddiası. |
| 8 | CNN'ler uçtan uca temsil öğrenmesi nedeniyle DR analizinde yaygınlaşmıştır. | Atıf yok | DESTEKSİZ | Cümlede kaynak yok; verilen bölüm atıfları bu nedensel genellemeyi açıkça desteklemiyor. |
| 9 | ResNet, DenseNet ve EfficientNet çoğunlukla ImageNet ağırlıklarıyla ince ayarlanır. | Atıf yok | DESTEKSİZ | [5] farklı ön-eğitim düzenleri içeriyor; “çoğunlukla” genellemesini kanıtlamıyor. |
| 10 | Transfer öğrenme, az etiketli veride sıfırdan eğitime göre uygulanabilir başlangıçtır. | Atıf yok | DESTEKSİZ | Verilen kaynaklara bağlanmış doğrudan karşılaştırma yok. |
| 11 | EfficientNet derinlik, genişlik ve çözünürlüğü bileşik ölçekler. | [5] | DOĞRU | “method to scale depth, width, and image resolution”. |
| 12 | Chilukoti ve ark. EyePACS'ten APTOS ve Messidor-2'ye aktarımda 0,967 ve 0,944 QWK bildirmiştir. | [5] | DOĞRU | “Aptos Eyepacs Yes ... 0.967”; “Messidor2 Eyepacs Yes ... 0.944”. |
| 13 | Bu QWK değerleri evrensel performans değerleri değildir. | Atıf yok | DESTEKSİZ | Kaynakta bu yorum veya değişkenler arası karşılaştırma yok. |
| 14 | CNN çalışmalarında çok ölçekli birleştirme, dikkat, topluluk ve lezyon odaklı başlıklar kullanılır. | [4], [5] | DOĞRU | [4]: “multi-scale residual network and cross-attention”; “multi-view lesion attention network”; [5]: “ensemble strategy”. |
| 15 | Ordinal regresyon, kümülatif eşik ve QWK uyumlu kayıplar araştırılmaktadır. | Atıf yok | DESTEKSİZ | [4] ve [5], üç yaklaşımın birlikte kullanıldığına dair doğrudan kanıt sunmuyor. |
| 16 | Bu alternatifler mevcut sistemde uygulanmamıştır. | Sistem kodu | DOĞRU | `retina-ai-v2/src/train.py:82`; `retina-ai-v2/src/evaluate.py:109`. |
| 17 | ViT görüntüyü yama dizileriyle işleyerek uzun menzilli ilişkileri modeller. | Atıf yok | DESTEKSİZ | Verilen kaynaklardan birine bağlanmamış mimari iddiası. |
| 18 | Swin Transformer kaydırılmış pencere dikkatiyle yerel ve geniş bağlamı kullanır. | Atıf yok | DESTEKSİZ | Verilen kaynaklardan birine bağlanmamış mimari iddiası. |
| 19 | Swin-Tiny ve EVA-02 küçük retinal lezyonları temsil edebilir. | [14] | KAYNAK YOK | ref14 gerçek kaynak değil; `ref14.txt` bulunmuyor. |
| 20 | Retinal temel modeller öz-gözetimli ön eğitimi etiketsiz retinal veriye taşır. | [14] bağlamı | KAYNAK YOK | ref14 gerçek kaynak değil; doğrulanabilir indirilen metin yok. |
| 21 | RETFound MAE, Global RETFound DINOv2 benzeri yöntemlerle ilişkilidir. | [14] | KAYNAK YOK | ref14 gerçek kaynak değil; doğrulanabilir indirilen metin yok. |
| 22 | Bu modeller daha az etiketli veriyle uyarlanabilir. | [14] bağlamı | KAYNAK YOK | ref14 gerçek kaynak değil; doğrulanabilir indirilen metin yok. |
| 23 | Büyük ViT'ler Colab/CPU deneylerinde bellek ve hesaplama engeli oluşturabilir. | Atıf yok | DESTEKSİZ | Donanım gereksinimini ölçen kaynak veya proje ölçümü verilmemiş. |
| 24 | Mevcut çalışmada ViT veya retinal temel model uygulanmamıştır. | Sistem kodu | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:14-16`; `retina-ai-v2/src/model.py:5-32`. |
| 25 | Ticari sistemlerin çoğu beş sınıf yerine sevk edilebilir DR saptar. | Atıf yok | DESTEKSİZ | [11] yalnız IDx-DR'yi kapsar; ticari sistemlerin çoğunluğunu göstermez. |
| 26 | IDx-DR'nin sonraki adı LumineticsCore'dur. | [11] | DESTEKSİZ | [11] IDx-DR'yi belgeler; sonraki ürün adını belirtmez. |
| 27 | FDA sistemi tanısız diyabetli yetişkinlerde Topcon NW400 ile mtmDR için değerlendirmiştir. | [11] | DOĞRU | “adults ... not been previously diagnosed”; “Topcon NW400”; “more than mild DR”. |
| 28 | Düzeltilmiş duyarlılık %87,2, özgüllük %90,7, görüntülenebilirlik %96,1'dir. | [11] | DOĞRU | “87.2%”; “90.7%”; “819/852 ... 96.1%”. |
| 29 | EyeArt ve AEYE-DS otonom sistemlerdir. | [14] | KAYNAK YOK | ref14 gerçek kaynak değil; doğrulanabilir indirilen metin yok. |
| 30 | Bu ürünlerin kullanım, kamera ve düzenleme koşulları beş sınıf yetkisi değildir. | [11], [14] bağlamı | DESTEKSİZ | [11] yalnız IDx-DR kullanımını sınırlar; çoğul ürün karşılaştırması yok. |
| 31 | Kalitesiz görüntüde yeniden çekim/yönlendirme, tek skorun yetersizliğini gösterir. | [11] bağlamı | DESTEKSİZ | [11] “insufficient quality” çıktısını tanımlar; cümlenin sonucu yazar yorumudur. |

Not: Bir cümlenin yalnız bir bölümünün doğrulanması, cümlenin tamamını **DOĞRU** saymak için yeterli kabul edilmemiştir.
