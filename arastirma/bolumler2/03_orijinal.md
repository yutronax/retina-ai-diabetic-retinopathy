## 2. Mevcut Yöntemler

### 2.1. Klasik görüntü işleme ve tele-tarama

Rasta ve arkadaşları aydınlatma düzeltme ve kontrast artırma yöntemlerini klinik görüntüler ile DRIVE görüntülerinde karşılaştırmış; yeşil kanal üzerinde CLAHE kullanımının damar bölütleme duyarlılığını aynı doğruluk düzeyinde %5'e kadar artırdığını bildirmiştir [4]. Bu yaklaşım, retina damarlarının ve küçük lezyonların yerel kontrastını ağ girdisinden önce değiştiren sabit bir ön işleme ailesidir [4].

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

Abràmoff ve arkadaşlarının pivotal çalışmasında hedef, en az bir gözde ETDRS düzeyi 35 veya üzeri ve/veya diyabetik maküla ödemi olarak tanımlanan “hafiften fazla DR” idi; 900 kayıtlı katılımcının 892'si işlemleri tamamlamış ve 819'u tam analiz edilebilmiştir [3]. Analiz grubunda 198 katılımcıda (%23,8) hedef hastalık bulunmuş; sistem 173/198 olguyu ve hedef hastalığı olmayan 621 katılımcının 556'sını doğru sınıflandırmıştır [3].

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

