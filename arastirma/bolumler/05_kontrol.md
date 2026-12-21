# Bölüm 4 kaynak ve olgu denetimi

Denetim birimi olarak tam cümlelerin yanı sıra tablo ve madde listelerindeki birleşik yöntem iddiaları kullanılmıştır. Bölümde numaralı kaynak atfı bulunmadığından denetim, depo içindeki kod, yapılandırma, bölüm manifesti ve test dosyaları üzerinden yapılmıştır. Güncel uygulama için görevde belirtilen `config_gpu.yaml` esas alınmıştır.

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (kaynaktan kısa alıntı ≤20 kelime veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Görev, sabit sırada beş sınıflı sınıflandırmadır. | Yapılandırma | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:6-7` |
| 2 | README, veri kaynağı olarak Kaggle Diabetic Retinopathy (Balanced) kümesini belirtir. | README | DOĞRU | `retina-ai-v2/README.md:15-20` |
| 3 | Veriler sınıf klasörlerinde düzenlenir ve ImageFolder ile yüklenir. | Kod | DOĞRU | `retina-ai-v2/src/dataset.py:9-14,73-80` |
| 4 | Dağıtım dengeli olarak tanıtılır; sınıf ağırlıkları eğitim bölümünden yeniden hesaplanır. | README ve kod | DOĞRU | `retina-ai-v2/README.md:17-20`; `src/train.py:20-23,81-82` |
| 5 | OrderedImageFolder yapılandırılmış sınıf sırasını korur. | Kod | DOĞRU | `retina-ai-v2/src/dataset.py:16-33` |
| 6 | Eksik veya beklenmeyen sınıf klasörleri hata üretir. | Kod | DOĞRU | `retina-ai-v2/src/dataset.py:18-29` |
| 7 | EyePACS biçimli adlardan ortak hasta kimliği çıkarılır. | Kod | DOĞRU | `retina-ai-v2/src/prepare_data.py:52-55` |
| 8 | Hasta eşlemesi kullanıcı CSV’sinden alınabilir. | Kod | DOĞRU | `retina-ai-v2/src/prepare_data.py:58-74,144-146` |
| 9 | Önce test, sonra kalan örneklerden doğrulama bölümü ayrılır. | Kod | DOĞRU | `retina-ai-v2/src/prepare_data.py:90-102` |
| 10 | StratifiedGroupKFold başarısızsa GroupShuffleSplit kullanılır. | Kod | DOĞRU | `retina-ai-v2/src/prepare_data.py:77-87` |
| 11 | Varsayılan bölme oranları %70/%15/%15’tir. | Kod | DOĞRU | `retina-ai-v2/src/prepare_data.py:140-142`; `split_manifest.csv` sayımları: 24855/4969/4968 |
| 12 | Aynı hasta farklı bölümlere yerleştirilmez. | Manifest ve test | DOĞRU | `split_manifest.csv`: hasta kesişimleri train-val/test/val-test = 0; `tests/test_core.py:22-26` |
| 13 | Eksik hasta kimliğinde varsayılan davranış hatadır. | Yapılandırma ve kod | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:2-3`; `src/prepare_data.py:106-110` |
| 14 | warn_fallback sınıf içi rastgele bölmeye döner; hasta ayrıklığı korunmaz. | Kod | DOĞRU | `retina-ai-v2/src/prepare_data.py:111-112,170-180` |
| 15 | Bölme sonunda manifest ve yeniden üretilebilirlik dosyası yazılır. | Kod | DOĞRU | `retina-ai-v2/src/prepare_data.py:118-133,200` |
| 16 | Doğrulama/test görüntüleri 224×224’e doğrudan boyutlandırılır ve normalize edilir. | Yapılandırma ve kod | YANLIŞ | Boyut 384 ve boyutlandırmadan önce ön işleme var: `config_gpu.yaml:5,10-14`; `src/dataset.py:53-59` |
| 17 | Eğitimde belirtilen kırpma, çevirme, döndürme, renk değişimi ve normalizasyon uygulanır. | Kod | DOĞRU | `retina-ai-v2/src/dataset.py:40-50` |
| 18 | Uygulama siyah kenar kırpma ve Ben Graham ön işleme kullanmaz. | Yapılandırma ve kod | YANLIŞ | İkisi de etkin: `config_gpu.yaml:10-14`; `src/preprocess.py:32-47,83-86` |
| 19 | Ana model ImageNet ön-eğitimli EfficientNet-B0’dır. | Yapılandırma ve kod | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:15-17`; `src/model.py:6-8` |
| 20 | Sınıflandırıcı 0,3 dropout ve beş çıkışlı doğrusal katmandır. | Yapılandırma ve kod | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:6,18`; `src/model.py:9-13` |
| 21 | Tüm parametreler başlangıçtan itibaren optimize edilir; omurga dondurulmaz. | Yapılandırma ve kod | YANLIŞ | Omurga ilk 2 epoch dondurulur: `config_gpu.yaml:27-28`; `src/train.py:85,97` |
| 22 | AdamW kullanılır; tabloda 224 giriş ve 32 batch dâhil verilen ayarlar geçerlidir. | Yapılandırma ve kod | YANLIŞ | AdamW doğru; güncel giriş 384, batch 24: `config_gpu.yaml:5,8,20-29`; `src/train.py:84` |
| 23 | Kod ResNet-50’yi destekler; ana yapılandırma EfficientNet-B0’dır. | Yapılandırma ve kod | DOĞRU | `retina-ai-v2/src/model.py:26-34`; `config_gpu.yaml:16` |
| 24 | Isınmalı cosine zamanlayıcı, AMP, ilk epochlarda omurga dondurma ve çoklu seed desteği vardır. | Yapılandırma ve kod | DOĞRU | `config_gpu.yaml:26-29`; `src/train.py:62-70,85-88,119-126` |
| 25 | Sınıf ağırlığı N/(C·n_c) olarak hesaplanır. | Kod | DOĞRU | `retina-ai-v2/src/train.py:20-23` |
| 26 | Eğitimde ağırlıklı çapraz entropi uygulanır. | Kod | DOĞRU | `retina-ai-v2/src/train.py:81-82` |
| 27 | use_class_weights seçeneği etkindir. | Yapılandırma | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:25` |
| 28 | Weighted sampler, focal loss ve ordinal kayıp uygulanmaz. | Kod | DOĞRU | `retina-ai-v2/src/train.py:81-84` yalnız ağırlıklı `CrossEntropyLoss` kurar. |
| 29 | Her epoch eğitim ve doğrulama olasılıkları hesaplanır. | Kod | DOĞRU | `retina-ai-v2/src/train.py:26-51,98-102` |
| 30 | En iyi checkpoint doğrulama QWK’sine göre kaydedilir. | Yapılandırma ve kod | DOĞRU | `config_gpu.yaml:20`; `src/train.py:92-106` |
| 31 | Beş epoch iyileşme olmazsa erken durdurma uygulanır. | Yapılandırma ve kod | DOĞRU | `config_gpu.yaml:24`; `src/train.py:107-109` |
| 32 | Test bölümü model veya epoch seçiminde kullanılmaz. | Kod | DOĞRU | Eğitim yalnız train/val yükleyicilerini kullanır: `retina-ai-v2/src/train.py:76-80,98-106` |
| 33 | Test hattı sayılan metrik, CSV, matris, ROC, güvenilirlik ve bootstrap çıktılarını üretir. | Kod | DOĞRU | `retina-ai-v2/src/utils.py:63-132`; `src/evaluate.py:111-146` |
| 34 | Bootstrap varsayılan olarak 1.000 tekrar kullanır. | Yapılandırma ve kod | DOĞRU | `retina-ai-v2/configs/config_gpu.yaml:32-34`; `src/utils.py:109` |
| 35 | Kimlik çıkarılamazsa dosya gövdesi değerlendirmede kimlik olur. | Kod | DOĞRU | `retina-ai-v2/src/evaluate.py:114` |
| 36 | Bu geri dönüş, aynı hastanın kimliksiz görüntülerini ayrı hasta kabul edebilir. | Kod | DOĞRU | Her dosya için `Path(path).stem`: `retina-ai-v2/src/evaluate.py:114` |
| 37 | Test, hasta bölümleri arasında kesişim olmadığını denetler. | Test | DOĞRU | `retina-ai-v2/tests/test_core.py:14-26` |
| 38 | Test, EyePACS adından hasta kimliği çıkarmayı denetler. | Test | DOĞRU | `retina-ai-v2/tests/test_core.py:27` |
| 39 | Kusursuz tahminde QWK, makro-F1 ve sevk ROC-AUC’nin 1 olduğu test edilir. | Test | DOĞRU | `retina-ai-v2/tests/test_core.py:30-37` |
| 40 | Tek ikili hedef sınıfında ROC-AUC’nin tanımsız olduğu test edilir. | Test | DOĞRU | `retina-ai-v2/tests/test_core.py:38-39` |
| 41 | Eksik kimlikte hata ve isteğe bağlı geri dönüş test edilir. | Test | DOĞRU | `retina-ai-v2/tests/test_core.py:42-50` |
| 42 | Brier ve ECE bilinen örneklerle test edilir. | Test | DOĞRU | `retina-ai-v2/tests/test_core.py:53-60` |
| 43 | Hasta-bootstrap çıktı alanları test edilir. | Test | DOĞRU | `retina-ai-v2/tests/test_core.py:63-68` |
| 44 | Bu testler yazılım davranışını sınar; klinik/dış performans ölçmez. | Test kapsamı | DOĞRU | `retina-ai-v2/tests/test_core.py:14-68` sentetik girdiler ve birim davranışları kullanır. |

Özet: 44 cümle/olgu birimi; 40 DOĞRU, 4 YANLIŞ, 0 DESTEKSİZ, 0 KAYNAK YOK.
