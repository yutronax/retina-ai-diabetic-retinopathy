| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (≤20 kelime alıntı veya dosya:satır) |
|---:|---|---|---|---|
| 1 | DeepDRiD hasta ve görüntü sayıları; görüntü bölmesi bağımsız değildir | [13] Liu vd.; `ref6.txt` | DOĞRU | “2,000 regular DR images (500 patients) and 256 ultra-widefield images (128 patients)” |
| 2 | Hazır bölmede 2.822 ortak hasta ve 3.365 artırılmış test kopyası vardır | `sizinti_analizi.json` | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:15-21` |
| 3 | Yeni bölme hasta kimliğini grup değişkeni olarak kullanır | `prepare_data.py` | DOĞRU | `retina-ai-v2/src/prepare_data.py:90-98` |
| 4 | Uzlaşı ile çoğunluk kararı arasında 193 uyuşmazlık; %36/%20/%16 neden dağılımı vardır | [14] Krause vd.; `e5_meta.json` | DOĞRU | “193 discrepancies… missing microaneurysm (36%), artifacts (20%), and misclassified hemorrhages (16%)” |
| 5 | Referansa göre QWK uzman 0,82–0,91; hekim 0,80–0,84; algoritma 0,84'tür | [14] Krause vd.; `e5_meta.json` | DOĞRU | “ranged from 0.82 to 0.91, 0.80 to 0.84, and 0.84” |
| 6 | Etiket kaynağı ve uzlaşı, model ölçütünden ayrı değişkenlik kaynağıdır | [14] Krause vd.; `e5_meta.json` | DOĞRU | “Adjudication reduces the errors in DR grading.” |
| 7 | Beş sınıf duyarlılıkları %95,19/%72,06/%84,33/%75,84/%78,82'dir | [15] Yan vd.; `ref4.txt` | DOĞRU | “pooled sensitivities… 95.19%… 72.06%… 84.33%… 75.84%… 78.82%” |
| 8 | Bitişik non-proliferatif derecelerin ayrımı sınıflar arasında değişir | [15] Yan vd.; `ref4.txt` | DOĞRU | “sensitivities… varied significantly across severity levels”; “differentiating between adjacent non-proliferative stages remains… challenge” |
| 9 | Eğitimde ters frekans ağırlıkları; değerlendirmede destek, makro-F1 ve QWK kullanılır | `train.py`; `utils.py` | DOĞRU | `retina-ai-v2/src/train.py:40-43`; `retina-ai-v2/src/utils.py:63-68,85-105` |
| 10 | Doğruluk sınıf uzaklığını ayırmaz; QWK karesel ağırlık kullanır | `utils.py` | DOĞRU | `retina-ai-v2/src/utils.py:63-68` |
| 11 | ROC-AUC eşikten bağımsızdır; duyarlılık ve özgüllük çalışma noktasına bağlıdır | [2] Gulshan vd.; `ref2.txt` | DOĞRU | “evaluated at 2 operating points… one… high specificity and another… high sensitivity” |
| 12 | Sistem QWK, makro-F1, MAE, ROC-AUC, Brier ve ECE üretir | `utils.py`; `evaluate.py` | DOĞRU | `retina-ai-v2/src/utils.py:42-81`; `retina-ai-v2/src/evaluate.py:111-124` |
| 13 | Voets'te farklı EyePACS, tek etiket ve farklı Messidor-2 sürümüyle AUC düşüşü birlikte görülür | [10] Voets vd.; `e2.txt` | YANLIŞ | Kaynak “another distribution” der; ayrı bir Messidor-2 sürümü tanımlamaz. |
| 14 | Tayland çalışması dokuz merkezde gerçek zamanlı sevk ve uzman üst-okumasını değerlendirmiştir | [12] Ruamviboonsuk vd.; `e8_meta.json` | DOĞRU | “nine primary care sites”; “referral recommendations… real time”; “specialists over-read each image” |
| 15 | APTOS ve Messidor-2 dış verilerinde uyumlu ön işleme uygulanmıştır | Proje kodu ve çıktıları | DOĞRU | `retina-ai-v2/src/harmonize_external.py:21-27`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json` |
| 16 | Grad-CAM gradyanlarla kaba sınıf-ayırıcı harita üretir; yeniden eğitim istemez | [16] Selvaraju vd.; `e10.txt` | DOĞRU | “gradients… final convolutional layer… coarse localization map”; “without any architectural changes or re-training” |
| 17 | DeepDRiD QWK 0,82–0,93; kalite doğruluğu 0,65–0,70'tir ve kalite ayrı görevdir | [13] Liu vd.; `ref6.txt` | DOĞRU | “weighted kappa… 0.93 to 0.82”; “accuracy… 0.70 to 0.65” |
| 18 | Projede Grad-CAM vardır; bağımsız görüntü kalitesi modeli yoktur | `gradcam.py`; `src/` envanteri | DOĞRU | `retina-ai-v2/src/gradcam.py:17-53`; `retina-ai-v2/src/` içinde kalite modeli bulunmuyor |

Toplam: 18 cümle — DOĞRU 17, YANLIŞ 1, DESTEKSİZ 0, KAYNAK YOK 0.
