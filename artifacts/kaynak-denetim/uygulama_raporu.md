# ChatGPT kaynak denetimi: uygulama raporu

Kural: yuvarlama bulguları `retina-ai-v2/outputs/` JSON'larından tam hassasiyetle (npz'den yeniden hesapla dahil) kontrol edildi. Literatür bulguları `arastirma/kaynaklar/*.txt` içinde Grep ile doğrulandı. "DOĞRULANAMAZ (kod)" bulguları yok sayıldı. Python dosyaları değiştirilmedi (`train.py` yalnız okundu), commit yapılmadı.

## 01_ozet

| bulgu | karar | değişiklik |
|---|---|---|
| #2 veri hazırlama (DOĞRULANAMAZ) | yok sayıldı | yok |
| #4 B3 seed123 QWK "0,8055 → 0,806" (YANLIŞ) | yanlış alarm: tam değer 0,805489, 3 ondalıkla 0,805 | yok |
| #5, #6 (DOĞRULANAMAZ) | yok sayıldı | yok |

## 02_giris

| bulgu | karar | değişiklik |
|---|---|---|
| #1 Gulshan sevk tanımı eksik (maküla ödemi) | uygulandı; kaynak [1] "moderate and worse DR, referable DME, or both" | sevk tanımı "orta veya daha ileri DR, sevk edilebilir diyabetik maküla ödemi ya da her ikisi" olarak genişletildi |
| #4 Abràmoff 96,1% görüntülenebilirliğin 819 alt kümesine bağlanması | uygulandı; 819 analizden, 96,1% ise görüntülenebilirlikten (kaynak [2]) | duyarlılık/özgüllük 819 içinde, görüntülenebilirlik ayrı cümlede |
| Gulshan sayıları (0,991/0,990, %90,3/98,1 vb.) | doğrulandı, değişmedi | yok |

## 03_mevcut_yontemler (44 satır)

Uygulanan (20): Rasta hedef cümlesi (kaynakta "beş dereceli" yok; hedef = en iyi aydınlatma/kontrast tekniği), Rasta "Dolayısıyla" yorumu, Rasta ölçütü "duyarlılık ve doğruluk" → "duyarlılık, özgüllük ve doğruluk" + değişim katsayısı, "renk uyumu" gerekçesi kaldırıldı, EyePACS ifadesi [1],[9] ile desteklendi, Hizmet ölçeği/karşılaştırma yorumu (EyePACS), Papadopoulos AUC/AUPRC cümlesi kaynağa indirildi, Ting "Birincil doğrulama" yorumu yazar değerlendirmesi olarak işaretlendi, Voets "halka açık olmayan eğitim" iddiası kaldırıldı (kaynakta yok) ve "tek derece / farklı veri" nedeni kaynağa göre yazıldı, Chilukoti QWK "sıralı etiket/etiket uyuşmazlığı" [6] ile yazıldı, [6] atfı yanlış kullanılan "renk uyumu tabloları" cümlesinden çıkarıldı, Zhou yorumu, Gulshan/Abràmoff "görüntülenebilirlik" tanımı kaldırıldı (kaynakta tanım yok), Ruamviboonsuk "klinik bağlam" yorumu yazar değerlendirmesine çevrildi, 2.4 başlığı "Retinal temel modeller", EyePACS (Cuadros) paragrafları 2.1'den 2.5 "Ticari ve otonom sistemler" altına taşındı.

Yanlış alarm (11): Rasta veri (klinik+DRIVE; kaynakta var), CLAHE yeşil kanal (var), "%5'e kadar" sonucu (var: "up to 5%"), dikdörtgen yamalar (var), dikkat mekanizması ısı haritası (var), Ting sayıları 494.661/76.370/112.648/14.880/71.896/40.752 (var), heart failure/MI (var), label-efficient ve "consistently outperforms" (var), ETDRS 35 / mtmDR (var), 173/198 ve 556/621 (var), CLAHE ve Gaussian Chilukoti (var).

DOĞRULANAMAZ (kod) yok sayılan: 13 satır.

## 04_eksiklikler (13 satır)

| bulgu | karar | değişiklik |
|---|---|---|
| #1 DeepDRiD rastgele bölme / hasta bağımsızlığı | kısmen uygulandı; sayılar doğru (500/2000, 128/256), çıkarım [12]'ye atfedilmiyordu | "her hastanın dört fundus görüntüsü [12]" + "yazarlara göre" çıkarımı |
| #4 Krause uzlaşı cümlesi (YORUM) | uygulandı; kaynak "Adjudication reduces the errors" | kaynağa uygun cümle |
| #5 bitişik NPDR ayrımı (ALINTIDA) | uygulandı; kaynak "varied significantly across severity levels" | ifade kaynağa indirildi |
| #7 doğruluk / QWK tanımı (ALINTIDA) | uygulandı; kaynak [6] hata şiddeti ve etiket uyuşmazlığı | [6] atfı ile yazıldı |
| #8 ROC-AUC/eşik cümlesi (ALINTIDA) | uygulandı | Gulshan iki çalışma noktası cümlesi |
| #9 Voets AUC düşüşü nedenleri (ALINTIDA) | uygulandı; kaynak "single grade ... or different data" | neden kaynağa göre yazıldı |
| #11 Grad-CAM "mimari" | uygulandı; kaynak "without any architectural changes or re-training" | "modelin yeniden eğitilmesini veya mimarisinin değiştirilmesini" |
| #12 DeepDRiD "QWK" | uygulandı; kaynak "weighted kappa" | "ağırlıklı kappa" |
| #2, #3, #6, #10, #13 (DOĞRULANAMAZ) | yok sayıldı | yok |
| Krause 193, %36/20/16, 0,82–0,91, 0,80–0,84, 0,84; Yan meta sayıları | doğrulandı | "QWK" → "kappa" (kaynakta kappa) |

## 05_onerilen_sistem

| bulgu | karar | değişiklik |
|---|---|---|
| YANLIŞ: toplam kayıpta SmoothL1 tek örnek, CE batch ortalaması | uygulandı; `train.py:36` `smooth_l1_loss` varsayılan (ortalama) indirgeme kullanıyor | $L=L_{CE}+\lambda\frac{1}{B}\sum_n \mathrm{SmoothL1}$; indirgeme cümlesi eklendi |
| YORUM: "örtük tercihler" cümlesi | uygulandı | "değerlendirmede farklı hata türlerini ölçen birden fazla ölçüt raporlanmıştır" |
| YORUM: hasta kimliği / güven aralığı cümlesi | uygulandı | sadece "Hasta düzeyinde bölme ve bootstrap işlemleri aynı hasta kimliği tanımına dayanmaktadır." |
| Diğer ~64 DOĞRULANAMAZ (kod) | yok sayıldı | yok |
Not: ÖZET 3 YORUM diyor, dosyada 2 YORUM satırı bulundu.

## 06_deneyler (52 satır)

Yeniden hesaplama: `ensemble/*.npz` ve `ensemble.py` metrik tanımıyla B0×3, B3×2, Tümü×5 (+eşik) test/Messidor değerleri tam hassasiyetle yeniden üretildi; JSON değerleriyle eşleşti.

Uygulanan (18):
- Tablo 10 B0×3 Messidor makro-F1 0,482 → 0,483 (tam 0,482502).
- Tümü×5 test sevk AUC 0,932 → 0,931 (tam 0,931457); tablo 8 zaten 0,931, metin tutarlı hale getirildi (08_sonuc dahil).
- Ham APTOS QWK metin −0,175 → −0,174 (tam −0,174494); tablo ile tutarlı.
- Tümü×5 eşik QWK artışı 0,022 → 0,021 (tam 0,021152).
- B3-T42/B3-T123 fark 0,007 → 0,008 (tam 0,007782).
- Eğitim geçmişi sırası: B3-T42 (`logs_s42`) 8, B3-T123 (`logs_s123`) 7 dönem; metin "yedi ve sekiz" idi, "sekiz ve yedi" yapıldı.
- Yuvarlama kuralı açıklandı (standart, yarım değer yukarı).
- Messidor "1.748 görüntülü (1.745 tamamen derecelendirilebilir)" ayrımı eklendi (Gulshan [1]).
- Chilukoti Messidor QWK "Messidor-2" → "Messidor veri kümesi" (kaynakta Messidor).
- Yorumlar kaldırıldı/yazar değerlendirmesine çevrildi: "sonuç seçimi" cümlesi, ECE sütunu tanımı, eşik–dağılım bağlılığı, "eş yönlü değişim", "literatür karşılaştırması ... ayırır", tekrar farklılaşma nedeni (ayrıştırılmadı), Ham/uyumlu fark cümlesi.
- Tablo 4 metin ifadesi; 971–1.000 destek yorumu.

Yanlış alarm (9): Şekil içerikleri ALINTIDA (şekil dosyaları mevcut, genel betimleme; 3 satır), Messidor 1.744 derecelendirilebilir (`messidor_dagilim` toplamı 1744), Messidor2/Messidor-2 ad farkı (zaten ayrı belirtilmiş), Tablo 1 (03'te mevcut), retrospektif tasarım ve [2]/[11] tasarım atfı (kaynaklarda doğrulandı), B0×3 makro-F1 .6275 → .628 (tam .627486 → .627), B3×2+eşik makro-F1 .4705 → .471 (tam .470493 → .470), B3-T123 QWK 0,8055 → 0,806 (tam .805489 → .805), tümü5 AUC .9315 → .932 (tam .931457 → .931).

DOĞRULANAMAZ (kod) yok sayılan: kalan satırlar.

## 07_sinirlamalar (11 satır)

| bulgu | karar | değişiklik |
|---|---|---|
| #1 "uzmanlar arasında 0,82–0,91 QWK" (YANLIŞ) | uygulandı; kaynak: uzmanların referans standartla uyumu, kappa | "retina uzmanlarının referans standartla uyumu için 0,82–0,91 kappa aralığı" |
| #4 APTOS farkı 1,0111 / −0,1745 / 0,8367 | uygulandı; 4 ondalık değerler tutarsızdı | 3 ondalık: −0,174, 0,837, fark 1,011 (Tablo 5 ile tutarlı) |
| #5 "Hafif tahmin edilmemesi" (YANLIŞ) | uygulandı; matriste Hastalık Yok'tan 1 görüntü Hafif tahmin edilmiş | "Hafif sınıfına ait hiçbir örneğin doğru tahmin edilmemesi" + parantez |
| #11 başlık "Gelecek Çalışmalar" | uygulandı; bölümde gelecek çalışma yok | başlık "6. Sınırlamalar" |
| #2 "çoklu uzman uzlaşısıyla yeniden derecelendirilmemesi" (ALINTIDA) | yanlış alarm: yazarların kendi tasarım beyanı (Kaggle etiketleri kullanıldı) | yok |
| #9 [11] prospektif tasarım (ALINTIDA) | yanlış alarm: "We did a prospective interventional cohort study" ve "regional retina specialists over-read" kaynakta | yok |
| #3, #6, #7, #8, #10 (DOĞRULANAMAZ) | yok sayıldı | yok |

## 08_sonuc (3 satır + 1 ek)

| bulgu | karar | değişiklik |
|---|---|---|
| #1 B3 seed123 QWK 0,805 → 0,806 (YANLIŞ) | yanlış alarm: tam 0,805489 → 0,805 (tek:b3s123 test 0,8050 ile de tutarlı) | yok |
| Ek: Tümü×5 sevk AUC 0,932 (tam 0,931457) | ChatGPT'de yoktu; gerçek düzeltme | 0,932 → 0,931 |
| #2, #3 (DOĞRULANAMAZ) | yok sayıldı | yok |

## Özet

- Uygulanan düzeltme: 56 bulgu (02: 2, 03: 20, 04: 8, 05: 3, 06: 18, 07: 4, 08 ek: 1). Bunların bir kısmı sayı değil ifade/atıf düzeltmesidir.
- Yanlış alarm: 24 bulgu (01: 1, 03: 11, 06: 9, 07: 2, 08: 1).
- DOĞRULANAMAZ (kod): yaklaşık 100 satır, yok sayıldı.
- Açık noktalar: Şekil içerikleri (06 Şekil 1–6, 03 Şekil) PNG olarak okunmadı; 05'te ÖZET'teki 3. YORUM satırı bulunamadı; 06 Tablo 9 APTOS fark değerleri (0,018) 4 ondalık yuvarlama nedeniyle sınırda kaldı, değiştirilmedi.
