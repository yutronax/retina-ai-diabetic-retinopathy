## 5. Deney Düzeni ve Sonuçlar — Kaynak Denetimi

Denetimde bileşik cümlelerdeki bağımsız yöntem ve sonuç iddiaları ayrı satırlarda değerlendirilmiştir. Dosya ve satır numaraları depo köküne göredir. Tablolardaki aynı kaynağa dayanan satırlar tek denetim birimi olarak gruplanmıştır.

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (kaynaktan kısa alıntı ≤20 kelime veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Deney hasta bazlı %70/%15/%15 bölme ile tasarlandı. | Kod, manifest | DOĞRU | `retina-ai-v2/src/prepare_data.py:90-103`; manifest: 24.855/4.969/4.968 görüntü |
| 2 | Rastgele seed 42 olarak sabitlendi. | Yapılandırma | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:1` |
| 3 | Eğitimde çevrim içi artırma kullanıldı. | Kod | DOĞRU | `retina-ai-v2/src/dataset.py:40-50` |
| 4 | Sınıf ağırlıklı çapraz entropi kullanıldı. | Kod, yapılandırma | DOĞRU | `retina-ai-v2/src/train.py:81-82`; `config_gpu.yaml:25` |
| 5 | Model seçimi doğrulama QWK'sine göre yapıldı. | Kod, yapılandırma | DOĞRU | `retina-ai-v2/src/train.py:92-106`; `config_gpu.yaml:20` |
| 6 | Testte QWK, makro-F1, sevk edilebilir DR AUC ve tamamlayıcı ölçütler hesaplandı. | Kod, metrik | DOĞRU | `retina-ai-v2/src/utils.py:63-81`; `outputs/logs/metrics.json` |
| 7 | Hazır testte 3.374 hastanın 2.822'si eğitimde de vardı. | Sızıntı analizi | DOĞRU | `outputs/analiz/sizinti_analizi.json`: `test_hasta_trainde_de: 2822` |
| 8 | Hazır test görüntülerinin 3.365/4.971'i artırma kopyasıydı. | Sızıntı analizi | DOĞRU | `outputs/analiz/sizinti_analizi.json`: test `aug_kopya: 3365` |
| 9 | Kimlik çıkarımıyla 10.314 hasta üzerinde yeni grup bölmesi yapıldı. | Sızıntı analizi, kod | DOĞRU | `sizinti_analizi.json`: train `hasta: 10314`; `prepare_data.py:52-55,90-103` |
| 10 | Yeni bölmede train–test hasta kesişimi sıfırdır. | Sızıntı analizi | DOĞRU | `sizinti_analizi.json`: `ortusme_train_test: 0` |
| 11 | Hazır bölme başarımları iyimser yanlı olmaya açıktır. | — | DESTEKSİZ | Sızıntı varlığı ölçülmüş; başarımdaki yanlılığın büyüklüğü karşılaştırmalı deneyle ölçülmemiştir. |
| 12 | Eğitim RTX 4060 Laptop GPU (8 GB) üzerinde yapıldı. | Eğitim günlüğü | DESTEKSİZ | `outputs/egitim_gpu.log:1` yalnızca `device: cuda` kaydını içerir. |
| 13 | EfficientNet-B0, 384 px, kırpma, Ben Graham, AMP, cosine LR, iki epoch ısınma/dondurma kullanıldı. | Kod, yapılandırma | DOĞRU | `config_gpu.yaml:7-29`; `src/train.py:62-88`; `src/model.py:5-14` |
| 14 | En yüksek doğrulama QWK'si 4. epoch'ta 0,779; erken durdurma 9. epoch'ta oldu. | Eğitim geçmişi | DOĞRU | `outputs/logs_gpu/history.json`; `outputs/egitim_gpu.log:4016,9889-9890` |
| 15 | Testte 4.968 görüntü ve hasta-bootstrap %95 GA kullanıldı. | Manifest, kod | DOĞRU | `split_manifest.csv`: test=4.968; `src/evaluate.py:114-118` |
| 16 | Ana test sonuçları tablosundaki değerler doğrudur. | Metrikler | YANLIŞ | Accuracy sınıf destekleri ve recall değerlerinden 0,604 hesaplanır; özgün tabloda 0,605 yazılmıştır. Diğer değerler doğrudur. |
| 17 | Brier 0,534 ve ECE 0,066'dır. | Metrikler | DOĞRU | `outputs/logs/metrics.json` |
| 18 | Sınıf bazlı tablodaki precision, recall, özgüllük, F1, AUC ve destek değerleri doğrudur. | Sınıf metrikleri | DOĞRU | `outputs/logs/per_class.csv` |
| 19 | En düşük F1 değerleri Mild ve Moderate sınıflarındadır. | Sınıf metrikleri | DOĞRU | `per_class.csv`: Mild 0,524; Moderate 0,493 |
| 20 | Hatalar ağırlıkla komşu derecelerdedir ve QWK–accuracy farkı bunu doğrular. | Şekil/ölçüt yorumu | DESTEKSİZ | Komşuluk payını nicelleştiren bir çıktı yok; ölçüt farkı tek başına bu nedeni kanıtlamaz. |
| 21 | Yeni test bölümü artırma kopyaları içerir ve etkin bağımsız örnek sayısı 4.968'den küçüktür. | Manifest | DOĞRU | `split_manifest.csv` test satırlarında `_aug_` dosyaları bulunur. |
| 22 | Bootstrap hasta düzeyinde yapıldı. | Kod | DOĞRU | `src/evaluate.py:114-118`; `src/utils.py:109-129` |
| 23 | APTOS değerlendirmesi 3.662 görüntüde, 1.805/370/999/193/295 dağılımıyla yapıldı. | Dış metrikler | DOĞRU | `outputs/external/metrics_uyumlu.json` karışıklık matrisi satır toplamları |
| 24 | APTOS seçim sürecine katılmadı ve `mariaherrerot/aptos2019` Kaggle kopyası kullanıldı. | ref7 / yerel çıktılar | DESTEKSİZ | `ref7.txt` indirilememiştir; yerel metrikler veri kökenini veya seçim sürecini kaydetmez. |
| 25 | Eğitim görüntüleri gri/kontrast artırılmış, APTOS görüntüleri ham renklidir. | Kod açıklaması | DESTEKSİZ | `harmonize_external.py:3` eğitim verisini belirtir; APTOS görüntü niteliğini doğrulayan çıktı yoktur. |
| 26 | Uyum işlemi yeşil kanal, retina kırpma, 512 px ve CLAHE kullanır; süreç tahminidir. | Kod | DOĞRU | `src/harmonize_external.py:3-5,18-27` |
| 27 | Ham ve biçim uyumlu APTOS metrikleri tablosu doğrudur. | Dış metrikler | DOĞRU | `outputs/external/metrics_ham.json`; `metrics_uyumlu.json` |
| 28 | Ham girdide model rastgele düzeyine düşer ve biçim değişiminde tamamen çöküşü gösterir. | Dış metrikler | DESTEKSİZ | QWK −0,174 ve AUC 0,539 ölçülmüştür; genelleyici “tamamen çöküş” sonucu doğrudan ölçülmemiştir. |
| 29 | Uyumlu APTOS'ta Mild hiç tahmin edilmedi; belirtilen hata sayıları doğrudur. | Dış metrikler | YANLIŞ | `metrics_uyumlu.json`: Mild sütun toplamı 1, Mild doğru tahmini 0'dır; hata sayıları doğrudur. |
| 30 | Sonuçlar etiketleme/görüntüleme farklarına ve sistematik derece yükseltmeye işaret eder. | — | DESTEKSİZ | Veri kümeleri arası etiketleme farkını sınayan bir analiz bulunmamaktadır. |
| 31 | Dış veride kalibrasyon ve renkli görüntülerle eğitim gelecek çalışma olmalıdır. | — | DESTEKSİZ | Ölçüm değil, öneridir. |
| 32 | Seed 42, 123 ve 456 aynı manifest ile üç kez eğitildi; donanımlar belirtildi. | Metrikler, günlük | DESTEKSİZ | Üç seed çıktısı vardır; aynı manifest ve donanım kökeni çıktılarda tam kaydedilmemiştir. |
| 33 | Çoklu-seed tablosundaki tekil değerler ile ortalama±SS değerleri doğrudur. | Seed metrikleri | DOĞRU | `outputs/logs/metrics.json`; `outputs/seeds/test_*.json`; `outputs/seeds/aptos_*/metrics.json` |
| 34 | QWK/AUC dar aralıkta, ECE seed'e daha duyarlıdır. | Seed metrikleri | DOĞRU | Test QWK 0,777–0,795; AUC 0,908–0,918; ECE 0,066–0,139 |
| 35 | Klinik kullanımda sıcaklık ölçekleme önerilir. | — | DESTEKSİZ | Bu deneyde sıcaklık ölçekleme sınanmamıştır; ifade öneridir. |
| 36 | İlk Kaggle denemesinde sırasız listeleme platforma göre farklı bölme üretti. | Güncel kod | DESTEKSİZ | Güncel kod sıralamayı gösterir (`prepare_data.py:164`); eski çalışmanın kaydı yoktur. |
| 37 | Eski modeller yerel test hastalarını eğitimde gördü ve QWK 0,865 verdi. | — | KAYNAK YOK | 0,865 değerine ait metrik veya eski bölme kaydı bulunmamaktadır. |
| 38 | Sıralama ve sabit manifest ile hata giderildi. | Kod, manifest | DOĞRU | `prepare_data.py:31,164`; `configs/split_manifest.csv` |
| 39 | Aynı seed'in platformlar arasında aynı bölmeyi vermemesi önemli bir tekrarlanabilirlik ayrıntısıdır. | — | DESTEKSİZ | Platformlar arası karşılaştırma çıktısı yoktur; “önemli” değerlendirmedir. |
| 40 | Tam raporda ek grafikler/ölçütler verilmeli; testle hiperparametre seçilmemelidir. | — | DESTEKSİZ | Bulguyu bildiren cümle değil, yöntemsel öneridir. |

Not: 29. satırdaki “Mild sınıfı hiç tahmin edilmemiş” ifadesi, Mild etiketinin bir kez üretülmesi nedeniyle yanlıştır. Doğru ifade, gerçek Mild görüntülerinden hiçbirinin Mild olarak sınıflandırılmadığıdır.
