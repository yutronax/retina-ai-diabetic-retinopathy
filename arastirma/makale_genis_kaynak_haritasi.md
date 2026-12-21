# Makale Geniş Sürüm Kaynak Haritası

| Cümle/sayı | Kaynak dosya | Kısa kanıt |
|---|---|---|
| Beş sınıfın klinik sırası | `arastirma/kaynaklar/ref1.txt`; `retina-ai-v2/configs/config_gpu.yaml` | Klinik evreler ve kodda sabit sınıf listesi |
| Gulshan: 128.175 geliştirme görüntüsü | `arastirma/kaynaklar/ref2.txt` | Özet, “128 175 retinal images” |
| EyePACS-1: 9.963 görüntü/4.997 hasta; AUC 0,991 | `arastirma/kaynaklar/ref2.txt` | Results bölümü |
| Messidor-2: 1.748 görüntü/874 hasta; AUC 0,990 | `arastirma/kaynaklar/ref2.txt` | Results bölümü |
| Gulshan iki çalışma noktasındaki duyarlılık/özgüllükler | `arastirma/kaynaklar/ref2.txt` | %90,3/%98,1; %87,0/%98,5; %97,5/%93,4; %96,1/%93,9 |
| IDx-DR: 900 kayıt, 819 analiz, %87,2/%90,7/%96,1 | `arastirma/kaynaklar/e1.txt`; `e1_meta.json` | Pivotal çalışma özeti ve Results |
| IDx-DR hedefi ve 173/198, 556/621 | `arastirma/kaynaklar/e1.txt` | Study population ve AI system characteristics |
| Rasta CLAHE ve %5 damar duyarlılığı artışı | `arastirma/kaynaklar/ref10.txt` | Discussion, “increased ... sensitivity ... up to 5%” |
| EyePACS sekiz görüntü, 3.562 pilot, 120+ merkez, 34.000+ tarama | `arastirma/kaynaklar/e4_meta.json` | Methods ve Results özeti |
| EfficientNet %84,3; 8,4× küçük; 6,1× hızlı | `arastirma/kaynaklar/e9.txt` | ArXiv özeti |
| Chilukoti QWK 0,901/0,967/0,944 | `arastirma/kaynaklar/ref5.txt` | Makale özeti |
| Papadopoulos AUC 0,961/0,976 ve IDRiD AUPRC 0,869 | `arastirma/kaynaklar/ref3.txt` | Makale özeti |
| Ting toplam 494.661, eğitim 76.370, değerlendirme 112.648 görüntü | `arastirma/kaynaklar/e7_meta.json` | Design özeti |
| Ting birincil 14.880 hasta/71.896 görüntü ve ölçütler | `arastirma/kaynaklar/e7_meta.json` | Results özeti |
| Ting 10 dış kümede 40.752 görüntü, AUC 0,889–0,983 | `arastirma/kaynaklar/e7_meta.json` | Results özeti |
| Voets AUC 0,951 ve 0,853 | `arastirma/kaynaklar/e2_meta.json`; `e2.txt` | Özet ve Results |
| RETFound 1,6 milyon etiketsiz görüntü | `arastirma/kaynaklar/e3_meta.json`; `e3.txt` | Özet |
| Tayland: 7.940 tarama, 7.651 analiz, 2.412 sevk | `arastirma/kaynaklar/e8_meta.json` | Findings özeti |
| Tayland doğruluk/duyarlılık/özgüllük %94,7/%91,4/%95,4 | `arastirma/kaynaklar/e8_meta.json` | Findings özeti |
| DeepDRiD: 2.000/500 ve 256/128; QWK 0,82–0,93 | `arastirma/kaynaklar/ref6.txt` | Makale özeti |
| Krause 193 uyuşmazlık; %36/%20/%16 | `arastirma/kaynaklar/e5_meta.json` | Results özeti |
| Krause QWK aralıkları | `arastirma/kaynaklar/e5_meta.json` | Uzman 0,82–0,91; hekim 0,80–0,84; algoritma 0,84 |
| Meta-analiz sınıf duyarlılıkları | `arastirma/kaynaklar/ref4.txt` | Results özeti: %95,19/%72,06/%84,33/%75,84/%78,82 |
| Grad-CAM yöntem tanımı | `arastirma/kaynaklar/e10.txt` | ArXiv özeti |
| Hasta kimliği regex'i ve CSV alanları | `retina-ai-v2/src/prepare_data.py` | `extract_patient_id`, `load_patient_map` |
| Önce test sonra doğrulama, seed 42/43 | `retina-ai-v2/src/prepare_data.py` | `split_records` ve `_group_split_indices` |
| SGKF n_splits formülü ve GSS geri dönüşü | `retina-ai-v2/src/prepare_data.py` | `max(2, round(1/holdout_ratio))`; except bloğu |
| %70/%15/%15 hedef oranı | `retina-ai-v2/src/prepare_data.py` | CLI varsayılanları ve göreli doğrulama hesabı |
| Kimliksiz görüntüde hata | `retina-ai-v2/configs/config_gpu.yaml`; `retina-ai-v2/src/prepare_data.py` | `on_missing_id: error` |
| Hazır ve yeni bölme sızıntı sayıları | `retina-ai-v2/outputs/analiz/sizinti_analizi.json` | Görüntü, hasta, aug ve örtüşme alanları |
| Renk eşiği 8, yeşil kanal, kırpma, 512, CLAHE 2,0/8×8 | `retina-ai-v2/src/preprocess.py`; `retina-ai-v2/outputs/preprocess.json` | `is_color`, `harmonize_color` |
| Siyah kırpma eşik 10 ve Ben Graham σ=10 | `retina-ai-v2/src/preprocess.py`; `retina-ai-v2/configs/config_gpu.yaml` | `crop_retina`, `ben_graham` |
| Ben Graham 4×girdi−4×bulanık+128 | `retina-ai-v2/src/preprocess.py` | `cv2.addWeighted(image,4,blurred,-4,128)` |
| Artırma listesi ve değerleri | `retina-ai-v2/src/dataset.py` | `build_transforms(train=True)` |
| ImageNet normalizasyonu | `retina-ai-v2/src/dataset.py`; `retina-ai-v2/outputs/preprocess.json` | mean/std |
| EfficientNet-B0, dropout 0,3, beş çıkış | `retina-ai-v2/src/model.py`; `retina-ai-v2/configs/config_gpu.yaml` | `build_model` |
| AdamW, lr, weight decay, batch, epoch, sabır | `retina-ai-v2/src/train.py`; `retina-ai-v2/configs/config_gpu.yaml` | Optimizer ve yapılandırma |
| İki epoch dondurma, ısınma+kosinüs, AMP | `retina-ai-v2/src/train.py`; `retina-ai-v2/configs/config_gpu.yaml` | Eğitim döngüsü |
| En iyi model doğrulama QWK ile | `retina-ai-v2/src/train.py` | checkpoint ve early-stop koşulu |
| B3 mimari, hiperparametreler ve ordinal kayıp | `retina-ai-v2/configs/config_b3_ordinal.yaml`; `retina-ai-v2/src/train.py` | EfficientNet-B3; 448 giriş; dropout, optimizer ve CE + SmoothL1 ayarları |
| B3 seed 42/123 eğitim ve iç test sonuçları | `retina-ai-v2/outputs/b3/test_b3_seed42.json`; `test_b3_seed123.json`; `retina-ai-v2/outputs/b3/logs_s42/history.json`; `logs_s123/history.json` | QWK, makro-F1, sevk AUC, doğruluk ve eğitim seyri |
| B3 ile aynı hasta bölmesi | `retina-ai-v2/configs/split_manifest.csv` | B0 ve B3 deneylerinde kullanılan hasta bölmesi |
| Sınıf ağırlığı N/(C·n_c) | `retina-ai-v2/src/train.py` | `compute_class_weights` |
| QWK, makro-F1, MAE, sevk AUC, Brier, ECE | `retina-ai-v2/src/utils.py` | `classification_metrics`, kalibrasyon işlevleri |
| Sevk tanımı y≥2 ve p2+p3+p4 | `retina-ai-v2/src/utils.py` | `referable_true`, `referable_prob` |
| 15 ECE kutusu | `retina-ai-v2/configs/config_gpu.yaml`; `retina-ai-v2/src/utils.py` | `ece_bins: 15` |
| Hasta bootstrap, 1.000 tekrar, %2,5–%97,5 | `retina-ai-v2/src/utils.py`; `retina-ai-v2/configs/config_gpu.yaml` | `patient_bootstrap` |
| TTA yatay çevirme ve olasılık ortalaması | `retina-ai-v2/src/ensemble.py` | `predict`, `variant` |
| B0x3, B3x2 ve beş modelli topluluklar | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`; `ensemble_sonuc_messidor.json` | Üye olasılıklarının ortalaması |
| Eşik koordinat inişi ve 41 aday | `retina-ai-v2/src/ensemble.py` | `fit_thresholds` |
| B0x3, B3x2 ve beş model eşikleri | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json` | Eşikli varyantların `esikler` alanları |
| Grad-CAM uygulama ayrıntısı | `retina-ai-v2/src/gradcam.py` | Aktivasyon/gradyan hook ve ısı haritası |
| ONNX opset 17, sabit girdi, softmax | `retina-ai-v2/src/export_onnx.py` | `torch.onnx.export` ve `SoftmaxModel` |
| ONNX Runtime CPU doğrulama toleransı | `retina-ai-v2/src/export_onnx.py` | rtol=1e-3, atol=1e-4 |
| Seed 42 iç test ana ölçütleri ve GA | `retina-ai-v2/outputs/logs/metrics.json` | QWK, makro-F1, AUC ve bootstrap alanları |
| Sınıf bazlı sonuçlar | `retina-ai-v2/outputs/logs/per_class.csv` | precision, recall, specificity, F1, AUC, support |
| Eğitim seyri ve epoch 4 doğrulama QWK | `retina-ai-v2/outputs/logs_gpu/history.json` | Epoch ölçütleri |
| Ham APTOS ölçütleri ve matrisi | `retina-ai-v2/outputs/external/metrics_ham.json` | Tüm alanlar |
| Uyumlu APTOS ölçütleri ve matrisi | `retina-ai-v2/outputs/external/metrics_uyumlu.json` | Tüm alanlar |
| Seed 123/456 iç test ölçütleri | `retina-ai-v2/outputs/seeds/test_123.json`; `test_456.json` | Tüm alanlar |
| Seed 123/456 APTOS ölçütleri | `retina-ai-v2/outputs/seeds/aptos_123/metrics.json`; `aptos_456/metrics.json` | Tüm alanlar |
| Topluluk/TTA/eşik test-APTOS tablosu | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json` | Tek modeller, B0x3, B3x2 ve beş model için QWK, makro-F1, ROC-AUC, accuracy |
| Topluluk/TTA/eşik Messidor-2 tablosu | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json` | Tek modeller, B0x3, B3x2 ve beş model için QWK, makro-F1, ROC-AUC, accuracy |
| Messidor-2 1.744 görüntü ve sınıf dağılımı | `retina-ai-v2/outputs/ensemble/messidor_dagilim.txt` | 0–4 dağılımı: 1.017/270/347/75/35 |
| Messidor-2 uzman paneli etiketleri | `arastirma/kaynaklar/e5.txt`; Kaggle `google-brain/messidor2-dr-grades` | Krause ve ark. uzman paneli kararları; CC0 |
| Messidor-2 görüntü kaynağı ve biçim uyumu | Kaggle `xyaustin/messidor2`; `retina-ai-v2/src/harmonize_external.py` | ADCIS Messidor-2 kopyası; APTOS ile aynı yeşil kanal, kırpma, 512 ve CLAHE dönüşümü |
| Messidor-2 literatür karşılaştırması | `arastirma/kaynaklar/ref2.txt`; `e2.txt`; `ref5.txt` | Gulshan AUC 0,990; Voets AUC 0,853; Chilukoti QWK 0,944 |
| Altı şekil yolu ve içerikleri | `arastirma/sekiller/*.png` | confusion_matrix, roc_referable, reliability, aptos_uyum, aptos_cm, coklu_seed |

