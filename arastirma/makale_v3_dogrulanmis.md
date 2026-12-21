# Fundus Fotoğraflarından EfficientNet Tabanlı Beş Sınıflı Diyabetik Retinopati Derecelendirmesi: Hasta Düzeyinde Veri Bölme, Renk Uyumu ve Dış Doğrulama

<div style="text-align:center;margin-bottom:1em"><strong>Armağan Öztürk, Tuğba Karaca, Ali Eren Ballı, Fatma Güleryüz, Elyasa Akbolat, Yusuf Çınar</strong><br><em>Fırat Üniversitesi, Mühendislik Fakültesi, Bilgisayar Mühendisliği Bölümü, Elazığ</em></div>



## Özet

Bu çalışmada, fundus fotoğraflarından diyabetik retinopatinin beş sınıflı derecelendirilmesi için EfficientNet-B0 ve EfficientNet-B3 tabanlı modeller değerlendirildi. Veriler hasta düzeyinde eğitim, doğrulama ve test bölümlerine ayrıldı; dış doğrulamada APTOS ve Messidor-2 kullanıldı. Renk uyumu, çoklu rastgelelik tohumu, test zamanı veri artırma (test-time augmentation, TTA), topluluk ve doğrulama verisinde öğrenilen sıralı eşikler incelendi. Değerlendirmede karesel ağırlıklı kappa (quadratic weighted kappa, QWK), makro-F1, ortalama mutlak hata, alıcı işletim karakteristiği eğrisi altında kalan alan (area under the curve, AUC), Brier skoru ve beklenen kalibrasyon hatası (expected calibration error, ECE) kullanıldı. Yeniden oluşturulan eğitim, doğrulama ve test bölümleri arasında hasta örtüşmesi yoktu. EfficientNet-B3'ün 42 ve 123 rastgelelik tohumlu iç testlerinde QWK sırasıyla 0,798 ve 0,805; makro-F1 0,612 ve 0,606; sevk edilebilir diyabetik retinopati AUC'si 0,920 ve 0,923 olarak ölçüldü. Beş modelli TTA topluluğunda iç test, APTOS ve Messidor-2 QWK değerleri sırasıyla 0,820, 0,869 ve 0,700; doğrulama verisinde öğrenilen sıralı eşiklerle 0,841, 0,856 ve 0,740 olarak ölçüldü. Aynı topluluğun Messidor-2 sevk edilebilir diyabetik retinopati AUC'si 0,950 idi. Hasta düzeyinde bölme ve renk uyumu, iç ve dış değerlendirme ölçümleriyle birlikte raporlandı.

**Anahtar Kelimeler:** diyabetik retinopati, fundus görüntüsü, EfficientNet, hasta düzeyinde veri bölme, dış doğrulama


## 1. Giriş

Otomatik fundus analizi, orta ve üzeri diyabetik retinopatiyi (DR), sevk edilebilir diyabetik maküla ödemini veya her ikisini “sevk edilebilir DR” olarak ikili biçimde saptamak üzere kullanılabilir [1]. Gulshan ve arkadaşları, 128.175 retinal görüntüyle geliştirilen ağı EyePACS-1'de 9.963 görüntü/4.997 hasta ve Messidor-2'de 1.748 görüntü/874 hasta üzerinde doğrulamış; sevk edilebilir DR için AUC değerlerini sırasıyla 0,991 ve 0,990 bildirmiştir [1]. Abràmoff ve arkadaşlarının 900 katılımcılı kilit klinik çalışmasında analiz edilebilen 819 katılımcı için duyarlılık %87,2, özgüllük %90,7 ve görüntülenebilirlik %96,1 bulunmuştur [2].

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

DeepDRiD veri kümesinde aynı hastanın iki gözü bulunduğundan görüntü düzeyinde rastgele bölme hasta düzeyinde bağımsızlık sağlamaz [12]. Uzman uzlaşısı ile göz hekimlerinin çoğunluk kararı arasındaki 193 uyuşmazlığın %36'sı kaçırılan mikroanevrizma, %20'si artefakt ve %16'sı yanlış sınıflanan kanamayla ilişkilendirilmiştir [13]. Beş sınıflı çalışmaların meta-analizinde duyarlılık sınıflara göre %72,06 ile %95,19 arasında değişmiştir [14].

Bu çalışmanın amacı, beş dereceli DR sınıflandırmasını hasta düzeyinde veri bölme, renk uyumu, EfficientNet-B0 ve EfficientNet-B3, çoklu rastgelelik tohumu, topluluk, TTA, sıralı eşikler ve dış doğrulama kapsamında değerlendirmekti. Sınıf uzaklığını hesaba katan QWK ile makro-F1, derece ortalama mutlak hatası, sevk edilebilir DR AUC'si, Brier skoru ve ECE birlikte raporlandı.


## 2. Materyal ve Yöntem

### 2.1. Veri Kümeleri ve Sınıf Tanımları

Sınıflar 0=yok, 1=hafif, 2=orta, 3=şiddetli ve 4=proliferatif DR olarak sabit sırada kullanıldı. Yeniden oluşturulan eğitim, doğrulama ve test bölümleri sırasıyla 24.855, 4.969 ve 4.968 görüntü ile 7.367, 1.472 ve 1.475 hastadan oluştu. Dış değerlendirmede APTOS ile 1.744 derecelendirilebilir görüntü içeren Messidor-2 kullanıldı; Messidor-2'nin 0–4 sınıf dağılımı 1.017, 270, 347, 75 ve 35'ti.

### 2.2. Hasta Düzeyinde Veri Bölme

Hasta kimliği görüntü adlarındaki kimlik ve göz tarafı bilgisinden çıkarıldı; isteğe bağlı eşleme tablosundaki görüntü ve hasta alanları da kabul edildi. Kayıtlar alfabetik olarak sıralandı. Önce h=0,15 test hedefi için yedi katlı tabakalı grup bölmenin ilk bölümü, sonra kalan veriden 0,15/(1−0,15)=0,17647 doğrulama hedefi için altı katlı tabakalı grup bölmenin ilk bölümü alındı. Rastgelelik tohumları sırasıyla 42 ve 43'tü. Tabakalı grup bölme uygulanamadığında aynı oran ve rastgelelik tohumuyla grup karıştırmalı bölmeye geçildi; hasta kimliği çıkarılamadığında işlem durduruldu veya yapılandırmaya bağlı olarak sınıf içi görüntü düzeyinde bölme kullanıldı.

### 2.3. Görüntü Ön İşleme ve Renk Uyumu

R–G ve G–B kanal çiftlerindeki ortalama mutlak farkların ortalaması 8,0'dan büyük görüntüler renkli kabul edildi. Renkli görüntüde yeşil kanal seçildi; değeri 10'dan büyük piksellerin sınırlayıcı kutusu kırpıldı, görüntü 512 × 512'e ölçeklendi ve sınır değeri 2,0, döşeme boyutu 8 × 8 olan kontrast sınırlamalı uyarlamalı histogram eşitleme uygulandı. Kanal üç kez yığılarak RGB biçimine getirildi. Siyah kenarlar gri eşik 10 kullanılarak kırpıldı. Ben Graham düzeltmesinde σx=σy=10,0 Gauss bulanıklaştırması kullanıldı:

çıktı = 4,0 × girdi − 4,0 × bulanık + 128,0. (1)

Doğrulama, test ve çıkarım görüntüleri EfficientNet-B0 için 384 × 384'e, EfficientNet-B3 için 448 × 448'e boyutlandırıldı; ImageNet ortalaması (0,485; 0,456; 0,406) ve standart sapması (0,229; 0,224; 0,225) ile normalleştirildi.

### 2.4. Veri Artırma

Eğitimde 0,85–1,00 ölçek aralığında rastgele kırpma, 0,5 olasılıkla yatay çevirme, ±15° döndürme ve parlaklık 0,2, kontrast 0,2, doygunluk 0,1 renk değişimi uygulandı. Dikey çevirme, Mixup ve CutMix kullanılmadı.

### 2.5. Model Mimarileri ve Eğitim

ImageNet ağırlıklarıyla başlatılan EfficientNet-B0 ve EfficientNet-B3 modellerinin sınıflandırıcıları, rastgele devre dışı bırakma (dropout) ve beş çıktılı doğrusal katmanla değiştirildi. B0 ve B3 hiperparametreleri Tablo 2'de verilmiştir. Eğitimde sınıf ağırlıkları, öğrenme oranı zamanlayıcısı ve karma hassasiyet kullanıldı; en yüksek doğrulama QWK'sine sahip model kontrol noktası saklandı.

**Tablo 2.** EfficientNet-B0 ve EfficientNet-B3 eğitim hiperparametreleri

| Hiperparametre | EfficientNet-B0 | EfficientNet-B3 |
|---|---:|---:|
| Giriş boyutu | 384 × 384 | 448 × 448 |
| Dropout | 0,300 | 0,400 |
| Başlangıç öğrenme oranı | 0,0003 | 0,0002 |
| Ağırlık azalması | 0,00001 | 0,0001 |
| Mini yığın (batch) | 24 | 16 |
| En çok eğitim dönemi (epoch) | 25 | 20 |
| Erken durdurma sabrı | 5 | 4 |
| Isınma süresi | 2 | 1 |
| Omurga dondurma süresi | 2 | 1 |

### 2.6. Kayıp Fonksiyonu

Sınıf c için örnek sayısı n_c, toplam örnek sayısı N ve sınıf sayısı C=5 olmak üzere sınıf ağırlığı şöyle hesaplanır:

α_c = N/(C × n_c). (2)

Doğru sınıfı y_i ve o sınıfın tahmin olasılığı p(y_i|x_i) olan örnekler için ağırlıklı çapraz entropi şöyledir:

L_CE = Σ_i α_(y_i)[−ln p(y_i|x_i)] / Σ_i α_(y_i). (3)

B3 kaybında bu terime, beklenen derece ile gerçek etiket arasındaki SmoothL1 terimi 1,0 ağırlıkla eklendi. Beklenen derece p₀×0+p₁×1+p₂×2+p₃×3+p₄×4 olarak hesaplandı.

### 2.7. Topluluk Öğrenmesi ve Eşik Optimizasyonu

TTA'da özgün ve yatay çevrilmiş görüntülerin olasılık vektörleri aritmetik olarak ortalandı. Üç B0, iki B3 ve beş modelli topluluklar aynı yöntemle birleştirildi. Eşiksiz tahmin en yüksek olasılıklı sınıftı. Eşikli tahminde beklenen derece için başlangıç eşikleri (0,5; 1,5; 2,5; 3,5), üç koordinat inişi turunda her eşik çevresindeki ±0,5 aralıkta 41 aday taranarak doğrulama QWK'sine göre güncellendi. B0×3, B3×2 ve beş modelli topluluk eşikleri sırasıyla (0,725; 1,575; 2,225; 3,175), (0,750; 1,425; 2,175; 2,975) ve (0,725; 1,500; 2,100; 3,000) oldu.

### 2.8. Performans Ölçütleri ve İstatistiksel Değerlendirme

K sınıf, gözlenen matris O, marjinallerden beklenen matris E ve w_ij=(i−j)²/(K−1)² olmak üzere QWK şöyle tanımlanır:

κ_Q = 1 − [Σ_i,j w_ij O_ij] / [Σ_i,j w_ij E_ij]. (4)

Makro-F1, sınıf F1 değerlerinin ağırlıksız ortalamasıydı. Sevk edilebilir DR hedefi y≥2, olasılığı p₂+p₃+p₄ olarak tanımlandı. Tahmin ŷ_i için derece ortalama mutlak hatası şöyle hesaplanır:

MAE = (1/N)Σ_i|y_i−ŷ_i|. (5)

Çok sınıflı Brier skoru, gerçek sınıf göstergesi 1[y_i=c] kullanılarak hesaplandı:

Brier = (1/N)Σ_iΣ_c(p_ic−1[y_i=c])². (6)

ECE'de en yüksek sınıf olasılığı güven olarak alındı, [0,1] aralığı 15 eşit kutuya bölündü. Hasta düzeyinde bootstrap yeniden örnekleme 1.000 kez yapıldı; QWK, makro-F1 ve AUC için %2,5 ve %97,5 yüzdelikleri raporlandı.

### 2.9. Açıklanabilirlik ve Modelin Dışa Aktarılması

Grad-CAM, son evrişim katmanının hedef sınıf gradyanlarını kanal ağırlıklarına dönüştürerek yerelleştirme haritası üretti [15]. Model beş sınıf olasılığı veren, 1 × 3 × 384 × 384 girdili ve opset 17 biçiminde dışa aktarıldı. CPU çıkarımı ile PyTorch olasılıkları rtol=10⁻³ ve atol=10⁻⁴ toleranslarıyla karşılaştırıldı.


## 3. Bulgular

### 3.1. Veri Sızıntısı Analizi

Hazır test bölümündeki 3.374 hastanın 2.822'si eğitim bölümünde de bulundu; 4.971 test görüntüsünün 3.365'i artırılmış kopya olarak sayıldı. Yeniden oluşturulan eğitim–test, eğitim–doğrulama ve doğrulama–test hasta kesişimlerinin tümü sıfırdı (Tablo 3).

**Tablo 3.** Hazır ve yeniden oluşturulan veri bölümlerinin sızıntı analizi

| Bölüm | Görüntü | Hasta | Artırılmış görüntü | Eğitimle ortak hasta |
|---|---:|---:|---:|---:|
| Hazır eğitim | 34.792 | 10.314 | 23.620 | — |
| Hazır doğrulama | 9.940 | 5.334 | 6.766 | 4.309 |
| Hazır test | 4.971 | 3.374 | 3.365 | 2.822 |
| Yeni eğitim | 24.855 | 7.367 | — | — |
| Yeni doğrulama | 4.969 | 1.472 | — | 0 |
| Yeni test | 4.968 | 1.475 | — | 0 |

### 3.2. İç Test Sonuçları

Rastgelelik tohumu 42 olan B0 modelinin QWK'si 0,777 (%95 hasta-bootstrap güven aralığı 0,745–0,806), makro-F1'i 0,603 (0,572–0,633) ve sevk edilebilir DR AUC'si 0,908 (0,890–0,924) oldu. Derece-MAE 0,563, Brier 0,534 ve ECE 0,066 olarak ölçüldü. Sınıf ölçütleri Tablo 4'te, karışıklık matrisi, ROC eğrisi ve güvenilirlik grafiği Şekil 1–3'te verilmiştir.

**Tablo 4.** Rastgelelik tohumu 42 için sınıf düzeyinde iç test ölçütleri

| Sınıf | Kesinlik | Duyarlılık | Özgüllük | F1 | Bire karşı diğerleri AUC | Destek |
|---|---:|---:|---:|---:|---:|---:|
| Yok | 0,531 | 0,743 | 0,835 | 0,619 | 0,893 | 1.000 |
| Hafif | 0,559 | 0,492 | 0,906 | 0,524 | 0,844 | 971 |
| Orta | 0,523 | 0,467 | 0,893 | 0,493 | 0,829 | 1.000 |
| Şiddetli | 0,674 | 0,612 | 0,925 | 0,641 | 0,883 | 999 |
| Proliferatif | 0,770 | 0,705 | 0,947 | 0,736 | 0,933 | 998 |

![Şekil 1. İç test karışıklık matrisi](sekiller/confusion_matrix.png)

![Şekil 2. İç test sevk edilebilir DR ROC eğrisi](sekiller/roc_referable.png)

![Şekil 3. İç test güvenilirlik grafiği](sekiller/reliability.png)

### 3.3. Renk Uyumunun Değerlendirilmesi

Ham APTOS ile renk uyumu uygulanmış APTOS sonuçları Tablo 5'te karşılaştırılmıştır. QWK −0,175'ten 0,837'ye, makro-F1 0,146'dan 0,402'ye ve AUC 0,539'dan 0,958'e değişti. Bu karşılaştırma Şekil 4'te; uyumlu APTOS karışıklık matrisi Şekil 5'te verilmiştir.

**Tablo 5.** Ham ve renk uyumu uygulanmış APTOS ölçütleri

| Girdi | QWK | Makro-F1 | Derece-MAE | Brier | ECE | Sevk edilebilir AUC |
|---|---:|---:|---:|---:|---:|---:|
| Ham APTOS | −0,175 | 0,146 | 1,379 | 0,858 | 0,215 | 0,539 |
| Uyumlu APTOS | 0,837 | 0,402 | 0,432 | 0,569 | 0,114 | 0,958 |

![Şekil 4. APTOS ham ve uyumlu ön işleme ölçütleri](sekiller/aptos_uyum.png)

![Şekil 5. Uyumlu APTOS karışıklık matrisi](sekiller/aptos_cm.png)

### 3.4. Çoklu Rastgelelik Tohumu Deneyleri

B0'ın 42, 123 ve 456; B3'ün 42 ve 123 rastgelelik tohumlu sonuçları Tablo 6'da verilmiştir. B0 iç test QWK'si 0,777–0,795, B3 iç test QWK'si 0,798–0,805 aralığındaydı. B0 deneyleri ayrıca Şekil 6'da gösterilmiştir.

**Tablo 6.** EfficientNet-B0 ve EfficientNet-B3 çoklu rastgelelik tohumu sonuçları

| Model/tohum | İç test QWK | Makro-F1 | MAE | Brier | ECE | AUC | APTOS QWK | APTOS F1 | APTOS AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B0/42 | 0,777 | 0,603 | 0,563 | 0,534 | 0,066 | 0,908 | 0,837 | 0,402 | 0,958 |
| B0/123 | 0,793 | 0,604 | 0,533 | 0,540 | 0,139 | 0,918 | 0,843 | 0,470 | 0,962 |
| B0/456 | 0,795 | 0,600 | 0,538 | 0,532 | 0,066 | 0,913 | 0,843 | 0,475 | 0,967 |
| B3/42 | 0,798 | 0,612 | 0,520 | 0,539 | 0,103 | 0,920 | — | — | — |
| B3/123 | 0,805 | 0,606 | 0,520 | 0,524 | 0,071 | 0,923 | — | — | — |

![Şekil 6. Rastgelelik tohumu 42, 123 ve 456 için iç test ve APTOS ölçütleri](sekiller/coklu_seed.png)

### 3.5. Topluluk ve Eşik Optimizasyonu Sonuçları

İç test sonuçları Tablo 7'de verilmiştir. Beş modelli TTA topluluğunda eşik uygulaması QWK'yi 0,820'den 0,841'e değiştirirken makro-F1'i 0,640'tan 0,514'e ve doğruluğu 0,640'tan 0,530'a değiştirdi. Olasılıklar değişmediği için aynı varyantın eşikli ve eşiksiz AUC'si aynı kaldı.

**Tablo 7.** Toplulukların iç test sonuçları

| Varyant | QWK | Makro-F1 | AUC | Doğruluk |
|---|---:|---:|---:|---:|
| B0×3 | 0,814 | 0,628 | 0,926 | 0,627 |
| B0×3 + eşik | 0,836 | 0,553 | 0,926 | 0,561 |
| B3×2 | 0,813 | 0,628 | 0,929 | 0,629 |
| B3×2 + eşik | 0,836 | 0,510 | 0,929 | 0,523 |
| Beş model + TTA | 0,820 | 0,640 | 0,932 | 0,640 |
| Beş model + TTA + eşik | 0,841 | 0,514 | 0,932 | 0,530 |

### 3.6. Dış Doğrulama Sonuçları

APTOS ve Messidor-2 topluluk sonuçları Tablo 8'de verilmiştir. Beş modelli TTA topluluğunda APTOS QWK 0,869 ve Messidor-2 QWK 0,700; eşik uygulandığında sırasıyla 0,856 ve 0,740 oldu. Messidor-2 AUC'si 0,950 olarak ölçüldü.

**Tablo 8.** Toplulukların dış doğrulama sonuçları

| Varyant | APTOS QWK | APTOS F1 | APTOS AUC | APTOS doğruluk | Messidor-2 QWK | Messidor-2 F1 | Messidor-2 AUC | Messidor-2 doğruluk |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| B0×3 | 0,863 | 0,464 | 0,966 | 0,705 | 0,650 | 0,483 | 0,935 | 0,694 |
| B0×3 + eşik | 0,858 | 0,490 | 0,966 | 0,658 | 0,669 | 0,416 | 0,935 | 0,657 |
| B3×2 | 0,863 | 0,443 | 0,968 | 0,668 | 0,765 | 0,530 | 0,950 | 0,729 |
| B3×2 + eşik | 0,852 | 0,436 | 0,968 | 0,608 | 0,784 | 0,471 | 0,950 | 0,681 |
| Beş model + TTA | 0,869 | 0,464 | 0,968 | 0,698 | 0,700 | 0,505 | 0,950 | 0,716 |
| Beş model + TTA + eşik | 0,856 | 0,458 | 0,968 | 0,623 | 0,740 | 0,438 | 0,950 | 0,664 |


## 4. Tartışma

### 4.1. Temel Bulguların Değerlendirilmesi

Hazır bölümde eğitimle ortak 2.822 test hastası bulunurken yeniden oluşturulan üç ikili karşılaştırmada hasta örtüşmesi sıfırdı. APTOS renk uyumundan sonra QWK 1,0111, makro-F1 0,256 ve AUC 0,419 arttı; derece-MAE 0,947, Brier 0,289 ve ECE 0,101 azaldı. B3'ün en yüksek iç test QWK'si 0,805, B0'ın en yüksek iç test QWK'si 0,795'ti; fark 0,010'du.

### 4.2. Literatürle Karşılaştırma

Bu çalışmanın Messidor-2 sevk edilebilir DR AUC'si 0,950'ydi; Gulshan ve arkadaşlarının değeri 0,990 [1], Voets ve arkadaşlarının değeri 0,853'tü [9]. Farklar sırasıyla −0,040 ve 0,097'ydi. Bu çalışmanın Messidor-2 beş dereceli QWK'si eşiksiz 0,700 ve eşikli 0,740'tı; Chilukoti ve arkadaşlarının Messidor QWK'si 0,944'tü [6]. Görev ve ölçüt farkları Tablo 1'de gösterilmiştir.

### 4.3. Eşik Optimizasyonu ve Ölçütler Arasındaki İlişki

Beş modelli TTA topluluğunda eşik uygulaması iç test QWK'sini 0,021 ve Messidor-2 QWK'sini 0,040 artırdı; APTOS QWK'sini 0,013 azalttı. Aynı işlem iç test makro-F1'ini 0,126 ve doğruluğu 0,110; Messidor-2 makro-F1'ini 0,067 ve doğruluğu 0,052 azalttı. Eşikler olasılıkları değiştirmediğinden AUC değerleri değişmedi.

### 4.4. Çalışmanın Sınırlamaları

Eğitim etiketleri çoklu uzman uzlaşısıyla yeniden derecelendirilmedi; literatürde bireysel retina uzmanları için 0,82–0,91 kappa aralığı bildirilmiştir [13]. İç test bölümünde 3.365 artırılmış görüntü bulunmasına karşın yeniden oluşturulan bölümde hasta örtüşmesi sıfırdı. APTOS ham ve uyumlu QWK değerleri arasındaki fark 1,0111'di. Uyumlu APTOS'taki 370 hafif görüntünün hiçbiri hafif tahmin edilmedi; 219'u orta, 83'ü şiddetli olarak sınıflandı. Eşikler yalnız doğrulama QWK'sine göre öğrenildi. Nicel lezyon yerelleştirme doğrulaması ve bağımsız görüntü kalitesi sınıflandırması yapılmadı; DeepDRiD'de görüntü kalitesi ayrı alt görev olarak ele alınmıştır [12]. Bootstrap birimi dosya adından çıkarılan hasta kimliğine bağlıydı. Sonuçlar retrospektif veri kümelerine dayanıyordu ve prospektif sevk sonucu üretilmedi [11]. Dışa aktarılan modelin eşdeğerliği tek bir rastgele tensörde sınandı; cihazlar ve uygulama sürümleri arasında uçtan uca performans değerlendirmesi yapılmadı.


## 5. Sonuç

Hasta düzeyinde yeniden bölme, hazır veri bölümündeki 2.822 ortak hastayı sıfıra indirdi. EfficientNet-B3'ün iki iç testinde QWK 0,798 ve 0,805; makro-F1 0,612 ve 0,606; sevk edilebilir DR AUC'si 0,920 ve 0,923 olarak ölçüldü. Beş modelli TTA topluluğunun iç test, APTOS ve Messidor-2 QWK değerleri 0,820, 0,869 ve 0,700; AUC değerleri 0,932, 0,968 ve 0,950 oldu. Doğrulamada öğrenilen sıralı eşikler QWK değerlerini sırasıyla 0,841, 0,856 ve 0,740 olarak değiştirdi.


## Kaynakça

[1] V. Gulshan, L. Peng, M. Coram, M. C. Stumpe, D. Wu, A. Narayanaswamy vd., “Development and validation of a deep learning algorithm for detection of diabetic retinopathy in retinal fundus photographs,” *JAMA*, c. 316, sy. 22, ss. 2402–2410, 2016, doi: 10.1001/jama.2016.17216.

[2] M. D. Abràmoff, P. T. Lavin, M. Birch, N. Shah ve J. C. Folk, “Pivotal trial of an autonomous AI-based diagnostic system for detection of diabetic retinopathy in primary care offices,” *NPJ Digital Medicine*, c. 1, s. 39, 2018, doi: 10.1038/s41746-018-0040-6.

[3] S. H. Rasta, M. E. Partovi, H. Seyedarabi ve A. Javadzadeh, “A comparative study on preprocessing techniques in diabetic retinopathy retinal images: illumination correction and contrast enhancement,” *Journal of Medical Signals and Sensors*, c. 5, sy. 1, ss. 40–48, 2015, doi: 10.4103/2228-7477.150414.

[4] J. Cuadros ve G. Bresnick, “EyePACS: an adaptable telemedicine system for diabetic retinopathy screening,” *Journal of Diabetes Science and Technology*, c. 3, sy. 3, ss. 509–516, 2009, doi: 10.1177/193229680900300315.

[5] M. Tan ve Q. V. Le, “EfficientNet: Rethinking model scaling for convolutional neural networks,” *arXiv:1905.11946*, 2019.

[6] S. V. Chilukoti, L. Shan, V. S. Tida, A. S. Maida ve X. Hei, “A reliable diabetic retinopathy grading via transfer learning and ensemble learning with quadratic weighted kappa metric,” *BMC Medical Informatics and Decision Making*, c. 24, sy. 1, s. 37, 2024, doi: 10.1186/s12911-024-02446-x.

[7] A. Papadopoulos, F. Topouzis ve A. Delopoulos, “An interpretable multiple-instance approach for the detection of referable diabetic retinopathy in fundus images,” *Scientific Reports*, c. 11, sy. 1, s. 14326, 2021, doi: 10.1038/s41598-021-93632-8.

[8] D. S. W. Ting, C. Y. Cheung, G. Lim, G. S. W. Tan, N. D. Quang, A. Gan vd., “Development and validation of a deep learning system for diabetic retinopathy and related eye diseases using retinal images from multiethnic populations with diabetes,” *JAMA*, c. 318, sy. 22, ss. 2211–2223, 2017, doi: 10.1001/jama.2017.18152.

[9] M. Voets, K. Møllersen ve L. A. Bongo, “Reproduction study using public data of: Development and validation of a deep learning algorithm for detection of diabetic retinopathy in retinal fundus photographs,” *PLOS ONE*, c. 14, sy. 6, e0217541, 2019, doi: 10.1371/journal.pone.0217541.

[10] Y. Zhou, M. A. Chia, S. K. Wagner, M. S. Ayhan, D. J. Williamson, R. R. Struyven vd., “A foundation model for generalizable disease detection from retinal images,” *Nature*, c. 622, sy. 7981, ss. 156–163, 2023, doi: 10.1038/s41586-023-06555-x.

[11] P. Ruamviboonsuk, R. Tiwari, R. Sayres, V. Nganthavee, K. Hemarat, A. Kongprayoon vd., “Real-time diabetic retinopathy screening by deep learning in a multisite national screening programme: a prospective interventional cohort study,” *The Lancet Digital Health*, c. 4, sy. 4, ss. e235–e244, 2022, doi: 10.1016/S2589-7500(22)00017-6.

[12] R. Liu, X. Wang, Q. Wu, L. Dai, X. Fang, T. Yan vd., “DeepDRiD: Diabetic retinopathy-grading and image quality estimation challenge,” *Patterns*, c. 3, sy. 6, s. 100512, 2022, doi: 10.1016/j.patter.2022.100512.

[13] J. Krause, V. Gulshan, E. Rahimy, P. Karth, K. Widner, G. S. Corrado vd., “Grader variability and the importance of reference standards for evaluating machine learning models for diabetic retinopathy,” *Ophthalmology*, c. 125, sy. 8, ss. 1264–1272, 2018, doi: 10.1016/j.ophtha.2018.01.034.

[14] X. Yan, S. Lei, L. Hu, M. Qin ve N. Wu, “Diagnostic accuracy and clinical performance of deep learning models for grading diabetic retinopathy: a systematic review and meta-analysis,” *Frontiers in Endocrinology*, c. 17, s. 1853785, 2026, doi: 10.3389/fendo.2026.1853785.

[15] R. R. Selvaraju, M. Cogswell, A. Das, R. Vedantam, D. Parikh ve D. Batra, “Grad-CAM: Visual explanations from deep networks via gradient-based localization,” *arXiv:1610.02391*, 2016.


## Ek A. Yeniden Üretilebilirlik: Dosya ve Yapılandırma Eşlemesi

**Tablo A1.** Ana metindeki yöntem ve bulguların dosya eşlemesi

| İçerik | Dosya/yapılandırma |
|---|---|
| Model mimarileri | `retina-ai-v2/src/model.py` |
| B0 ve B3 yapılandırmaları | `retina-ai-v2/configs/config_gpu.yaml`; `retina-ai-v2/configs/config_b3_ordinal.yaml` |
| Hasta düzeyinde bölme | `retina-ai-v2/src/prepare_data.py` |
| Veri kümesi ve dönüşümler | `retina-ai-v2/src/dataset.py` |
| Ön işleme ve renk uyumu | `retina-ai-v2/src/preprocess.py`; `retina-ai-v2/src/harmonize_external.py`; `retina-ai-v2/outputs/preprocess.json` |
| Eğitim ve kayıp | `retina-ai-v2/src/train.py`; `retina-ai-v2/outputs/logs_gpu/history.json` |
| Ölçütler ve bootstrap | `retina-ai-v2/src/utils.py`; `retina-ai-v2/src/evaluate.py` |
| Topluluk, TTA ve eşikler | `retina-ai-v2/src/ensemble.py`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json` |
| Sızıntı analizi | `retina-ai-v2/outputs/analiz/sizinti_analizi.json` |
| İç test ölçütleri | `retina-ai-v2/outputs/logs/metrics.json`; `retina-ai-v2/outputs/logs/per_class.csv` |
| B0 çoklu tohum | `retina-ai-v2/outputs/seeds/test_123.json`; `retina-ai-v2/outputs/seeds/test_456.json`; `retina-ai-v2/outputs/seeds/aptos_123/metrics.json`; `retina-ai-v2/outputs/seeds/aptos_456/metrics.json` |
| B3 çoklu tohum | `retina-ai-v2/outputs/b3/test_b3_seed42.json`; `retina-ai-v2/outputs/b3/test_b3_seed123.json`; `retina-ai-v2/outputs/b3/logs_s42/history.json`; `retina-ai-v2/outputs/b3/logs_s123/history.json` |
| APTOS ham ve uyumlu değerlendirme | `retina-ai-v2/outputs/external/metrics_ham.json`; `retina-ai-v2/outputs/external/metrics_uyumlu.json` |
| Messidor-2 dağılımı | `retina-ai-v2/outputs/ensemble/messidor_dagilim.txt` |
| Grad-CAM | `retina-ai-v2/src/gradcam.py` |
| Model dışa aktarma | `retina-ai-v2/src/export_onnx.py` |

Kod düzeyindeki sınıf ve alan adları ana metinden çıkarılmıştır. Sınıf sırasını denetleyen yükleyici `OrderedImageFolder`, omurga dondurma alanı `requires_grad`, bölme hatası `ValueError`, eksik kimlikte görüntü düzeyine dönüş seçeneği `warn_fallback` ve dışa aktarma giriş/çıkış adları `image`/`probabilities` olarak uygulanmıştır.
