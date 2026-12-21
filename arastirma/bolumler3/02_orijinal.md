## 1. Giriş

Otomatik fundus analizi, orta ve üzeri diyabetik retinopatiyi (DR) “sevk edilebilir DR” olarak ikili biçimde saptamak üzere kullanılabilir [1]. Gulshan ve arkadaşları, 128.175 retinal görüntüyle geliştirilen ağı EyePACS-1'de 9.963 görüntü/4.997 hasta ve Messidor-2'de 1.748 görüntü/874 hasta üzerinde doğrulamış; sevk edilebilir DR için AUC değerlerini sırasıyla 0,991 ve 0,990 bildirmiştir [1]. Abràmoff ve arkadaşlarının 900 katılımcılı kilit klinik çalışmasında analiz edilebilen 819 katılımcı için duyarlılık %87,2, özgüllük %90,7 ve görüntülenebilirlik %96,1 bulunmuştur [2].

### 1.1. İlgili Çalışmalar

Ön işleme bağlamında yeşil kanal üzerinde kontrast sınırlamalı uyarlamalı histogram eşitlemenin damar bölütleme duyarlılığını aynı doğruluk düzeyinde %5'e kadar artırdığı bildirilmiştir [3]. EyePACS tele-tarama sistemi, hasta başına sekiz yüksek çözünürlüklü görüntünün aktarılması ve sertifikalı derecelendiricilerce yorumlanması üzerine kurulmuş; 2006 sonrasında 120'den fazla birinci basamak noktasına ve 34.000'den fazla taramaya genişlemiştir [4].

EfficientNet, ağ derinliği, genişliği ve giriş çözünürlüğünü birlikte ölçekler [5]. Transfer öğrenmesi, Gauss bulanıklaştırması, kontrast artırma ve topluluk kullanımını birleştiren beş dereceli bir çalışmada EyePACS, APTOS ve Messidor için sırasıyla 0,901, 0,967 ve 0,944 QWK bildirilmiştir [6]. Çoklu örnek öğrenmesiyle Kaggle ve Messidor-2'de 0,961 ve 0,976 AUC, 81 IDRiD görüntüsünde 0,869 AUPRC raporlanmıştır [7].

Büyük ölçekli bir değerlendirmede sevk edilebilir DR için AUC 0,936, duyarlılık %90,5 ve özgüllük %91,6 bulunmuş; on ek veri kümesindeki AUC aralığı 0,889–0,983 olarak bildirilmiştir [8]. Halka açık verilerle yapılan yeniden üretimde Kaggle EyePACS'ta 0,951 ve Messidor-2'de 0,853 AUC elde edilmiştir [9]. RETFound, 1,6 milyon etiketsiz retinal görüntü üzerinde öz-denetimli ön eğitim kullanmıştır [10]. Dokuz birinci basamak merkezindeki prospektif çalışmada 7.651 kişi analiz edilmiş; görmeyi tehdit eden DR için doğruluk %94,7, duyarlılık %91,4 ve özgüllük %95,4 bulunmuştur [11].

**Tablo 1.** İlgili çalışmaların veri, görev ve ölçütlere göre özeti

| Çalışma | Veri/görev | Ölçüt ve sonuç |
|---|---|---|
| Gulshan ve ark. [1] | EyePACS-1 ve Messidor-2; sevk edilebilir DR | AUC 0,991/0,990 |
| Abràmoff ve ark. [2] | 819 analiz edilebilir katılımcı | Duyarlılık %87,2; özgüllük %90,7; görüntülenebilirlik %96,1 |
| Ting ve ark. [8] | 14.880 hasta/71.896 görüntü; sevk edilebilir DR | AUC 0,936; duyarlılık %90,5; özgüllük %91,6 |
| Voets ve ark. [9] | Kaggle EyePACS ve Messidor-2 | AUC 0,951/0,853 |
| Papadopoulos ve ark. [7] | Kaggle, Messidor-2 ve IDRiD | AUC 0,961/0,976; AUPRC 0,869 |
| Chilukoti ve ark. [6] | EyePACS, APTOS ve Messidor; beş dereceli DR | QWK 0,901/0,967/0,944 |
| Ruamviboonsuk ve ark. [11] | Dokuz merkez; görmeyi tehdit eden DR | Doğruluk %94,7; duyarlılık %91,4; özgüllük %95,4 |

### 1.2. Araştırma Boşluğu ve Amaç

DeepDRiD veri kümesinde aynı hastanın iki gözü bulunduğundan görüntü düzeyinde rastgele bölme hasta düzeyinde bağımsızlık sağlamaz [12]. Uzman uzlaşısı ile göz hekimlerinin çoğunluk kararı arasındaki 193 uyuşmazlığın %36'sı kaçırılan mikroanevrizma, %20'si artefakt ve %16'sı yanlış sınıflanan kanamayla ilişkilendirilmiştir [13]. Beş sınıflı çalışmaların meta-analizinde duyarlılık sınıflara göre %72,06 ile %95,19 arasında değişmiştir [14]. Dış veri, cihaz ve iş akışı kayması da yeniden üretim sonuçlarıyla birlikte gözlenmiştir [9], [11].

Bu çalışmanın amacı, beş dereceli DR sınıflandırmasını hasta düzeyinde veri bölme, renk uyumu, EfficientNet-B0 ve EfficientNet-B3, çoklu rastgelelik tohumu, topluluk, TTA, sıralı eşikler ve dış doğrulama kapsamında değerlendirmekti. Sınıf uzaklığını hesaba katan QWK ile makro-F1, derece ortalama mutlak hatası, sevk edilebilir DR AUC'si, Brier skoru ve ECE birlikte raporlandı.

