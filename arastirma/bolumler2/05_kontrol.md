| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (≤20 kelime alıntı veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Sabit beş sınıf sırası | `configs/config_gpu.yaml` | DOĞRU | `config_gpu.yaml:5-8` |
| 2 | OrderedImageFolder klasör sözleşmesi | `src/dataset.py` | DOĞRU | `dataset.py:16-33` |
| 3 | Sıra hedef, QWK ve beklenen dereceyi belirler | `src/dataset.py`; `src/utils.py`; `src/ensemble.py` | DOĞRU | `dataset.py:32-33`; `utils.py:66`; `ensemble.py:73-74` |
| 4 | Hasta kimliği regex ve CSV alanları | `src/prepare_data.py` | DOĞRU | `prepare_data.py:52-74` |
| 5 | Kayıt sırası ve seed'li grup bölme | `src/prepare_data.py` | DOĞRU | `prepare_data.py:31,82,164` |
| 6 | İlk SGKF: h=0,15, 7 kat, seed 42 | `src/prepare_data.py` | DOĞRU | `prepare_data.py:80-83,140-142` |
| 7 | İlk aşamadan sonra kalan bölüm tam %85 | `src/prepare_data.py` | YANLIŞ | `prepare_data.py:80-83`; tek 7-kat testi yaklaşık 1/7'dir |
| 8 | SGKF hatasında GroupShuffleSplit | `src/prepare_data.py` | DOĞRU | `prepare_data.py:84-86` |
| 9 | Kimlik yoksa hata veya görüntü düzeyi geri dönüş | `config_gpu.yaml`; `src/prepare_data.py` | DOĞRU | `config_gpu.yaml:2-3`; `prepare_data.py:106-115,174-180` |
| 10 | Renk eşiği kanal farklarının ortalaması | `src/preprocess.py`; `outputs/preprocess.json` | DOĞRU | `preprocess.py:61-64`; `preprocess.json:19-21` |
| 11 | Yeşil kanal, kırpma, 512 ve CLAHE | `src/preprocess.py` | DOĞRU | `preprocess.py:67-75` |
| 12 | Tek kanal üç kanala yığılır | `src/preprocess.py` | DOĞRU | `preprocess.py:75` |
| 13 | Renk uyumu sonrası dış konturla kırpma | `src/preprocess.py`; `config_gpu.yaml` | DOĞRU | `preprocess.py:32-40,81-84`; `config_gpu.yaml:11-13` |
| 14 | Ben Graham sigma ve formül | `src/preprocess.py`; `config_gpu.yaml` | DOĞRU | `preprocess.py:43-47`; `config_gpu.yaml:12-14` |
| 15 | Değerlendirme boyutu ve ImageNet normalizasyonu | `src/dataset.py`; `config_gpu.yaml` | DOĞRU | `dataset.py:36-38,53-59`; `config_gpu.yaml:5` |
| 16 | Eğitim artırma zinciri | `src/dataset.py` | DOĞRU | `dataset.py:40-50` |
| 17 | Torchvision varsayılan olasılık ve oranları | `src/dataset.py` | DOĞRU | `dataset.py:44-47`; bağımsız `p`/`ratio` verilmemiştir |
| 18 | Dikey çevirme, Mixup ve CutMix yok | `src/dataset.py`; `src/train.py` | DOĞRU | `dataset.py:40-50`; `train.py:95-131` |
| 19 | EfficientNet-B0/B3 ve beş logit | `src/model.py` | DOĞRU | `model.py:5-24` |
| 20 | B0 hiperparametreleri | `configs/config_gpu.yaml` | DOĞRU | `config_gpu.yaml:5-8,15-29` |
| 21 | B3 hiperparametreleri | `configs/config_b3_ordinal.yaml` | DOĞRU | `config_b3_ordinal.yaml:5-9,15-30` |
| 22 | B0'da iki epoch omurga dondurma | `src/train.py`; `config_gpu.yaml` | DOĞRU | `train.py:107,112-113`; `config_gpu.yaml:28` |
| 23 | B0'da iki epoch ısınma ve sonra kosinüs | `src/train.py`; `config_gpu.yaml` | DOĞRU | `train.py:82-90`; `config_gpu.yaml:26-28` |
| 24 | CUDA'da autocast ve GradScaler | `src/train.py`; `config_gpu.yaml` | DOĞRU | `train.py:105,115-119`; `config_gpu.yaml:29` |
| 25 | B0 checkpoint seçimi ve beş epoch sabır | `src/train.py`; `config_gpu.yaml` | DOĞRU | `train.py:124-131`; `config_gpu.yaml:20,24` |
| 26 | B3 seedleri, aynı manifest ve Kaggle GPU | B3 günlükleri; `split_manifest.csv` | DESTEKSİZ | Günlükler seedleri gösterir; aynı manifest kullanımı ve Kaggle yürütmesi kaydedilmemiştir |
| 27 | Sınıf ağırlığı N/(C·n_c) | `src/train.py` | DOĞRU | `train.py:15-17` |
| 28 | Ağırlıklı CE'nin 1/B formülü | `src/train.py` | YANLIŞ | `train.py:102`; PyTorch weighted mean paydası hedef ağırlıklarının toplamıdır |
| 29 | B3 kaybı CE ve SmoothL1 toplamı | `src/train.py`; `config_b3_ordinal.yaml` | DOĞRU | `train.py:20-31,102-104`; `config_b3_ordinal.yaml:25-26` |
| 30 | Beklenen derece ve SmoothL1 hedefi | `src/train.py` | DOĞRU | `train.py:25-30` |
| 31 | Ordinal terim ağırlığı 1,0 | `config_b3_ordinal.yaml` | DOĞRU | `config_b3_ordinal.yaml:26` |
| 32 | QWK tanımı ve sklearn çağrısı | `src/utils.py` | DOĞRU | `utils.py:63-67` |
| 33 | Makro-F1 sınıf F1'lerinin ortalaması | `src/utils.py` | DOĞRU | `utils.py:67` |
| 34 | Sevk hedefi y≥2 ve p2+p3+p4 | `src/utils.py` | DOĞRU | `utils.py:76-81` |
| 35 | Derece-MAE | `src/utils.py` | DOĞRU | `utils.py:68` |
| 36 | Çok sınıflı Brier skoru | `src/utils.py` | DOĞRU | `utils.py:42-45` |
| 37 | 15 kutulu ECE | `src/utils.py`; `config_gpu.yaml` | DOĞRU | `utils.py:48-60`; `config_gpu.yaml:34` |
| 38 | Hasta düzeyinde 1.000 bootstrap | `src/utils.py`; `config_gpu.yaml` | DOĞRU | `utils.py:109-126`; `config_gpu.yaml:33` |
| 39 | Üç ölçüt için yüzde 2,5–97,5 GA | `src/utils.py` | DOĞRU | `utils.py:117,127-131` |
| 40 | Özgün ve yatay çevrilmiş olasılıklar | `src/ensemble.py` | DOĞRU | `ensemble.py:38-46` |
| 41 | B0x3, B3x2 ve beşli olasılık ortalaması | `src/ensemble.py`; topluluk JSON'ları | DOĞRU | `ensemble.py:93-103`; `ensemble_sonuc_aptos.json:128-269` |
| 42 | Eşiksiz tahmin argmax | `src/ensemble.py` | DOĞRU | `ensemble.py:110` |
| 43 | Beklenen derece ve üç turlu eşik araması | `src/ensemble.py` | DOĞRU | `ensemble.py:73-86` |
| 44 | Her eşikte 41 aday ve değişmeden uygulama | `src/ensemble.py` | DOĞRU | `ensemble.py:80-86,110-113` |
| 45 | Üç topluluğun eşikleri | `outputs/ensemble/ensemble_sonuc_aptos.json` | DOĞRU | `ensemble_sonuc_aptos.json:153-158,208-213,263-268` |
| 46 | Grad-CAM uygulama ayrıntısı | `src/gradcam.py` | DOĞRU | `gradcam.py:24-35` |
| 47 | Grad-CAM kaba yerelleştirme tanımı [16] | `kaynakca.md`; `kaynaklar/e10.txt` | DOĞRU | `[16]` Selvaraju; `e10.txt:1` hedef gradyanlarıyla kaba yerelleştirme |
| 48 | ONNX softmax, opset 17 ve sabit girdi | `src/export_onnx.py`; `outputs/preprocess.json` | DOĞRU | `export_onnx.py:14-30,38`; `preprocess.json:2` |
| 49 | CPUExecutionProvider ve eşitlik toleransı | `src/export_onnx.py` | DOĞRU | `export_onnx.py:28-30` |
| 50 | Çıkarım ön işleme ve çıktı sözleşmesi | `src/export_onnx.py`; `outputs/preprocess.json` | DOĞRU | `export_onnx.py:25-26,39-42`; `preprocess.json:2-21` |

Toplam 50 cümle: 47 DOĞRU, 2 YANLIŞ, 1 DESTEKSİZ, 0 KAYNAK YOK.
