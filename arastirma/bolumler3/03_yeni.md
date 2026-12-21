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
