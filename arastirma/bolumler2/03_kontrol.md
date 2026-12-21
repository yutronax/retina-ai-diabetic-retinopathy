# 03 Kaynak Denetimi

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (≤20 kelime alıntı veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Rasta: CLAHE damar duyarlılığını aynı doğrulukta %5 artırdı | [4] → `ref10.txt` | DOĞRU | “increased the sensitivity ... up to 5% in the same amount of accuracy” |
| 2 | Yaklaşım küçük lezyonların yerel kontrastını değiştirir | [4] → `ref10.txt` | DESTEKSİZ | Kaynak CLAHE ve damar bölütlemeyi anlatır; küçük lezyon iddiası yoktur. |
| 3 | EyePACS sekiz görüntüyü sunucuya aktarır ve sertifikalı değerlendiriciler yorumlar | [5] → `e4_meta.json` | DOĞRU | “eight high-resolution images per patient ... interpreted by certified EyePACS reviewers” |
| 4 | EyePACS pilotu ve genişleme/sevk sayıları | [5] → `e4_meta.json` | DOĞRU | “3562 encounters ... over 120 ... over 34,000 ... 8.21%” |
| 5 | EfficientNet bileşik ölçekleme ve B7 sonuçları | [6] → `e9.txt` | DOĞRU | “84.3% ... 8.4x smaller and 6.1x faster” |
| 6 | Projede EfficientNet-B0 ve B3 kullanıldı | Proje yapılandırmaları | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:19`; `retina-ai-v2/configs/config_b3_ordinal.yaml:19` |
| 7 | Chilukoti yöntemleri ve üç QWK değeri | [7] → `ref5.txt` | DOĞRU | “QWK scores (0.901, 0.967 and 0.944)” |
| 8 | B0/B3 seed'leri ve topluluklar değerlendirildi | Proje sonuçları | DOĞRU | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json:1`; `ensemble_sonuc_messidor.json:1` |
| 9 | Papadopoulos AUC/AUPRC ve 81 IDRiD görüntüsü | [8] → `ref3.txt` | DOĞRU | “0.961 ... 0.976 ... 0.869 in the 81 images” |
| 10 | Papadopoulos dikkat haritası; projede Grad-CAM | [8] ve proje kodu | DOĞRU | `arastirma/kaynaklar/ref3.txt:1`; `retina-ai-v2/src/gradcam.py:23` |
| 11 | Ting toplam, eğitim ve değerlendirme görüntü sayıları | [9] → `e7_meta.json` | DOĞRU | “494 661 ... 76 370 ... 112 648 images” |
| 12 | Ting birincil küme ve iki görev ölçütleri | [9] → `e7_meta.json` | DOĞRU | “14 880 patients; 71 896 images ... AUC ... sensitivity ... specificity” |
| 13 | Ting on dış kümede 40.752 görüntü ve AUC aralığı | [9] → `e7_meta.json` | DOĞRU | “AUC range was 0.889 to 0.983 (n = 40 752 images)” |
| 14 | Voets AUC 0,951/0,853 ve özgün yaklaşık 0,99 | [10] → `e2.txt` | DOĞRU | “0.951 ... 0.853 ... reported AUC of 0.99” |
| 15 | Voets farklı EyePACS verisi ve tek derece kullandı | [10] → `e2.txt` | DOĞRU | “different EyePACS data set from Kaggle”; “single grade per image” |
| 16 | RETFound 1,6 milyon etiketsiz görüntüyle öz-denetimli eğitildi | [11] → `e3_meta.json` | DOĞRU | “trained on 1.6 million unlabelled retinal images by means of self-supervised learning” |
| 17 | RETFound daha az etiketle karşılaştırma modellerini geçti | [11] → `e3_meta.json` | DOĞRU | “outperforms several comparison models ... with fewer labelled data” |
| 18 | Projede RETFound değil, ön-eğitimli EfficientNet kullanıldı | Proje kodu/yapılandırması | DOĞRU | `retina-ai-v2/src/model.py:6`; `retina-ai-v2/configs/config_gpu.yaml:20` |
| 19 | Abràmoff 900 kayıt, 892 tamamlama, 819 tam analiz | [3] → `e1.txt` | DOĞRU | “900 ... 892 ... completed ... subset of 819 ... fully analyzed” |
| 20 | Analiz grubunda 198 kişinin oranı %23,8 idi | [3] → `e1.txt` | YANLIŞ | 198/819=%24,2; kaynak %23,8'i tüm katılımcılar için verir. |
| 21 | Tayland çalışmasında 7.940/7.651/2.412 sayıları | [12] → `e8_meta.json` | DOĞRU | “7940 ... 7651 ... 2412 (31.5%) patients were referred” |
| 22 | Tayland sistem ve uzman ölçütleri | [12] → `e8_meta.json` | DOĞRU | “94.7% ... 91.4% ... 95.4%”; “93.5 ... 84.8% ... 95.5%” |
| 23 | Tablo: Gulshan veri ve performans değerleri | [2] → `ref2.txt` | DOĞRU | “9963 ... 4997 ... 1748 ... 874 ... 0.991 ... 0.990” |
| 24 | Tablo: Abràmoff veri ve performans değerleri | [3] → `e1.txt` | DOĞRU | “sensitivity of 87.2% ... specificity of 90.7% ... imageability rate of 96.1%” |
| 25 | Tablo: Ting veri ve performans değerleri | [9] → `e7_meta.json` | DOĞRU | `arastirma/kaynaklar/e7_meta.json:1` |
| 26 | Tablo: Voets AUC değerleri | [10] → `e2.txt` | DOĞRU | “AUC of 0.951 ... and 0.853 ... on Messidor-2” |
| 27 | Tablo: Papadopoulos AUC/AUPRC değerleri | [8] → `ref3.txt` | DOĞRU | “AUC of 0.961 ... 0.976 ... AUPRC of 0.869” |
| 28 | Tablo: Chilukoti üç veri kümesi QWK değerleri | [7] → `ref5.txt` | DOĞRU | “Eyepacs, Aptos, and Messidor datasets” |
| 29 | Tablo: Messidor-2 literatür karşılaştırması | [2], [10], [7] | DOĞRU | `ref2.txt:1`; `e2.txt:1`; `ref5.txt:1` |
| 30 | Tablo: Ruamviboonsuk veri ve performans değerleri | [12] → `e8_meta.json` | DOĞRU | `arastirma/kaynaklar/e8_meta.json:1` |
| 31 | Tablo: Zhou eğitim ve karşılaştırma özeti | [11] → `e3_meta.json` | DOĞRU | “1.6 million unlabelled ... outperforms several comparison models” |

Toplam: 31 cümle/olgu birimi — DOĞRU: 29, YANLIŞ: 1, DESTEKSİZ: 1, KAYNAK YOK: 0.
