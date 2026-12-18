## 1. Giriş — Kaynak Denetimi

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (kaynaktan kısa alıntı ≤20 kelime veya dosya:satır) |
|---:|---|---|---|---|
| 1 | DR, diyabete bağlı ilerleyici retinal mikrovasküler komplikasyondur. | Atıf yok; ref4 | DESTEKSİZ | ref4 yalnız “one of the most common microvascular complications of diabetes mellitus” demektedir; “ilerleyici retinal hasar” bölümü desteklenmiyor. |
| 2 | Uluslararası ölçek DR'yi beş düzeyde ele alır. | [1] | DESTEKSİZ | ref1 yalnız “International Clinical Disease Severity Scale for DR” ifadesini içeriyor; beş düzeyi ve adlarını vermiyor. |
| 3 | Bu düzeyler nominal değil, sıralıdır. | Atıf yok | DESTEKSİZ | İndirilen kaynaklara veya sistem dosyalarına dayalı kanıt gösterilmemiştir. |
| 4 | PDR→şiddetli NPDR ile PDR→DR yok hatalarının maliyeti eşit değildir. | Atıf yok | DESTEKSİZ | Hata maliyetlerinin eşit olmadığına ilişkin kaynak veya tanımlı maliyet işlevi yoktur. |
| 5 | Otomatik fundus analizi geniş toplulukların taranmasını destekleyebilir. | ref3 | DOĞRU | “increase the coverage of nation-wide screening programs” |
| 6 | Gulshan: 128.175 görüntü; EyePACS-1/Messidor-2 ROC-AUC 0,991/0,990. | [2] | DOĞRU | “trained ... 128 175 retinal images”; “0.991 ... EyePACS-1 and 0.990 ... Messidor-2” |
| 7 | Gulshan'ın görevi beş sınıflı evrelemeden farklı, ikili bir görevdir. | [2]; ref3 | DOĞRU | ref2: “detecting referable diabetic retinopathy”; ref3: “simplified binary classification task” |
| 8 | İkili ROC-AUC ile beş sınıflı QWK/makro-F1 doğrudan karşılaştırılmamalıdır. | Atıf yok | DESTEKSİZ | Ölçütlerin doğrudan karşılaştırılamayacağına ilişkin kaynak gösterilmemiştir. |
| 9 | Beş sınıflı derecelendirmede üç temel sorun öne çıkar. | [3,4,6] | DESTEKSİZ | Kaynaklar bu üçlü sınıflandırmayı “üç temel sorun” olarak kurmuyor. |
| 10 | EyePACS/APTOS'ta DR yok çoğunluk; şiddetli NPDR/PDR azdır. | [3,4,6] | DESTEKSİZ | ref4 azınlık sınıfları destekler; iki veri kümesi için “DR yok çoğunluk” iddiası verilen metinlerde doğrulanmıyor. |
| 11 | Aynı hastanın iki gözünü farklı bölümlere koymak veri sızıntısı doğurabilir. | [3,4,6] | DESTEKSİZ | İlgili indirilen metinlerde bu veri sızıntısı iddiasına doğrudan destek bulunamadı. |
| 12 | Kamera, çözünürlük, aydınlatma, popülasyon ve etiketleme farkları dağılım kaymasına neden olur. | [3,4,6] | DESTEKSİZ | ref4 “image quality and distribution shifts” der; sıralanan tüm nedenleri kuran doğrudan destek yoktur. |
| 13 | Çalışma, yeni mimariden ziyade tekrarlanabilir deney hattı amaçlar. | Sistem kodu ve yapılandırma | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:1-34`; mimari `efficientnet_b0`, tohum ve değerlendirme ayarları kayıtlıdır. |
| 14 | Sistem hasta-bazlı bölme, sınıf ağırlığı, QWK seçimi ve çok yönlü test kullanır. | Sistem kodu ve yapılandırma | DOĞRU | `prepare_data.py:77-98`; `train.py:81-94`; `config_gpu.yaml:20,25`; `evaluate.py:112-128` |

Not: `split_manifest.csv` üzerinde yapılan denetimde birden fazla bölüme düşen hasta sayısı 0'dır.
