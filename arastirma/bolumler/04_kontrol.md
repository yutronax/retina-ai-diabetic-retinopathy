## 3. Mevcut Yöntemlerin Eksiklikleri — kaynak denetimi

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (kaynaktan kısa alıntı ≤20 kelime veya dosya:satır) |
|---:|---|---|---|---|
| 1 | EyePACS ve benzeri kümelerde aynı hastanın iki gözü bulunabilir. | [6] | DOĞRU | “left and right eyes from each patient” |
| 2 | Görüntü düzeyinde rastgele bölme iki gözü farklı bölümlere atayabilir. | [6] | DOĞRU | [6] her hastadan sağ ve sol göz bulunduğunu bildirir; rastgele görüntü atamasının doğrudan olası sonucudur. |
| 3 | Hastaya özgü özellikler test performansını yapay yükseltebilir. | — | DESTEKSİZ | Verilen kaynaklarda bu nedensel sonuç doğrudan gösterilmiyor. |
| 4 | Eğitim, doğrulama ve test hasta kimliği bakımından ayrık olmalıdır. | [11] | DOĞRU | “must not assume statistical independence without adequate justification” |
| 5 | Kimlik yoksa rastgele görüntü bölmesi metodolojik tavizdir ve raporlanmalıdır. | — | DESTEKSİZ | Verilen kaynaklarda bu niteleme ve raporlama gereği bulunamadı. |
| 6 | Dosya adı, metadata veya eşleme tablosu kullanılmalıdır. | — | DESTEKSİZ | Verilen kaynaklarda bu yöntem önerisi bulunamadı. |
| 7 | Baskın sınıf ve doğruluk optimizasyonu azınlık evrelerini ihmal edebilir. | [5] | DOĞRU | “they can be higher even when not all stages of DR are detected” |
| 8 | Az şiddetli/PDR örneği eğitimi kararsızlaştırır ve tahmin belirsizliğini genişletir. | — | DESTEKSİZ | Verilen kaynaklarda iki sonuç birlikte desteklenmiyor. |
| 9 | Ağırlıklı kayıp, dengeli örnekleme ve focal loss çözümdür; birlikte kullanım katkıyı belirsizleştirir. | — | DESTEKSİZ | Verilen kaynaklarda bu bileşik yöntem iddiası bulunamadı. |
| 10 | Doğruluk, dengesiz DR verisinde yanıltıcı olabilir. | [5] | DOĞRU | “metrics such as accuracy… are inappropriate” |
| 11 | Doğruluk beş derecenin sıralı yapısını dikkate almaz. | [5] | DOĞRU | QWK “considers the difference between the actual and target labels” |
| 12 | QWK uzaklığı karesel cezalandırır ve birincil ölçüt olarak uygundur. | [5] | DOĞRU | “We use Quadratic Weighted Kappa (QWK) as the primary DR classification metric” |
| 13 | QWK tek başına yeterli değildir. | — | DESTEKSİZ | Verilen kaynaklarda bu hüküm doğrudan kurulmadı. |
| 14 | Makro-F1, sınıf duyarlılığı/özgüllüğü, MAE ve ROC-AUC birlikte verilmelidir. | — | DESTEKSİZ | Verilen kaynaklarda bu zorunlu ölçüt listesi bulunamadı. |
| 15 | İkili ROC-AUC için pozitif olgu tanımı açıkça belirtilmelidir. | [3] | DOĞRU | [3], rDR’yi “beyond the mild stage (≥ moderate)” olarak açıkça tanımlar. |
| 16 | Aynı veri kümesindeki test başarısı farklı merkezlere genellenebilirliği kanıtlamaz. | [5] | DOĞRU | “generalizability to various data sets… and clinical settings remains unclear” |
| 17 | EyePACS, APTOS, Messidor-2, IDRiD ve DeepDRiD birçok yönden farklıdır. | [3,6–8] | KAYNAK YOK | ref7 indirilememiştir; verilen metinlerle bütün veri kümelerini kapsayan karşılaştırma doğrulanamadı. |
| 18 | Sistem, model seçimine katılmamış bağımsız bir veri kümesinde değerlendirilmelidir. | [5] | DOĞRU | “Further evaluation on more diverse real-world datasets” |
| 19 | Isı haritaları/attention görselleri etkili bölgeleri inceletebilir. | [3] | DOĞRU | “heatmaps that highlight the regions where the lesions are located” |
| 20 | Grad-CAM tek başına klinik açıklama veya güvenilirlik kanıtı değildir. | — | DESTEKSİZ | Verilen kaynaklarda Grad-CAM hakkında bu sınırlandırma bulunamadı. |
| 21 | İlgisiz ipuçlarına yönelim uzman incelemesiyle değerlendirilmelidir. | — | DESTEKSİZ | Verilen kaynaklarda bu uzman incelemesi gereği bulunamadı. |
| 22 | Derecelendirilemez görüntüler için kalite mekanizması olmaması önemli eksikliktir. | — | DESTEKSİZ | “önemli bir eksiklik” değerlendirmesi verilen kaynaklarda yok. |
| 23 | DeepDRiD, kalite tahminini DR derecelendirmesiyle birlikte ele almanın önemini gösterir. | [6] | YANLIŞ | Kaynak daha dar biçimde “image quality assessment can be used as a further target” der. |
| 24 | Kamera renk üretimi, görüş alanı ve çözünürlük farkları performansı etkileyebilir. | [3] | DOĞRU | “different resolutions, lighting conditions and view points… may vary between different retinal cameras” |
| 25 | Prevalans, eşlik eden bozukluklar ve demografi veri dağılımını değiştirir. | — | DESTEKSİZ | Verilen kaynaklarda bu üçlü iddia birlikte doğrulanmadı. |
| 26 | Tek merkezli veya tek cihazlı test bu değişkenliği kapsamaz. | — | DESTEKSİZ | Verilen kaynaklarda bu genelleme doğrudan kurulmadı. |
| 27 | Düzenleyici karar belirli kamera ve hedef popülasyonla sınırlandırılmıştır. | [11] | DOĞRU | ref11.txt:113; ref11.txt:237-240 |

Not: Özgün bölümde projeye ait sonuç sayısı veya sonuç tablosu bulunmadığından metrik dosyalarıyla doğrulanacak bir cümle yoktur.
