Aşağıdaki metin Türkçe yazılmış bir tıbbi görüntü analizi makalesi taslağıdır: fundus fotoğraflarından beş sınıflı diyabetik retinopati derecelendirmesi (EfficientNet, hasta-bazlı bölme, APTOS ve Messidor-2 dış doğrulama).

Senden YALNIZ YAZIM ŞEKLİ ve AKADEMİK SUNUM incelemesi istiyorum. İçerik, sayılar ve kaynaklar doğrulanmış; yeni bilgi, yeni sayı veya yeni kaynak EKLEME, bilimsel iddia önerme.

Hakemli bir dergi (ör. IEEE Access, Computers in Biology and Medicine, Türkçe ise Gazi Üniv. Müh. Mim. Fak. Dergisi) standardına göre değerlendir:
1. Yapı: IMRaD düzeni, başlık, özet (amaç-yöntem-bulgular-sonuç), anahtar kelimeler, bölüm sırası, gereksiz/eksik bölüm, tekrarlar.
2. Dil ve üslup: Türkçe akademik dil, edilgen/etken tutarlılığı, terim tutarlılığı (İngilizce terimlerin Türkçe karşılıkları), uzun/karmaşık cümleler, madde işaretinin paragrafa dönmesi gereken yerler.
3. Tablo ve şekiller: numaralandırma, başlık yeri (tablo başlığı üstte, şekil altta), metinde atıf yapılıp yapılmadığı, birim/ondalık tutarlılığı, fazla tablo.
4. Atıf ve kaynakça biçimi: tutarlılık (APA/IEEE), eksik künye alanları.
5. Akış: Giriş'te boşluk–amaç–katkı netliği; Tartışma bölümü eksikliği (sonuçların literatürle yorumlanması için yapı önerisi ama yeni iddia değil).

Çıktı biçimi (Türkçe):
A) En önemli 10 sorun, önem sırasıyla, her biri: [bölüm] sorun → somut düzeltme.
B) Önerilen yeni bölüm iskeleti (başlıklar ve her başlığın altında ne olacağı, tek satır).
C) Özetin yeniden yazılmış hâli (yalnız makaledeki bilgilerle, 250 kelimeyi geçmesin) ve 5 anahtar kelime.
D) Dil düzeltmesi gereken 10 örnek cümle: "önce" → "sonra".

=== MAKALE ===
# Fundus Fotoğraflarından Beş Sınıflı Diyabetik Retinopati Derecelendirmesi: Hasta-Bazlı Bölme, Renk Uyumu ve EfficientNet Tabanlı Bir Yaklaşım



## Özet

Bu çalışma, fundus fotoğraflarını No_DR, Mild, Moderate, Severe ve Proliferate_DR sırasıyla beş diyabetik retinopati (DR) derecesine ayıran EfficientNet-B0 ve EfficientNet-B3 tabanlı bir deney hattını tanımlar (`retina-ai-v2/src/model.py`; `retina-ai-v2/configs/config_gpu.yaml`; `retina-ai-v2/configs/config_b3_ordinal.yaml`). Veri hazırlama aşaması EyePACS biçimli dosya adlarından hasta kimliğini çıkarır; önce %15 test bölümünü, sonra kalan veriden 0,15/0,85 göreli oranıyla doğrulama bölümünü ayırır ve yaklaşık %70/%15/%15 eğitim-doğrulama-test dağılımı oluşturur (`retina-ai-v2/src/prepare_data.py`). Kullanılan manifestte bu bölümler sırasıyla 24.855, 4.969 ve 4.968 görüntü, 7.367, 1.472 ve 1.475 hasta içermekte; üç ikili bölüm karşılaştırmasında hasta örtüşmesi sıfırdır (`retina-ai-v2/outputs/analiz/sizinti_analizi.json`). B3 seed 42 ve 123 iç testlerinde QWK sırasıyla 0,798 ve 0,805, makro-F1 0,612 ve 0,606, sevk edilebilir DR ROC-AUC 0,920 ve 0,923'tür (`retina-ai-v2/outputs/b3/test_b3_seed42.json`; `retina-ai-v2/outputs/b3/test_b3_seed123.json`). Beş modelin TTA olasılıklarını ortalayan toplulukta test, APTOS ve Messidor-2 QWK değerleri 0,820, 0,869 ve 0,700; doğrulamada öğrenilen eşikler uygulandığında 0,841, 0,856 ve 0,740'tır (`retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json`). Messidor-2'de sevk edilebilir DR derece ≥ 2 olarak tanımlandığında beş modelli TTA topluluğunun ROC-AUC değeri 0,950'dir (`retina-ai-v2/src/utils.py`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json`).

**Anahtar kelimeler:** diyabetik retinopati, fundus görüntüsü, EfficientNet, hasta-bazlı bölme, karesel ağırlıklı kappa, dış doğrulama, test-zamanı artırma.

Toplam: 6 cümle; DOĞRU: 5; YANLIŞ: 0; DESTEKSİZ: 1; KAYNAK YOK: 0.


## 1. Giriş

Otomatik fundus analizi, orta ve üzeri diyabetik retinopatiyi “sevk edilebilir DR” olarak ikili biçimde saptamak üzere kullanılabilir [2].

Gulshan ve arkadaşları 128.175 retinal görüntüyle geliştirdikleri derin evrişimli ağı EyePACS-1'de 9.963 görüntü/4.997 hasta ve Messidor-2'de 1.748 görüntü/874 hasta üzerinde doğrulamış; sevk edilebilir DR için ROC-AUC değerlerini sırasıyla 0,991 ve 0,990 bildirmiştir [2]. Yüksek özgüllük çalışma noktasında EyePACS-1 için duyarlılık/özgüllük %90,3/%98,1, Messidor-2 için %87,0/%98,5; yüksek duyarlılık çalışma noktasında aynı değerler sırasıyla %97,5/%93,4 ve %96,1/%93,9'dur [2]. Abràmoff ve arkadaşlarının birinci basamakta yürüttüğü 900 katılımcılı pivotal çalışmada analiz edilebilen 819 katılımcı için duyarlılık %87,2, özgüllük %90,7 ve görüntülenebilirlik %96,1 bulunmuştur [3].

Bu çalışma beş dereceli sınıflandırma uygular. Model seçme ölçütü, sınıflar arasındaki ordinal uzaklığı hesaba katan karesel ağırlıklı kappadır (QWK); hesaplanan diğer ölçütler makro-F1, derece ortalama mutlak hatası, sevk edilebilir DR ROC-AUC, çok sınıflı Brier skoru ve beklenen kalibrasyon hatasıdır (`retina-ai-v2/configs/config_gpu.yaml`; `retina-ai-v2/src/utils.py`). Hasta bazlı veri bölme, dış veri değerlendirmesi, çoklu seed eğitimi, topluluk ve TTA, doğrulama verisinde öğrenilen ordinal eşikler ile ONNX dışa aktarma ayrı betiklerde uygulanır (`retina-ai-v2/src/prepare_data.py`; `retina-ai-v2/src/external_eval.py`; `retina-ai-v2/src/train.py`; `retina-ai-v2/src/ensemble.py`; `retina-ai-v2/src/export_onnx.py`).


## 2. Mevcut Yöntemler

### 2.1. Klasik görüntü işleme ve tele-tarama

Rasta ve arkadaşları aydınlatma düzeltme ve kontrast artırma yöntemlerini klinik görüntüler ile DRIVE görüntülerinde karşılaştırmış; yeşil kanal üzerinde CLAHE kullanımının damar bölütleme duyarlılığını aynı doğruluk düzeyinde %5'e kadar artırdığını bildirmiştir [4].

EyePACS tele-tarama sistemi, hasta başına iki dış ve altı retinal olmak üzere sekiz yüksek çözünürlüklü görüntünün güvenli sunucuya aktarılması ve sertifikalı derecelendiricilerce yorumlanması üzerine kurulmuştur [5]. Kaliforniya pilotunda 2005–2006 arasında 3.562 karşılaşma kaydedilmiş; 2006 sonrasında sistem 120'den fazla birinci basamak noktasına ve 34.000'den fazla taramaya genişlemiş, görmeyi tehdit eden retinopati için sevk oranı %8,21 olarak bildirilmiştir [5].

### 2.2. CNN, transfer öğrenme ve topluluklar

EfficientNet, ağ derinliği, genişliği ve giriş çözünürlüğünü bileşik bir katsayıyla birlikte ölçekler; EfficientNet-B7 ImageNet'te %84,3 top-1 doğruluğa ulaşırken karşılaştırılan en iyi evrişimli ağa göre 8,4 kat küçük ve çıkarımda 6,1 kat hızlı olarak raporlanmıştır [6]. Bu çalışmada ailenin B0 ve B3 üyeleri kullanılmıştır (`retina-ai-v2/configs/config_gpu.yaml`; `retina-ai-v2/configs/config_b3_ordinal.yaml`).

Chilukoti ve arkadaşları transfer öğrenme, CLAHE, Gaussian bulanıklaştırma ve topluluk kullanımını birleştirmiş; EyePACS, APTOS ve Messidor veri kümelerinde sırasıyla 0,901, 0,967 ve 0,944 QWK bildirmiştir [7]. Çalışmamız EfficientNet-B0'ın 42, 123 ve 456 seed'leri ile EfficientNet-B3'ün 42 ve 123 seed'lerini tek başına, mimari içi topluluklar ve beş modelli topluluk olarak değerlendirir (`retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json`).

Papadopoulos ve arkadaşlarının çoklu-örnek öğrenme yöntemi dikdörtgen yamalardan yerel bilgi çıkarıp dikkat mekanizmasıyla birleştirmiş; Kaggle'da 0,961 ve Messidor-2'de 0,976 AUC, piksel düzeyinde lezyon açıklaması bulunan 81 IDRiD görüntüsünde 0,869 AUPRC bildirmiştir [8]. Aynı yöntem dikkat ağırlıklarından lezyon ısı haritaları üretirken bu çalışmanın açıklama modülü son evrişim katmanı gradyanlarından Grad-CAM üretir (`retina-ai-v2/src/gradcam.py`).

### 2.3. Büyük ölçekli doğrulamalar ve yeniden üretim

Ting ve arkadaşlarının sistemi toplam 494.661 retinal görüntüyle incelenmiş; DR eğitimi 76.370 görüntü, DR değerlendirmesi 112.648 görüntü üzerinde yapılmıştır [9]. Birincil doğrulama kümesindeki 14.880 hasta ve 71.896 görüntüde sevk edilebilir DR için AUC 0,936, duyarlılık %90,5 ve özgüllük %91,6; görmeyi tehdit eden DR için AUC 0,958, duyarlılık %100 ve özgüllük %91,1 bulunmuştur [9]. On ek çok etnikli veri kümesindeki 40.752 görüntüde sevk edilebilir DR AUC aralığı 0,889–0,983'tür [9].

Voets ve arkadaşları Gulshan yöntemini halka açık verilerle yeniden uygulamış; Kaggle EyePACS testinde 0,951 ve Messidor-2'de 0,853 AUC elde etmiş, özgün çalışmanın her iki test kümesindeki yaklaşık 0,99 AUC'sini yeniden üretememiştir [10]. Yeniden üretimde özgün, halka açık olmayan eğitim görüntüleri yerine Kaggle EyePACS sürümü; yeniden derecelendirilmiş çoklu uzman etiketi yerine görüntü başına tek DR derecesi kullanılmıştır [10].

### 2.4. Retinal temel modeller

RETFound, 1,6 milyon etiketsiz retinal görüntü üzerinde öz-denetimli olarak ön-eğitilmiş ve etiketli hastalık saptama görevlerine uyarlanmış bir retinal temel modeldir [11]. Çalışma; görmeyi tehdit eden göz hastalıklarının tanı ve prognozu ile kalp yetmezliği ve miyokart enfarktüsü gibi sistemik sonuçların tahmininde daha az etiketli veriyle karşılaştırma modellerinden daha yüksek sonuçlar bildirmiştir [11]. Bu projede RETFound uygulanmamış, ImageNet ön-eğitimli EfficientNet kullanılmıştır (`retina-ai-v2/src/model.py`).

### 2.5. Otonom ve gerçek yaşam sistemleri

Abràmoff ve arkadaşlarının pivotal çalışmasında hedef, en az bir gözde ETDRS düzeyi 35 veya üzeri ve/veya diyabetik maküla ödemi olarak tanımlanan “hafiften fazla DR” idi; 900 kayıtlı katılımcının 892'si işlemleri tamamlamış ve 819'u tam analiz edilebilmiştir [3]. Tam analiz edilebilir grupta 198 katılımcıda hedef hastalık bulunmuş; sistem 173/198 olguyu ve hedef hastalığı olmayan 621 katılımcının 556'sını doğru sınıflandırmıştır [3].

Tayland ulusal tarama programındaki prospektif çalışmada dokuz birinci basamak merkezinde 7.940 kişi taranmış, 7.651'i analize alınmış ve 2.412 kişi (%31,5) DR, maküla ödemi, derecelendirilemeyen görüntü veya düşük görme keskinliği nedeniyle sevk edilmiştir [12]. Görmeyi tehdit eden DR için gerçek zamanlı sistemin doğruluğu %94,7, duyarlılığı %91,4 ve özgüllüğü %95,4; uzman üst-okuyucuların karşılık gelen değerleri %93,5, %84,8 ve %95,5'tir [12].

### 2.6. Literatür karşılaştırması

| Çalışma | Veri | Görev | Ölçüt | Sonuç |
|---|---|---|---|---|
| Gulshan ve ark. [2] | 128.175 geliştirme görüntüsü; EyePACS-1: 9.963 görüntü/4.997 hasta; Messidor-2: 1.748 görüntü/874 hasta | Sevk edilebilir DR | ROC-AUC; duyarlılık/özgüllük | AUC 0,991/0,990; yüksek özgüllük noktasında %90,3/%98,1 ve %87,0/%98,5 |
| Abràmoff ve ark. [3] | 900 kayıt; 819 analiz edilebilir katılımcı | Hafiften fazla DR ve/veya DME | Duyarlılık; özgüllük; görüntülenebilirlik | %87,2; %90,7; %96,1 |
| Ting ve ark. [9] | 494.661 görüntü; birincil doğrulama 14.880 hasta/71.896 görüntü | Sevk edilebilir ve görmeyi tehdit eden DR | AUC; duyarlılık; özgüllük | Sevk edilebilir: 0,936; %90,5; %91,6. Görmeyi tehdit eden: 0,958; %100; %91,1 |
| Voets ve ark. [10] | Halka açık Kaggle EyePACS ve Messidor-2 | Gulshan yeniden üretimi | ROC-AUC | 0,951 ve 0,853 |
| Papadopoulos ve ark. [8] | Kaggle, Messidor-2; 81 açıklamalı IDRiD görüntüsü | Sevk edilebilir DR ve lezyon yerelleştirme | AUC; AUPRC | 0,961; 0,976; lezyon AUPRC 0,869 |
| Chilukoti ve ark. [7] | EyePACS, APTOS, Messidor | Beş dereceli DR | QWK | 0,901; 0,967; 0,944 |
| Messidor-2 karşılaştırması | Gulshan ve ark. [2]; Voets ve ark. [10]; Chilukoti ve ark. [7] | Sevk edilebilir veya beş dereceli DR | ROC-AUC; QWK | Gulshan AUC 0,990; Voets AUC 0,853; Chilukoti QWK 0,944 |
| Ruamviboonsuk ve ark. [12] | 7.940 taranan, 7.651 analiz edilen hasta; dokuz merkez | Görmeyi tehdit eden DR | Doğruluk; duyarlılık; özgüllük | %94,7; %91,4; %95,4 |
| Zhou ve ark. [11] | 1,6 milyon etiketsiz retinal görüntü | Retinal temel model ön-eğitimi ve çoklu hastalık uyarlaması | Karşılaştırmalı görev performansı | Daha az etiketli veriyle karşılaştırma modellerinden yüksek sonuç; özet metinde tek bir birleşik DR ölçütü verilmemiştir |


## 3. Mevcut Yöntemlerin Eksiklikleri

### 3.1. Hasta düzeyinde bağımsızlık ve veri sızıntısı

DeepDRiD veri kümesi 500 hastadan 2.000 standart DR görüntüsü ile 128 hastadan 256 ultra-geniş alan görüntüsü içerir; aynı hastanın iki gözü bulunduğundan görüntü düzeyinde rastgele bölme hasta düzeyinde bağımsızlık sağlamaz [13]. Bu projede incelenen Kaggle hazır bölmesinde testteki 3.374 hastanın 2.822'si eğitim bölümünde de bulunmuş ve 4.971 test görüntüsünün 3.365'i `_aug_` ekli kopya olarak sayılmıştır (`retina-ai-v2/outputs/analiz/sizinti_analizi.json`). Bu nedenle yeniden oluşturulan deney bölmesi hasta kimliğini grup değişkeni olarak kullanır (`retina-ai-v2/src/prepare_data.py`).

### 3.2. Etiket değişkenliği ve referans standart

Krause ve arkadaşlarının retinal uzman uzlaşısını referans aldığı çalışmada uzman uzlaşısı ile göz hekimlerinin çoğunluk kararı arasında 193 uyuşmazlık bulunmuş; bunların %36'sı kaçırılan mikroanevrizma, %20'si artefakt ve %16'sı yanlış sınıflanan kanamayla ilişkilendirilmiştir [14]. Referansa göre QWK uzmanlarda 0,82–0,91, göz hekimlerinde 0,80–0,84 ve algoritmada 0,84 aralığında/değerinde bulunmuştur [14]. Etiket kaynağı ve uzlaşı süreci bu nedenle model ölçütünden ayrı bir belirsizlik kaynağıdır [14].

### 3.3. Sınıf dengesizliği ve komşu dereceler

Beş sınıflı DR çalışmalarını birleştiren meta-analizde duyarlılık No DR için %95,19, Mild için %72,06, Moderate için %84,33, Severe için %75,84 ve PDR için %78,82 olarak raporlanmıştır [15]. Aynı analiz, bitişik non-proliferatif derecelerin ayrımında ölçütlerin sınıflar arasında farklılaştığını göstermektedir [15]. Bu çalışmada eğitim frekanslarından ters oranlı sınıf ağırlıkları hesaplanır ve değerlendirmede sınıf destekleriyle birlikte makro-F1 ve QWK raporlanır (`retina-ai-v2/src/train.py`; `retina-ai-v2/src/utils.py`).

### 3.4. Tek ölçüt ve tek çalışma noktası

Doğruluk, 0→1 hatasıyla 0→4 hatasını aynı sayıda yanlış olarak değerlendirir; QWK ise sınıf uzaklığını karesel ağırlıkla hesaba katar (`retina-ai-v2/src/utils.py`). ROC-AUC çalışma noktasından bağımsız sıralama ölçütüdür; duyarlılık ve özgüllük ise seçilen eşiğe bağlıdır [2]. Bu çalışma QWK, makro-F1, derece-MAE, sevk edilebilir DR ROC-AUC, Brier ve ECE'yi birlikte üretir (`retina-ai-v2/src/utils.py`; `retina-ai-v2/src/evaluate.py`).

### 3.5. Dış veri, cihaz ve iş akışı kayması

Voets yeniden üretimindeki AUC düşüşü, farklı EyePACS dağıtımı, tek etiket ve farklı Messidor-2 dağıtımıyla birlikte gözlenmiştir [10]. Tayland prospektif çalışması ise yalnız algoritma doğruluğunu değil dokuz merkezde gerçek zamanlı sevk akışını ve görüntülerin uzmanlarca üst-okunmasını da değerlendirmiştir [12]. Bu çalışmada dış veri olarak APTOS ve Messidor-2 kullanılmış, iki veri kümesine de eğitim biçimine uyumlu ön işleme uygulanmıştır (`retina-ai-v2/src/harmonize_external.py`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json`).

### 3.6. Açıklanabilirlik ve görüntü kalitesi

Grad-CAM, hedef sınıfın son evrişim katmanına akan gradyanlarını kanal ağırlıklarına dönüştürerek kaba bir sınıf-ayırıcı yerelleştirme haritası üretir ve mimariyi yeniden eğitmeyi gerektirmez [16]. DeepDRiD yarışmasında DR derecelendirme QWK'si 0,82–0,93, görüntü kalitesi doğruluğu 0,65–0,70 aralığında bildirilmiş ve kalite değerlendirmesi ayrı alt görev olarak ele alınmıştır [13]. Bu projenin Grad-CAM modülü bulunmaktadır, ancak bağımsız bir görüntü kalitesi modeli yoktur (`retina-ai-v2/src/gradcam.py`).


## 4. Önerilen Sistem

### 4.1. Görev, sınıf sırası ve veri sözleşmesi

Sabit sınıf sırası 0=No_DR, 1=Mild, 2=Moderate, 3=Severe ve 4=Proliferate_DR'dir (`retina-ai-v2/configs/config_gpu.yaml`). `OrderedImageFolder`, klasör adlarını bu listeyle karşılaştırır; eksik veya beklenmeyen klasör olduğunda yüklemeyi hata ile durdurur (`retina-ai-v2/src/dataset.py`). Bu sıra hem çapraz entropi hedefini hem QWK uzaklığını hem de beklenen derece hesabındaki 0–4 değerlerini belirler (`retina-ai-v2/src/utils.py`; `retina-ai-v2/src/ensemble.py`).

### 4.2. Hasta-bazlı bölme algoritması

Hasta kimliği, dosya gövdesinin başında bir kimlik, ardından `_left`, `-left`, `_right` veya `-right` ve isteğe bağlı bir son ek arayan düzenli ifadeyle çıkarılır; isteğe bağlı CSV eşlemesi sağlanırsa `image/image_id/filename/id_code` ve `patient_id/patient/subject_id` alanları kullanılabilir (`retina-ai-v2/src/prepare_data.py`). Kayıtlar sınıf dizinleri ve dosya adları alfabetik sıralanarak toplanır; grup bölücünün kendi karıştırması seed ile belirlenir (`retina-ai-v2/src/prepare_data.py`).

İlk aşamada test hedef oranı h=0,15 için n_splits=max(2, round(1/h))=7 olan, `shuffle=True` ve `random_state=42` ayarlı StratifiedGroupKFold'un ilk bölümü alınır (`retina-ai-v2/src/prepare_data.py`). İkinci aşamada ilk bölmeden kalan kayıtlar için doğrulama hedef oranı 0,15/(1−0,15)=0,17647 olarak hesaplanır; n_splits=6 ve `random_state=43` ile aynı yöntem uygulanır (`retina-ai-v2/src/prepare_data.py`). StratifiedGroupKFold `ValueError` üretirse aynı oran ve seed ile tek bölümlü GroupShuffleSplit'e geçilir (`retina-ai-v2/src/prepare_data.py`). Herhangi bir kimlik çıkarılamazsa GPU yapılandırmasındaki `on_missing_id: error` işlemi durdurur; `warn_fallback` seçeneği kullanılırsa her sınıf içinde seed'li görüntü düzeyi karıştırmaya dönülür (`retina-ai-v2/configs/config_gpu.yaml`; `retina-ai-v2/src/prepare_data.py`).

### 4.3. Ön işleme ve renk uyumu

`is_color`, R–G ve G–B kanal çiftlerindeki ortalama mutlak farkların ortalamasını hesaplar ve değer 8,0'dan büyükse görüntüyü renkli kabul eder (`retina-ai-v2/src/preprocess.py`; `retina-ai-v2/outputs/preprocess.json`). Renkli görüntüde yeşil kanal seçilir; değeri 10'dan büyük piksellerin sınırlayıcı kutusu kırpılır, görüntü INTER_AREA ile 512 × 512'e ölçeklenir ve clipLimit=2,0, tileGridSize=8×8 CLAHE uygulanır (`retina-ai-v2/src/preprocess.py`). Tek kanal üç kez yığılarak üç kanallı RGB biçimine getirilir (`retina-ai-v2/src/preprocess.py`).

Renk uyumundan sonra gri eşik 10 üstündeki en büyük dış konturun sınırlayıcı kutusu alınarak siyah kenar kırpılır (`retina-ai-v2/src/preprocess.py`). Ben Graham düzeltmesinde σx=σy=10,0 Gaussian bulanık görüntü oluşturulur ve çıktı `4,0×girdi − 4,0×bulanık + 128,0` ile hesaplanır (`retina-ai-v2/src/preprocess.py`; `retina-ai-v2/configs/config_gpu.yaml`). Doğrulama, test ve çıkarım görüntüsü 384 × 384'e boyutlandırılır; tensöre çevrilip ImageNet ortalaması (0,485; 0,456; 0,406) ve standart sapması (0,229; 0,224; 0,225) ile normalize edilir (`retina-ai-v2/src/dataset.py`).

### 4.4. Çevrim içi veri artırma

Eğitim dönüşümleri sırasıyla ön işleme, ölçek aralığı 0,85–1,00 olan RandomResizedCrop(384), RandomHorizontalFlip, ±15° RandomRotation, parlaklık 0,2/kontrast 0,2/doygunluk 0,1 ColorJitter, tensöre dönüşüm ve ImageNet normalizasyonudur (`retina-ai-v2/src/dataset.py`). Torchvision varsayılanları nedeniyle yatay çevirme olasılığı 0,5, RandomRotation uygulanma olasılığı 1,0 ve ColorJitter uygulanma olasılığı 1,0'dır; RandomResizedCrop en-boy oranı kodda değiştirilmediği için kitaplık varsayılanını kullanır (`retina-ai-v2/src/dataset.py`). Eğitim kodunda dikey çevirme, Mixup veya CutMix yoktur (`retina-ai-v2/src/dataset.py`; `retina-ai-v2/src/train.py`).

### 4.5. Mimari ve optimizasyon

Model torchvision ImageNet ağırlıklarıyla başlatılan EfficientNet-B0 veya EfficientNet-B3'tür; özgün sınıflandırıcı, dropout ve omurganın son özellik sayısından beş logite giden doğrusal katmanla değiştirilir (`retina-ai-v2/src/model.py`). B0 yapılandırmasında dropout 0,3, başlangıç öğrenme oranı 0,0003, ağırlık azalması 0,00001, batch büyüklüğü 24, üst sınır 25 epoch ve erken durdurma sabrı beş epoch'tur (`retina-ai-v2/configs/config_gpu.yaml`). B3 yapılandırmasında giriş boyutu 448, dropout 0,4, başlangıç öğrenme oranı 0,0002, ağırlık azalması 0,0001, batch büyüklüğü 16, üst sınır 20 epoch, erken durdurma sabrı dört epoch, ısınma ve omurga dondurma süresi birer epoch'tur; sınıf ağırlıkları, zamanlayıcı ve karma hassasiyet etkindir (`retina-ai-v2/configs/config_b3_ordinal.yaml`).

B0 yapılandırmasında ilk iki epoch'ta sınıflandırıcı dışındaki parametrelerin `requires_grad` değeri kapatılır; üçüncü epoch başında omurga açılır (`retina-ai-v2/src/train.py`; `retina-ai-v2/configs/config_gpu.yaml`). İlk iki epoch doğrusal ısınmada öğrenme oranı sırasıyla 0,5 ve 1,0 çarpanına getirilir; sonraki epoch'larda kosinüs zamanlayıcı kullanılır (`retina-ai-v2/src/train.py`; `retina-ai-v2/outputs/logs_gpu/history.json`). CUDA aygıtında `torch.autocast` ve GradScaler ile otomatik karma hassasiyet etkindir (`retina-ai-v2/src/train.py`; `retina-ai-v2/configs/config_gpu.yaml`). B0 yapılandırmasında en iyi checkpoint doğrulama QWK'si arttığında yazılır ve beş ardışık iyileşmesiz epoch sonunda eğitim durur (`retina-ai-v2/src/train.py`; `retina-ai-v2/configs/config_gpu.yaml`).

### 4.6. Sınıf ağırlıkları ve kayıp

Eğitim bölümünde sınıf c için örnek sayısı n_c, toplam örnek sayısı N ve sınıf sayısı C=5 olmak üzere ağırlık α_c=N/(C·n_c) biçiminde hesaplanır (`retina-ai-v2/src/train.py`). Doğru sınıfı y_i olan örnekler için sınıf-ağırlıklı çapraz entropi, `Σ_i α_(y_i)·[−ln p(y_i|x_i)] / Σ_i α_(y_i)` biçiminde hesaplanır (`retina-ai-v2/src/train.py`). GPU yapılandırmasında `use_class_weights: true` olduğundan bu ağırlıklar etkindir (`retina-ai-v2/configs/config_gpu.yaml`).

B3 deneyinde kayıp, sınıf-ağırlıklı çapraz entropi ile SmoothL1 teriminin toplamıdır. Beklenen derece, her sınıf olasılığının sınıf derecesiyle çarpımlarının toplamı, yani p0·0 + p1·1 + p2·2 + p3·3 + p4·4 olarak hesaplanır; SmoothL1 bu beklenen derece ile gerçek etiket arasında uygulanır. Ordinal terimin ağırlığı 1,0'dır (`retina-ai-v2/src/train.py`; `retina-ai-v2/configs/config_b3_ordinal.yaml`).

### 4.7. Ölçütler ve güven aralıkları

K sınıf için gözlenen karışıklık matrisi O ve marjinallerden beklenen matris E kullanılarak ağırlık w_ij=(i−j)²/(K−1)² ve QWK κ_Q=1−[Σ_i,j w_ij O_ij]/[Σ_i,j w_ij E_ij] biçiminde tanımlanır; uygulama `cohen_kappa_score(..., weights="quadratic")` çağrısını kullanır (`retina-ai-v2/src/utils.py`). Makro-F1, her sınıfın F1_c=2·precision_c·recall_c/(precision_c+recall_c) değerlerinin ağırlıksız ortalamasıdır (`retina-ai-v2/src/utils.py`). Sevk edilebilir DR ikili hedefi y≥2, olasılığı p_2+p_3+p_4 olarak tanımlanır (`retina-ai-v2/src/utils.py`).

Derece-MAE=(1/N)Σ_i|y_i−ŷ_i| biçimindedir (`retina-ai-v2/src/utils.py`). Çok sınıflı Brier skoru (1/N)Σ_iΣ_c(p_ic−1[y_i=c])² olarak hesaplanır (`retina-ai-v2/src/utils.py`). ECE için en yüksek sınıf olasılığı güven, argmax doğruluğu sonuç olarak alınır; [0,1] aralığı 15 eşit kutuya bölünür ve ECE=Σ_b(|B_b|/N)·|acc(B_b)−conf(B_b)| hesaplanır (`retina-ai-v2/src/utils.py`; `retina-ai-v2/configs/config_gpu.yaml`).

Hasta-bootstrap yöntemi benzersiz hasta kimliklerinden yerine koymalı N_hasta seçim yapar, seçilen hastalara ait bütün görüntüleri birlikte örnekler ve bu işlemi 1.000 kez tekrarlar (`retina-ai-v2/src/utils.py`; `retina-ai-v2/configs/config_gpu.yaml`). QWK, makro-F1 ve sevk edilebilir DR ROC-AUC için nokta tahmini ile bootstrap dağılımının %2,5 ve %97,5 yüzdelikleri raporlanır (`retina-ai-v2/src/utils.py`).

### 4.8. Topluluk, TTA ve ordinal eşikler

Her checkpoint için özgün görüntünün ve yatay çevrilmiş tensörün softmax olasılıkları ayrı kaydedilir; TTA olasılığı bu iki vektörün aritmetik ortalamasıdır (`retina-ai-v2/src/ensemble.py`). Topluluk varyantları üç B0, iki B3 veya beş modelin seçilen özgün/TTA olasılıklarını aritmetik olarak ortalar (`retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json`).

Eşiksiz tahmin argmax ile yapılır (`retina-ai-v2/src/ensemble.py`). Eşikli tahminde önce beklenen derece s=p·[0,1,2,3,4] hesaplanır; başlangıç eşikleri (0,5; 1,5; 2,5; 3,5) üç koordinat inişi turunda sırayla güncellenir (`retina-ai-v2/src/ensemble.py`). Her eşik için mevcut değerin ±0,5 çevresindeki 41 eşit aday doğrulama QWK'sine göre taranır; öğrenilen sıralı eşikler test, APTOS ve Messidor-2'ye değiştirilmeden uygulanır (`retina-ai-v2/src/ensemble.py`). B0x3 için eşikler (0,725; 1,575; 2,225; 3,175), B3x2 için (0,750; 1,425; 2,175; 2,975), beş modelli topluluk için (0,725; 1,500; 2,100; 3,000)'dır (`retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`).

### 4.9. Grad-CAM, ONNX ve masaüstü çıkarımı

Grad-CAM uygulaması son evrişim katmanının ileri aktivasyonlarını ve hedef sınıf gradyanlarını yakalar; gradyanları uzamsal ortalayarak kanal ağırlıkları üretir, ağırlıklı aktivasyon toplamına ReLU uygulayıp haritayı giriş boyutuna getirir (`retina-ai-v2/src/gradcam.py`). Bu işlem Grad-CAM yönteminin hedef sınıf gradyanlarıyla kaba yerelleştirme tanımını uygular [16].

ONNX dışa aktarma, eğitilmiş PyTorch modelini softmax katmanıyla sarar, sabit 1×3×384×384 girdiyle opset 17 biçiminde `image` girişli ve `probabilities` çıkışlı model üretir (`retina-ai-v2/src/export_onnx.py`). Dışa aktarılan model CPUExecutionProvider ile ONNX Runtime'da çalıştırılır ve PyTorch olasılıklarına rtol=10⁻³, atol=10⁻⁴ toleransıyla eşitliği doğrulanır (`retina-ai-v2/src/export_onnx.py`). Masaüstü çıkarım sözleşmesi, görüntünün `preprocess.json` içindeki kırpma, renk uyumu, boyutlandırma ve normalizasyon parametreleriyle hazırlanıp ONNX Runtime'a verilmesi ve `probabilities` adlı beş sınıflı çıktının okunmasıdır (`retina-ai-v2/src/export_onnx.py`; `retina-ai-v2/outputs/preprocess.json`).


## 5. Deney ve Sonuçlar

### 5.1. Veri sızıntısı analizi

| Bölüm/karşılaştırma | Görüntü | Hasta | `_aug_` kopyası | Eğitimle ortak hasta |
|---|---:|---:|---:|---:|
| Hazır eğitim | 34.792 | 10.314 | 23.620 | — |
| Hazır doğrulama | 9.940 | 5.334 | 6.766 | 4.309 |
| Hazır test | 4.971 | 3.374 | 3.365 | 2.822 |
| Yeni eğitim | 24.855 | 7.367 | — | — |
| Yeni doğrulama | 4.969 | 1.472 | — | 0 |
| Yeni test | 4.968 | 1.475 | — | 0 |

Yeni eğitim–test, eğitim–doğrulama ve doğrulama–test hasta kesişimlerinin üçü de sıfırdır (`retina-ai-v2/outputs/analiz/sizinti_analizi.json`).

### 5.2. Seed 42 iç test sonuçları

Seed 42 modelinin iç test QWK'si 0,7770 (%95 hasta-bootstrap GA 0,7448–0,8056), makro-F1'i 0,6028 (0,5719–0,6326) ve sevk edilebilir DR ROC-AUC'si 0,9084'tür (0,8903–0,9239) (`retina-ai-v2/outputs/logs/metrics.json`). Derece-MAE 0,5632, Brier 0,5344 ve ECE 0,0659'dur (`retina-ai-v2/outputs/logs/metrics.json`).

| Sınıf | Precision | Recall | Özgüllük | F1 | One-vs-rest AUC | Destek |
|---|---:|---:|---:|---:|---:|---:|
| No_DR | 0,5311 | 0,7430 | 0,8347 | 0,6194 | 0,8928 | 1.000 |
| Mild | 0,5591 | 0,4923 | 0,9057 | 0,5235 | 0,8436 | 971 |
| Moderate | 0,5230 | 0,4670 | 0,8926 | 0,4934 | 0,8285 | 1.000 |
| Severe | 0,6736 | 0,6116 | 0,9254 | 0,6411 | 0,8828 | 999 |
| Proliferate_DR | 0,7702 | 0,7054 | 0,9471 | 0,7364 | 0,9334 | 998 |

Tablodaki değerler `retina-ai-v2/outputs/logs/per_class.csv` dosyasından alınmıştır.

![Şekil 1. İç test karışıklık matrisi](sekiller/confusion_matrix.png)

![Şekil 2. İç test sevk edilebilir DR ROC eğrisi](sekiller/roc_referable.png)

![Şekil 3. İç test güvenilirlik grafiği](sekiller/reliability.png)

### 5.3. APTOS ham ve uyumlu değerlendirme

| Girdi | QWK | Makro-F1 | Derece-MAE | Brier | ECE | Sevk edilebilir ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Ham APTOS | −0,1745 | 0,1461 | 1,3790 | 0,8578 | 0,2151 | 0,5386 |
| Uyumlu APTOS | 0,8367 | 0,4017 | 0,4317 | 0,5694 | 0,1136 | 0,9582 |

Ham sonuçlar `retina-ai-v2/outputs/external/metrics_ham.json`, uyumlu sonuçlar `retina-ai-v2/outputs/external/metrics_uyumlu.json` dosyasındandır.

Ham APTOS karışıklık matrisi, satırlar gerçek ve sütunlar tahmin edilen 0–4 dereceler olmak üzere şöyledir (`retina-ai-v2/outputs/external/metrics_ham.json`):

| Gerçek \ Tahmin | 0 | 1 | 2 | 3 | 4 |
|---:|---:|---:|---:|---:|---:|
| 0 | 816 | 710 | 163 | 29 | 87 |
| 1 | 255 | 92 | 18 | 1 | 4 |
| 2 | 781 | 99 | 95 | 4 | 20 |
| 3 | 150 | 11 | 28 | 0 | 4 |
| 4 | 243 | 25 | 18 | 0 | 9 |

Uyumlu APTOS karışıklık matrisi şöyledir (`retina-ai-v2/outputs/external/metrics_uyumlu.json`):

| Gerçek \ Tahmin | 0 | 1 | 2 | 3 | 4 |
|---:|---:|---:|---:|---:|---:|
| 0 | 1.772 | 1 | 32 | 0 | 0 |
| 1 | 67 | 0 | 219 | 83 | 1 |
| 2 | 20 | 0 | 343 | 633 | 3 |
| 3 | 1 | 0 | 28 | 149 | 15 |
| 4 | 13 | 0 | 78 | 128 | 76 |

![Şekil 4. APTOS ham ve uyumlu ön işleme ölçütleri](sekiller/aptos_uyum.png)

![Şekil 5. Uyumlu APTOS karışıklık matrisi](sekiller/aptos_cm.png)

### 5.4. Messidor-2 dış doğrulama verisi

Messidor-2 değerlendirmesi 1.744 derecelendirilebilir görüntü içerir; derece 0–4 dağılımı sırasıyla 1.017, 270, 347, 75 ve 35'tir (`retina-ai-v2/outputs/ensemble/messidor_dagilim.txt`). APTOS'ta kullanılan biçim uyumu Messidor-2'ye de uygulanmış; yeşil kanal seçilmiş, eşik 10 üzerindeki retina alanı kırpılmış, görüntü 512 × 512 boyutuna getirilmiş ve CLAHE uygulanmıştır (`retina-ai-v2/src/harmonize_external.py`). Bu çalışmada sevk edilebilir DR, gerçek derecenin 2 veya üzerinde olması; sevk olasılığı ise 2, 3 ve 4. sınıf olasılıklarının toplamı olarak tanımlanır (`retina-ai-v2/src/utils.py`). Gulshan ve arkadaşlarının Messidor-2 sevk edilebilir DR tanımı orta veya daha ileri DR, sevk edilebilir diyabetik maküla ödemi ya da her ikisini içerir [2].

### 5.5. B0 ve B3 çoklu seed sonuçları

| Seed | İç test QWK | Makro-F1 | Derece-MAE | Brier | ECE | Sevk ROC-AUC | Uyumlu APTOS QWK | Makro-F1 | Sevk ROC-AUC |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 42 | 0,7770 | 0,6028 | 0,5632 | 0,5344 | 0,0659 | 0,9084 | 0,8367 | 0,4017 | 0,9582 |
| 123 | 0,7926 | 0,6037 | 0,5326 | 0,5402 | 0,1388 | 0,9178 | 0,8425 | 0,4697 | 0,9622 |
| 456 | 0,7952 | 0,5998 | 0,5378 | 0,5318 | 0,0659 | 0,9128 | 0,8433 | 0,4752 | 0,9671 |

Seed 42 iç ve APTOS değerleri sırasıyla `retina-ai-v2/outputs/logs/metrics.json` ile `retina-ai-v2/outputs/external/metrics_uyumlu.json`; diğer değerler `retina-ai-v2/outputs/seeds/test_123.json`, `test_456.json`, `aptos_123/metrics.json` ve `aptos_456/metrics.json` dosyalarındandır.

![Şekil 6. Seed 42, 123 ve 456 için iç test ve APTOS ölçütleri](sekiller/coklu_seed.png)

EfficientNet-B3 sonuçları şöyledir:

| Seed | İç test QWK | Makro-F1 | Derece-MAE | Brier | ECE | Sevk ROC-AUC |
|---:|---:|---:|---:|---:|---:|---:|
| 42 | 0,798 | 0,612 | 0,520 | 0,539 | 0,103 | 0,920 |
| 123 | 0,805 | 0,606 | 0,520 | 0,524 | 0,071 | 0,923 |

Değerler `retina-ai-v2/outputs/b3/test_b3_seed42.json` ve `retina-ai-v2/outputs/b3/test_b3_seed123.json` dosyalarındandır. Eğitim geçmişleri seed 42 için sekiz, seed 123 için yedi epoch kaydeder (`retina-ai-v2/outputs/b3/logs_s42/history.json`; `retina-ai-v2/outputs/b3/logs_s123/history.json`).

### 5.6. Topluluk, TTA ve eşik sonuçları

| Varyant | Test QWK | Test F1 | Test AUC | Test doğr. | APTOS QWK | APTOS F1 | APTOS AUC | APTOS doğr. | Messidor-2 QWK | Messidor-2 F1 | Messidor-2 AUC | Messidor-2 doğr. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tek:seed42 | 0,777 | 0,603 | 0,908 | 0,605 | 0,837 | 0,402 | 0,958 | 0,639 | 0,653 | 0,468 | 0,920 | 0,691 |
| tek:seed123 | 0,792 | 0,605 | 0,918 | 0,606 | 0,843 | 0,470 | 0,962 | 0,687 | 0,685 | 0,502 | 0,930 | 0,693 |
| tek:seed456 | 0,795 | 0,600 | 0,913 | 0,600 | 0,843 | 0,475 | 0,967 | 0,721 | 0,562 | 0,434 | 0,907 | 0,663 |
| tek:b3s42 | 0,798 | 0,613 | 0,920 | 0,612 | 0,849 | 0,447 | 0,966 | 0,667 | 0,761 | 0,536 | 0,942 | 0,732 |
| tek:b3s123 | 0,805 | 0,606 | 0,923 | 0,614 | 0,843 | 0,437 | 0,965 | 0,650 | 0,728 | 0,475 | 0,945 | 0,705 |
| B0x3 | 0,814 | 0,628 | 0,926 | 0,627 | 0,863 | 0,464 | 0,966 | 0,705 | 0,650 | 0,483 | 0,935 | 0,694 |
| B0x3+eşik | 0,836 | 0,553 | 0,926 | 0,561 | 0,858 | 0,490 | 0,966 | 0,658 | 0,669 | 0,416 | 0,935 | 0,657 |
| B3x2 | 0,813 | 0,628 | 0,929 | 0,629 | 0,863 | 0,443 | 0,968 | 0,668 | 0,765 | 0,530 | 0,950 | 0,729 |
| B3x2+eşik | 0,836 | 0,510 | 0,929 | 0,523 | 0,852 | 0,436 | 0,968 | 0,608 | 0,784 | 0,471 | 0,950 | 0,681 |
| tümü5 | 0,820 | 0,640 | 0,932 | 0,640 | 0,869 | 0,464 | 0,968 | 0,698 | 0,700 | 0,505 | 0,950 | 0,716 |
| tümü5+eşik | 0,841 | 0,514 | 0,932 | 0,530 | 0,856 | 0,458 | 0,968 | 0,623 | 0,740 | 0,438 | 0,950 | 0,664 |
| tek:seed42+eşik | 0,813 | 0,487 | 0,908 | 0,504 | 0,822 | 0,396 | 0,958 | 0,554 | 0,710 | 0,459 | 0,920 | 0,637 |
| tek:seed123+eşik | 0,820 | 0,565 | 0,918 | 0,570 | 0,855 | 0,534 | 0,962 | 0,711 | 0,690 | 0,454 | 0,930 | 0,665 |
| tek:seed456+eşik | 0,821 | 0,501 | 0,913 | 0,517 | 0,854 | 0,503 | 0,967 | 0,681 | 0,596 | 0,409 | 0,907 | 0,641 |
| tek:b3s42+eşik | 0,818 | 0,492 | 0,920 | 0,509 | 0,840 | 0,410 | 0,966 | 0,577 | 0,781 | 0,498 | 0,942 | 0,671 |
| tek:b3s123+eşik | 0,821 | 0,488 | 0,923 | 0,507 | 0,844 | 0,459 | 0,965 | 0,626 | 0,765 | 0,447 | 0,945 | 0,659 |

`tümü5` satırı TTA içeren beş modelli topluluktur; kaynak dosyalardaki `topluluk+TTA` satırıyla aynı değerleri taşır. Tablodaki bütün değerler `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json` ve `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json` dosyalarındandır. Eşik uygulaması olasılıkları değiştirmediği için aynı varyantın eşikli ve eşiksiz ROC-AUC değerleri aynıdır (`retina-ai-v2/src/ensemble.py`).


## 6. Sınırlamalar

Birinci sınırlama, kullanılan eğitim etiketlerinin bu çalışma içinde çoklu uzman uzlaşısıyla yeniden derecelendirilmemesidir; literatürde 193 çoğunluk-uzlaşı uyuşmazlığı ve uzmanlar arasında 0,82–0,91 QWK aralığı bildirilmiştir [14]. İkinci sınırlama, iç test manifestinde `_aug_` ekli görüntülerin bulunmasıdır; hasta ayrıklığı sağlansa da bu dosyalar özgün kaynak görüntülerden türetilmiş olabilir (`retina-ai-v2/outputs/analiz/sizinti_analizi.json`). Üçüncü sınırlama, APTOS ham sonucunda QWK'nin −0,1745, uyumlu sonucunda 0,8367 olması ve iki değer arasındaki farkın 1,0111 olmasıdır (`retina-ai-v2/outputs/external/metrics_ham.json`; `retina-ai-v2/outputs/external/metrics_uyumlu.json`).

Dördüncü sınırlama, Mild sınıfının uyumlu APTOS karışıklık matrisinde hiçbir örnekte tahmin edilmemesi ve 370 Mild görüntünün 219'unun Moderate, 83'ünün Severe olarak sınıflanmasıdır (`retina-ai-v2/outputs/external/metrics_uyumlu.json`). Beşinci sınırlama, eşiklerin yalnız doğrulama QWK'sini eniyilemesi; beş modelli TTA topluluğunda eşik uygulaması test makro-F1'ini 0,6404'ten 0,5136'ya ve doğruluğu 0,6401'den 0,5300'a düşürmüştür (`retina-ai-v2/src/ensemble.py`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`). Altıncı sınırlama, Grad-CAM modülü bulunmasına karşın nicel lezyon yerelleştirme doğrulaması ve bağımsız görüntü kalitesi sınıflandırmasının yapılmamış olmasıdır (`retina-ai-v2/src/gradcam.py`; `retina-ai-v2/src/model.py`).

Yedinci sınırlama, bootstrap biriminin dosya adından çıkarılan hasta kimliğine bağlı olması; kimliği çıkarılamayan değerlendirme dosyalarında dosya gövdesinin ayrı hasta birimi olarak kullanılmasıdır (`retina-ai-v2/src/evaluate.py`). Sekizinci sınırlama, sonuçların retrospektif veri kümelerine dayanması ve birinci basamak iş akışında prospektif sevk sonucu üretmemesidir; gerçek zamanlı, çok merkezli iş akışı değerlendirmesi literatürde ayrı bir prospektif tasarımla yapılmıştır [12]. Dokuzuncu sınırlama, ONNX eşdeğerliğinin rastgele tek bir tensörde sayısal yakınlıkla doğrulanması; cihaz, işletim sistemi ve masaüstü uygulama sürümleri arasında uçtan uca performans çalışması yapılmamasıdır (`retina-ai-v2/src/export_onnx.py`).

Toplam: 9 cümle; DOĞRU: 8; YANLIŞ: 1; DESTEKSİZ: 0; KAYNAK YOK: 0.


## 7. Sonuç

Hasta-bazlı yeniden bölme, hazır veri bölümündeki 2.822 eğitim–test ortak hastasını sıfıra indirmiştir (`retina-ai-v2/outputs/analiz/sizinti_analizi.json`). EfficientNet-B3 seed 42 ve 123 iç testlerinde QWK 0,798 ve 0,805, makro-F1 0,612 ve 0,606, sevk edilebilir DR ROC-AUC 0,920 ve 0,923 üretmiştir (`retina-ai-v2/outputs/b3/test_b3_seed42.json`; `retina-ai-v2/outputs/b3/test_b3_seed123.json`). Beş modelli TTA topluluğunun test, APTOS ve Messidor-2 QWK değerleri 0,820, 0,869 ve 0,700; sevk edilebilir DR ROC-AUC değerleri 0,932, 0,968 ve 0,950'dir. Doğrulamada öğrenilen ordinal eşikler QWK değerlerini aynı sırayla 0,841, 0,856 ve 0,740 olarak değiştirmiştir (`retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json`). Sistem; sabit ön işleme meta verisi, opset 17 ONNX modeli ve CPU ONNX Runtime doğrulaması üretmektedir (`retina-ai-v2/src/export_onnx.py`; `retina-ai-v2/outputs/preprocess.json`).


## Kaynaklar

[1] Wu, L., Fernandez-Loaiza, P., Sauma, J., Hernandez-Bogantes, E., & Masis, M. (2013). Classification of diabetic retinopathy and diabetic macular edema. *World Journal of Diabetes, 4*(6), 290–294. DOI: 10.4239/wjd.v4.i6.290.

[2] Gulshan, V., Peng, L., Coram, M., Stumpe, M. C., Wu, D., Narayanaswamy, A., Venugopalan, S., Widner, K., Madams, T., Cuadros, J., Kim, R., Raman, R., Nelson, P. C., Mega, J. L., & Webster, D. R. (2016). Development and validation of a deep learning algorithm for detection of diabetic retinopathy in retinal fundus photographs. *JAMA, 316*(22), 2402–2410. DOI: 10.1001/jama.2016.17216.

[3] Abràmoff, M. D., Lavin, P. T., Birch, M., Shah, N., & Folk, J. C. (2018). Pivotal trial of an autonomous AI-based diagnostic system for detection of diabetic retinopathy in primary care offices. *NPJ Digital Medicine, 1*, 39. DOI: 10.1038/s41746-018-0040-6.

[4] Rasta, S. H., Partovi, M. E., Seyedarabi, H., & Javadzadeh, A. (2015). A comparative study on preprocessing techniques in diabetic retinopathy retinal images: illumination correction and contrast enhancement. *Journal of Medical Signals and Sensors, 5*(1), 40–48. DOI: 10.4103/2228-7477.150414.

[5] Cuadros, J., & Bresnick, G. (2009). EyePACS: an adaptable telemedicine system for diabetic retinopathy screening. *Journal of Diabetes Science and Technology, 3*(3), 509–516. DOI: 10.1177/193229680900300315.

[6] Tan, M., & Le, Q. V. (2019). EfficientNet: Rethinking model scaling for convolutional neural networks. *arXiv:1905.11946*.

[7] Chilukoti, S. V., Shan, L., Tida, V. S., Maida, A. S., & Hei, X. (2024). A reliable diabetic retinopathy grading via transfer learning and ensemble learning with quadratic weighted kappa metric. *BMC Medical Informatics and Decision Making, 24*(1), 37. DOI: 10.1186/s12911-024-02446-x.

[8] Papadopoulos, A., Topouzis, F., & Delopoulos, A. (2021). An interpretable multiple-instance approach for the detection of referable diabetic retinopathy in fundus images. *Scientific Reports, 11*(1), 14326. DOI: 10.1038/s41598-021-93632-8.

[9] Ting, D. S. W., Cheung, C. Y., Lim, G., Tan, G. S. W., Quang, N. D., Gan, A., et al. (2017). Development and validation of a deep learning system for diabetic retinopathy and related eye diseases using retinal images from multiethnic populations with diabetes. *JAMA, 318*(22), 2211–2223. DOI: 10.1001/jama.2017.18152.

[10] Voets, M., Møllersen, K., & Bongo, L. A. (2019). Reproduction study using public data of: Development and validation of a deep learning algorithm for detection of diabetic retinopathy in retinal fundus photographs. *PLOS ONE, 14*(6), e0217541. DOI: 10.1371/journal.pone.0217541.

[11] Zhou, Y., Chia, M. A., Wagner, S. K., Ayhan, M. S., Williamson, D. J., Struyven, R. R., et al. (2023). A foundation model for generalizable disease detection from retinal images. *Nature, 622*(7981), 156–163. DOI: 10.1038/s41586-023-06555-x.

[12] Ruamviboonsuk, P., Tiwari, R., Sayres, R., Nganthavee, V., Hemarat, K., Kongprayoon, A., et al. (2022). Real-time diabetic retinopathy screening by deep learning in a multisite national screening programme: a prospective interventional cohort study. *The Lancet Digital Health, 4*(4), e235–e244. DOI: 10.1016/S2589-7500(22)00017-6.

[13] Liu, R., Wang, X., Wu, Q., Dai, L., Fang, X., Yan, T., et al. (2022). DeepDRiD: Diabetic retinopathy-grading and image quality estimation challenge. *Patterns, 3*(6), 100512. DOI: 10.1016/j.patter.2022.100512.

[14] Krause, J., Gulshan, V., Rahimy, E., Karth, P., Widner, K., Corrado, G. S., Peng, L., & Webster, D. R. (2018). Grader variability and the importance of reference standards for evaluating machine learning models for diabetic retinopathy. *Ophthalmology, 125*(8), 1264–1272. DOI: 10.1016/j.ophtha.2018.01.034.

[15] Yan, X., Lei, S., Hu, L., Qin, M., & Wu, N. (2026). Diagnostic accuracy and clinical performance of deep learning models for grading diabetic retinopathy: a systematic review and meta-analysis. *Frontiers in Endocrinology, 17*, 1853785. DOI: 10.3389/fendo.2026.1853785.

[16] Selvaraju, R. R., Cogswell, M., Das, A., Vedantam, R., Parikh, D., & Batra, D. (2016). Grad-CAM: Visual explanations from deep networks via gradient-based localization. *arXiv:1610.02391*.
