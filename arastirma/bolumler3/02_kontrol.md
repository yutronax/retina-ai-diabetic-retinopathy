| # | Cümle (kısa) | Kaynak | Durum | Kanıt (≤20 kelime alıntı veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Orta ve üzeri DR, sevk edilebilir DR olarak ikili saptanabilir. | [1] → `ref2.txt` | YANLIŞ | Kaynak RDR'yi “moderate and worse… referable diabetic macular edema, or both” diye tanımlar. |
| 2 | Gulshan: geliştirme ve iki doğrulama kümesinin büyüklükleri ile AUC'leri. | [1] → `ref2.txt` | DOĞRU | `arastirma/kaynaklar/ref2.txt:1` |
| 3 | Abràmoff: 900 kayıt, 819 analiz; %87,2/%90,7/%96,1. | [2] → `e1.txt` | DOĞRU | `arastirma/kaynaklar/e1.txt:1` |
| 4 | CLAHE, aynı doğrulukta damar bölütleme duyarlılığını %5'e kadar artırdı. | [3] → `ref10.txt` | DOĞRU | `arastirma/kaynaklar/ref10.txt:1` |
| 5 | EyePACS: sekiz görüntü, sertifikalı yorum; 120+ nokta ve 34.000+ tarama. | [4] → `e4.txt` | DOĞRU | `arastirma/kaynaklar/e4.txt:1` |
| 6 | EfficientNet derinlik, genişlik ve çözünürlüğü birlikte ölçekler. | [5] → `e9.txt` | DOĞRU | `arastirma/kaynaklar/e9.txt:1` |
| 7 | Chilukoti: yöntem bileşenleri ve 0,901/0,967/0,944 QWK. | [6] → `ref5.txt` | DOĞRU | `arastirma/kaynaklar/ref5.txt:1` |
| 8 | Papadopoulos: Kaggle/Messidor-2 AUC ve 81 IDRiD görüntüsünde AUPRC. | [7] → `ref3.txt` | DOĞRU | `arastirma/kaynaklar/ref3.txt:1` |
| 9 | Ting: AUC, duyarlılık, özgüllük ve on kümedeki AUC aralığı. | [8] → `e7.txt` | DOĞRU | `arastirma/kaynaklar/e7.txt:1` |
| 10 | Voets: EyePACS 0,951 ve Messidor-2 0,853 AUC. | [9] → `e2.txt` | DOĞRU | `arastirma/kaynaklar/e2.txt:1` |
| 11 | RETFound, 1,6 milyon etiketsiz görüntüyle öz-denetimli eğitildi. | [10] → `e3.txt` | DOĞRU | `arastirma/kaynaklar/e3.txt:1` |
| 12 | Ruamviboonsuk: dokuz merkez, 7.651 kişi ve %94,7/%91,4/%95,4. | [11] → `e8.txt` | DOĞRU | `arastirma/kaynaklar/e8.txt:1` |
| 13 | Tablo: Gulshan veri/görev ve AUC özeti. | [1] → `ref2.txt` | DOĞRU | `arastirma/kaynaklar/ref2.txt:1` |
| 14 | Tablo: Abràmoff katılımcı ve üç ölçüt özeti. | [2] → `e1.txt` | DOĞRU | `arastirma/kaynaklar/e1.txt:1` |
| 15 | Tablo: Ting hasta/görüntü sayıları ve üç ölçüt özeti. | [8] → `e7.txt` | DOĞRU | `arastirma/kaynaklar/e7.txt:1` |
| 16 | Tablo: Voets iki veri kümesindeki AUC özeti. | [9] → `e2.txt` | DOĞRU | `arastirma/kaynaklar/e2.txt:1` |
| 17 | Tablo: Papadopoulos AUC ve AUPRC özeti. | [7] → `ref3.txt` | DOĞRU | `arastirma/kaynaklar/ref3.txt:1` |
| 18 | Tablo: Chilukoti üç veri kümesindeki QWK özeti. | [6] → `ref5.txt` | DOĞRU | `arastirma/kaynaklar/ref5.txt:1` |
| 19 | Tablo: Ruamviboonsuk merkez sayısı ve üç ölçüt özeti. | [11] → `e8.txt` | DOĞRU | `arastirma/kaynaklar/e8.txt:1` |
| 20 | DeepDRiD'de aynı hastanın iki gözü vardır; görüntü bölme hasta bağımsızlığı sağlamaz. | [12] → `ref6.txt` | DOĞRU | “left and right eyes from each patient in dual views” |
| 21 | 193 uyuşmazlığın %36/%20/%16'sı belirtilen nedenlerle ilişkiliydi. | [13] → `e5.txt` | DOĞRU | `arastirma/kaynaklar/e5.txt:1` |
| 22 | Beş sınıflı meta-analizde duyarlılık %72,06–%95,19 aralığındaydı. | [14] → `ref4.txt` | DOĞRU | `arastirma/kaynaklar/ref4.txt:1` |
| 23 | Dış veri, cihaz ve iş akışı kayması birlikte gözlendi. | [9], [11] → `e2.txt`, `e8.txt` | DESTEKSİZ | Kaynaklar veri farkını ve iş akışını anlatıyor; cihaz kayması sonucu bildirmiyor. |
| 24 | Çalışma belirtilen veri bölme, model, topluluk, TTA, eşik ve dış doğrulama kapsamındadır. | Kod/yapılandırma/çıktılar | DOĞRU | `retina-ai-v2/src/ensemble.py:99`; `retina-ai-v2/configs/config_b3_ordinal.yaml:11` |
| 25 | QWK, makro-F1, MAE, AUC, Brier ve ECE birlikte raporlandı. | Sistem çıktısı | DOĞRU | `retina-ai-v2/outputs/logs/metrics.json:2` |

Toplam 25 cümle: 23 DOĞRU, 1 YANLIŞ, 1 DESTEKSİZ.
