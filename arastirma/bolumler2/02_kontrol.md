# 02 — Kaynak denetimi

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (≤20 kelime alıntı veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Uluslararası sınıflama beş DR düzeyi tanımlar. | [1] → `ref1.txt` / `ref1_meta.json` | KAYNAK YOK | Yerel metin yalnız özettir; beş düzeyin adları verilmemiştir. |
| 2 | Otomatik analiz doğrudan derece veya sevk edilebilir DR tahmini yapabilir. | [2] → `ref2.txt` | DESTEKSİZ | “detecting referable diabetic retinopathy”; doğrudan beş dereceli tahmin desteklenmiyor. |
| 3 | Gulshan geliştirme ve doğrulama kümeleri ile AUC değerleri. | [2] → `ref2.txt` | DOĞRU | “128 175 retinal images”; “9963 images”; “1748 images”; AUC 0.991/0.990. |
| 4 | Gulshan iki çalışma noktasındaki duyarlılık/özgüllükleri. | [2] → `ref2.txt` | DOĞRU | “90.3%…98.1%”; “87.0%…98.5%”; “97.5%…93.4%”; “96.1%…93.9%”. |
| 5 | Abràmoff: 900 kayıt, 819 analiz ve üç performans değeri. | [3] → `e1.txt` | DOĞRU | “subset of 819”; “87.2%”; “90.7%”; “imageability rate of 96.1%”. |
| 6 | Çalışma beş sınıf ve belirtilen sonlanım ölçütlerini kullanır. | `config_gpu.yaml`; `src/utils.py` | DOĞRU | `config_gpu.yaml:6,20`; `src/utils.py:63-81` |
| 7 | Bileşenler tek bir yeniden üretilebilir hatta birleşir. | `src/prepare_data.py`; `external_eval.py`; `ensemble.py`; `export_onnx.py` | YANLIŞ | `external_eval.py:46-58`; `ensemble.py:134-146`; `export_onnx.py:46-49`: ayrı CLI girişleri. |

Toplam 7 cümle: 4 DOĞRU, 1 YANLIŞ, 1 DESTEKSİZ, 1 KAYNAK YOK.
