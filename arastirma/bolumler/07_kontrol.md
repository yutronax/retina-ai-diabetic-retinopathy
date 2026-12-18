## 6. Sınırlamalar ve Gelecek Çalışmalar — Kaynak Denetimi

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (kaynaktan kısa alıntı ≤20 kelime veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Kaggle dağıtımında hasta kimliği ve kaynak kökeni eksiksiz doğrulanmalıdır. | Proje kodu / kaynak yok | DESTEKSİZ | `src/prepare_data.py:52-55` kimliği yalnız dosya adından çıkarır; kaynak kökeni denetimi yoktur. |
| 2 | Kimlik bulunamazsa bölme durur; eşleme doğruluğu ayrıca denetlenmelidir. | Proje kodu | DOĞRU | `configs/config_gpu.yaml:2-3`; `src/prepare_data.py:106-110` |
| 3 | Dengelenmiş türev veri kümesi tekrar ve bölmeler arası sızıntı için incelenmelidir. | Kaynak yok | DESTEKSİZ | Türev veri kümesinin oluşturulmasına ilişkin doğrulanabilir kaynak veya deney raporu verilmemiştir. |
| 4 | Girdi çözünürlüğü 224×224'tür ve küçük lezyonları korumayabilir. | Proje yapılandırması | YANLIŞ | `configs/config_gpu.yaml:5` girdi boyutunu 384 olarak tanımlar. |
| 5 | Gelecekte 384 veya 512 piksel aynı bölmeyle karşılaştırılmalıdır. | Kaynak / deney yok | DESTEKSİZ | `configs/config_gpu.yaml:5` yalnız 384 ayarını gösterir; karşılaştırma sonucu yoktur. |
| 6 | Yüksek çözünürlüğün hesaplama maliyeti ve aşırı uyum riski birlikte değerlendirilmelidir. | Kaynak yok | DESTEKSİZ | Bölümde bu ilişkiyi destekleyen atıf veya proje deneyi bulunmamaktadır. |
| 7 | Uygulamada siyah kenar kırpma, aydınlatma düzeltmesi, Ben Graham veya CLAHE yoktur. | Proje kodu / yapılandırması | YANLIŞ | `configs/config_gpu.yaml:10-14`; `src/preprocess.py:32-58,81-88` |
| 8 | Bu ön işlemler temel RGB hattına karşı tek tek ablasyonla sınanmalıdır. | Kaynak / deney yok | DESTEKSİZ | Ablasyon sonucu veya bu öneriyi dayandıran bir atıf verilmemiştir. |
| 9 | Çoklu-seed tekrarı üç seed ile sınırlıdır. | Proje metrikleri | DOĞRU | `outputs/logs/metrics.json`; `outputs/seeds/test_123.json`; `outputs/seeds/test_456.json` |
| 10 | Daha geniş tekrar ve çapraz doğrulama varyans tahminini güçlendirmelidir. | Kaynak / deney yok | DESTEKSİZ | Projede üç seed sonucu vardır; çapraz doğrulama karşılaştırması yoktur. |
| 11 | Sistem beş çıkışlı nominal çapraz entropi kullanır. | Proje kodu / yapılandırması | DOĞRU | `configs/config_gpu.yaml:6-7`; `src/model.py:10-13`; `src/train.py:81-82` |
| 12 | Ordinal regresyon, CORAL veya derece-duyarlı kayıplar aynı omurga ve bölmeyle karşılaştırılabilir. | Kaynak / deney yok | DESTEKSİZ | Bu yöntemlere ilişkin atıf, uygulama veya karşılaştırma sonucu verilmemiştir. |
| 13 | Bu yöntemlerin yararı QWK, nadir sınıf duyarlılığı ve kalibrasyonla incelenmelidir. | Kaynak / deney yok | DESTEKSİZ | Önerilen yöntemlere ait proje ölçümü bulunmamaktadır. |
| 14 | Bağımsız dış doğrulama yoktur. | Proje kodu / metrikleri | YANLIŞ | `src/external_eval.py:1`; `outputs/external/metrics_uyumlu.json:1-7` |
| 15 | APTOS, Messidor-2, IDRiD veya DeepDRiD'de değerlendirme yapılmalıdır. | Proje metrikleri / kaynak yok | YANLIŞ | APTOS zaten değerlendirilmiştir: `outputs/external/metrics_uyumlu.json:1-7`. Diğerleri için destek yoktur. |
| 16 | Sonuçlar cihaz, merkez, kalite ve demografik alt gruplara ayrılmalıdır. | [9] / proje çıktıları | DESTEKSİZ | Mevcut metrik dosyalarında bu alt grup alanları veya ayrıştırılmış sonuçlar yoktur. |
| 17 | Etiketler uyumsuzsa beş sınıf zorlanmamalı, uyumlu ikili görev tanımlanmalıdır. | Kaynak yok | DESTEKSİZ | Proje APTOS'u beş sınıfla değerlendirir: `src/external_eval.py:34-36,53`. Öneriye dayanak verilmemiştir. |
| 18 | Sistem kalite kontrol modülü veya açıklanabilirlik çıktısı içermez. | Proje kodu | YANLIŞ | Grad-CAM çıktısı vardır: `src/gradcam.py:23-35,40-53`; kalite sınıflandırıcısı yoktur. |
| 19 | Gradable/ungradable, Grad-CAM/Integrated Gradients ve IDRiD maskeleri araştırılabilir. | Proje kodu / kaynak yok | DESTEKSİZ | Grad-CAM zaten uygulanmıştır: `src/gradcam.py:23-35`; diğer öneriler için kanıt verilmemiştir. |
| 20 | Açıklama haritaları klinik kanıt değil, hata analizi aracı olarak kullanılmalıdır. | Kaynak yok | DESTEKSİZ | Bölümde bu kullanım sınırını destekleyen atıf bulunmamaktadır. |
| 21 | Tek merkezli retrospektif testlerden klinik kullanım çıkarımı yapılamaz. | [9], [11], [13] | DOĞRU | [11]: “clinical performance testing must evaluate performance under anticipated conditions”; `ref11.txt:595`. |
| 22 | Klinik hedef; prospektif değerlendirme, temsil, iş akışı, gözetim, koruma, önyargı ve düzenleme paketleri gerektirir. | [9], [11]–[13] | DESTEKSİZ | [12] indirilen metin bir 429 hata sayfasıdır; diğer kaynaklar cümlenin tüm bileşenlerini birlikte desteklemez. |

Denetim ilkesi: Birleşik cümlelerde bütün alt iddialar doğrulanmadıkça **DOĞRU** verilmemiştir. Gelecek çalışma önerileri, bir kaynak veya proje deneyiyle dayandırılmadığında **DESTEKSİZ** sayılmıştır.
