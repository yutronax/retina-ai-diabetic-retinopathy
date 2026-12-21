## 5. Deney Düzeni ve Sonuçlar

### 5.1 Deney protokolü

Deneyler aynı hasta düzeyinde ayrılmış iç bölme üzerinde yürütüldü. İç test (n=4.968), APTOS 2019 (n=3.662) ve Messidor-2 (n=1.744) ayrı değerlendirme ortamları olarak ele alındı. B0-T42, B0-T123 ve B0-T456 aynı mimarinin farklı rastgelelik tohumlarını; B3-T42 ve B3-T123 sıralı kayıpla eğitilmiş B3 üyelerini ifade eder. Model seçimi ve derece eşiklerinin öğrenilmesi doğrulama verisinde yapıldı. Dış veri etiketleri, model kontrol noktası ya da eşik seçmek için kullanılmadı.

Tek model değerlendirme çıktılarıyla topluluk analizinde yeniden hesaplanan tek model çıktıları ayrı çalıştırmalardır. Bunların bazı QWK ve makro-F1 değerleri üçüncü ondalıkta farklılaşır. Bu nedenle ilk tek model tablolarında bağımsız değerlendirme kayıtları, topluluk karşılaştırmalarında aynı topluluk çalıştırmasının olasılıkları kullanıldı. Aynı sayıyı farklı kaynaklardan seçerek daha yüksek sonuç elde etme yoluna gidilmedi. Tablolarda görülen yuvarlama, hesaplama tamamlandıktan sonra üç ondalıkla uygulandı; farklar kaynak değerlerden hesaplandığında yuvarlanmış iki hücrenin farkından ayrılabilir.

### 5.2 Veri sızıntısı analizi

Tablo 3 hazır veri dağıtımı ile yeniden oluşturulan bölmeleri gösterir. Hazır dağıtımda hasta adları ve artırılmış kopyalar ayrı incelendi. Hastanın iki gözünü veya aynı hastadan türetilmiş örnekleri farklı bölümlere koymak, görüntü adlarının farklı olmasına karşın aynı kişiye ait bilginin eğitim ve teste yayılmasına izin verir. Yeniden bölme bu nedenle dosya sayısına göre rastgele örnek seçmek yerine hasta grubunu taşır.

**Tablo 3.** Hazır ve yeniden oluşturulan bölmeler; iç veri; görüntü ve hasta sayıları satırlarda

| Bölüm/karşılaştırma | Görüntü | Hasta | `_aug_` kopyası | Eğitimle ortak hasta |
|---|---:|---:|---:|---:|
| Hazır eğitim | 34.792 | 10.314 | 23.620 | — |
| Hazır doğrulama | 9.940 | 5.334 | 6.766 | 4.309 |
| Hazır test | 4.971 | 3.374 | 3.365 | 2.822 |
| Yeni eğitim | 24.855 | 7.367 | — | — |
| Yeni doğrulama | 4.969 | 1.472 | — | 0 |
| Yeni test | 4.968 | 1.475 | — | 0 |

Tablo 3'te görüntü sayısı en yüksek bölüm hazır eğitimde 34.792, en düşük bölüm yeni testte 4.968'dir; fark 29.824 görüntüdür. Eğitimle ortak hasta sayısı hazır doğrulamada 4.309 ve hazır testte 2.822 iken yeni doğrulama ve yeni testte sıfırdır. Yeni eğitimde 24.855, yeni doğrulamada 4.969 ve yeni testte 4.968 görüntü vardır; yeni eğitim ile test arasındaki fark 19.887 görüntüdür. Yeni üç bölümdeki hasta sayıları 7.367, 1.472 ve 1.475'tir.

Sıfır hasta kesişimi, aynı kimlik altında kayıtlı örneklerin bölümler arasında paylaşılmadığını gösterir. Bununla birlikte bu sonuç bütün örneklerin özgün, artırılmamış görüntüler olduğunu kanıtlamaz. Hazır testte sayılan 3.365 artırılmış kopya, hazır bölmeye aittir; bu sayı yeni iç testte aynı sayıda artırılmış görüntü bulunduğu biçiminde aktarılmamıştır. Hasta ayrıklığı ile kopya kökeninin değerlendirilmesi iki ayrı kontroldür. Yeni bölmenin sonuçları hazır bölmenin ölçümleriyle eşleştirilmiş bir performans deneyi oluşturmadığından sızıntının giderilmesine tek başına bir QWK kazanımı atanmamıştır.

### 5.3 İç test sonuçları

B0-T42 bağımsız değerlendirmesinde QWK 0,777 ve hasta düzeyinde bootstrap yüzde 95 güven aralığı 0,745–0,806'dır. Makro-F1 0,603 ve aralığı 0,572–0,633; sevk AUC 0,908 ve aralığı 0,890–0,924'tür. Derece-MAE 0,563, Brier 0,534 ve ECE 0,066 bulunmuştur. Tablo 4, toplu değerlerin hangi sınıf örüntülerini örttüğünü göstermek için sınıf ölçütlerini verir.

**Tablo 4.** B0-T42 sınıf ölçütleri; İç test; n=4.968

| Sınıf | Kesinlik | Duyarlılık | Özgüllük | F1 | AUC | n |
|---|---|---|---|---|---|---|
| DR yok | 0,531 | 0,743 | 0,835 | 0,619 | 0,893 | 1.000 |
| Hafif | 0,559 | 0,492 | 0,906 | 0,524 | 0,844 | 971 |
| Orta | 0,523 | 0,467 | 0,893 | 0,493 | 0,828 | 1.000 |
| Şiddetli | 0,674 | 0,612 | 0,925 | 0,641 | 0,883 | 999 |
| Proliferatif | 0,770 | 0,705 | 0,947 | 0,736 | 0,933 | 998 |

Tablo 4'te en yüksek F1 Proliferatif sınıfta 0,736, en düşük Orta sınıfta 0,493'tür; fark 0,243'tür. En yüksek duyarlılık DR yok sınıfında 0,743, en düşük Orta sınıfta 0,467 ve fark 0,276'dır. Kesinlik Proliferatif sınıfta 0,770 ile en yüksek, Orta sınıfta 0,523 ile en düşüktür; fark 0,247'dir. Sınıf desteklerinin 971–1.000 arasında olması, bu örüntünün yalnız büyük bir test sınıfına doğru tahmin yapılarak açıklanamayacağını gösterir.

Karışıklık matrisi Şekil 1'de, sevk ROC eğrisi Şekil 2'de ve güvenilirlik grafiği Şekil 3'te verilmiştir. Matris derece hatasının yönünü, ROC eğrisi ikili sevk sıralamasını, güvenilirlik grafiği ise güven ile gözlenen doğruluğun ilişkisini gösterir. Aynı sınıflandırıcı bu üç gösterimde farklı bir açıdan değerlendirilir; yüksek bir AUC bütün derece sınıflarının aynı duyarlılığa sahip olduğunu belirtmez.

![Şekil 1. B0-T42 iç test karışıklık matrisi](../sekiller/confusion_matrix.png)

![Şekil 2. B0-T42 iç test sevk edilebilir DR ROC eğrisi](../sekiller/roc_referable.png)

![Şekil 3. B0-T42 iç test güvenilirlik grafiği](../sekiller/reliability.png)

### 5.4 Renk uyumu ve APTOS dış doğrulama

Tablo 5 ham renkli APTOS girdisiyle eğitim biçimine uyumlu ön işlemeden geçirilmiş girdiyi karşılaştırır. Modelin etiket uzayı değişmemiştir. Karşılaştırmanın değişkeni, renk ve kontrast biçiminin eğitime uyarlanmasıdır. Bu nedenle sonuç iki bağımsız mimarinin yarışı olarak değerlendirilmemiştir.

**Tablo 5.** Ham ve uyumlu girdi karşılaştırması; APTOS 2019; n=3.662

| Girdi | QWK | makro-F1 | MAE | Brier | ECE | sevk AUC |
|---|---|---|---|---|---|---|
| Ham APTOS | -0,174 | 0,146 | 1,379 | 0,858 | 0,215 | 0,539 |
| Uyumlu APTOS | 0,837 | 0,402 | 0,432 | 0,569 | 0,114 | 0,958 |

Tablo 5'te en yüksek QWK uyumlu girdide 0,837, en düşük ham girdide −0,175'tir; kaynak değerlerle fark 1,011'dir. Makro-F1 0,146'dan 0,402'ye 0,256; sevk AUC 0,539'dan 0,958'e 0,420 artmıştır. Hata ölçütlerinde en düşük değerler uyumlu girdidedir: MAE 1,379'dan 0,432'ye, Brier 0,858'den 0,569'a, ECE 0,215'ten 0,114'e değişir. Kaynak değerlerden hesaplanan azalmalar sırasıyla 0,947, 0,288 ve 0,101'dir.

Bu farklar ön işlemenin değerlendirme sonucunu değiştirdiğini gösterir; bütün sınıfların aynı ölçüde ayrıldığını göstermez. Uyumlu APTOS'taki 370 Hafif görüntünün hiçbiri Hafif olarak tahmin edilmemiştir; bunların 219'u Orta, 83'ü Şiddetli tahmin edilmiştir. Beş sınıflı QWK'nin yükselmesi bu sınıftaki sıfır duyarlılığı ortadan kaldırmaz. Bu nedenle dış veri değerlendirmesinde yalnız QWK'ye dayanarak sınıf düzeyindeki davranış çıkarılmamıştır. Ön işleme karşılaştırması Şekil 4'te, uyumlu APTOS matrisi Şekil 5'te gösterilmiştir.

![Şekil 4. APTOS 2019 ham ve uyumlu ön işleme ölçütleri](../sekiller/aptos_uyum.png)

![Şekil 5. Uyumlu APTOS 2019 karışıklık matrisi](../sekiller/aptos_cm.png)

### 5.5 Çoklu tohum tekrarı

B0 tohum tekrarı Tablo 6'da verilmiştir. Aynı veri bölmesi üzerinde ayrı başlangıçlar kullanıldığı için tohumlar farklı test örneklemleri değildir. Değişim, eğitimdeki rastgelelik ve seçilen kontrol noktasının etkisini içerir. Üç tekrar, geniş bir rastgelelik dağılımının kesin tahmini olarak sunulmamıştır.

**Tablo 6.** B0 rastgelelik tohumu tekrarları; İç test n=4.968 ve APTOS 2019 n=3.662

| Model | İç QWK | makro-F1 | MAE | Brier | ECE | sevk AUC | APTOS QWK |
|---|---|---|---|---|---|---|---|
| B0-T42 | 0,777 | 0,603 | 0,563 | 0,534 | 0,066 | 0,908 | 0,837 |
| B0-T123 | 0,793 | 0,604 | 0,533 | 0,540 | 0,139 | 0,918 | 0,843 |
| B0-T456 | 0,795 | 0,600 | 0,538 | 0,532 | 0,066 | 0,913 | 0,843 |

Tablo 6'da iç test QWK'si B0-T456 için 0,795 ile en yüksek, B0-T42 için 0,777 ile en düşüktür; fark 0,018'dir. APTOS QWK'si de bu iki modelde sırasıyla 0,843 ve 0,837 olup fark 0,007'dir. İç test makro-F1'i B0-T123 için 0,604 ile en yüksek, B0-T456 için 0,600 ile en düşüktür. Dolayısıyla en yüksek QWK'ye sahip tekrar bütün ölçütlerde en yüksek değerleri üretmez. Tohum karşılaştırması Şekil 6'da aynı iki veri ortamı için gösterilmiştir.

![Şekil 6. B0-T42, B0-T123 ve B0-T456 iç test ve APTOS ölçütleri](../sekiller/coklu_seed.png)

### 5.6 EfficientNet-B3 sonuçları

Tablo 7, B3-T42 ve B3-T123 bağımsız test sonuçlarını verir. B3 koşulunda giriş çözünürlüğü ve mimari yanında dropout, öğrenme oranı, mini yığın, ağırlık azalması ve sıralı kayıp da B0 koşulundan farklıdır. Bu karşılaştırma yalnız ağ büyüklüğünün tek değişken olduğu bir ablasyon değildir.

**Tablo 7.** B3 bağımsız değerlendirme sonuçları; İç test; n=4.968

| Model | QWK | makro-F1 | MAE | Brier | ECE | sevk AUC |
|---|---|---|---|---|---|---|
| B3-T42 | 0,798 | 0,612 | 0,520 | 0,539 | 0,103 | 0,920 |
| B3-T123 | 0,805 | 0,606 | 0,520 | 0,524 | 0,071 | 0,923 |

Tablo 7'de en yüksek QWK B3-T123 için 0,805, en düşük B3-T42 için 0,798'dir; fark 0,007'dir. Sevk AUC 0,923 ile B3-T123'te daha yüksek, makro-F1 0,612 ile B3-T42'de daha yüksektir. Brier ve ECE B3-T123'te sırasıyla 0,524 ve 0,071 iken B3-T42'de 0,539 ve 0,103'tür. Eğitim geçmişleri sırasıyla yedi ve sekiz eğitim dönemi kaydeder. Bu sayılar yapılandırılmış 20 dönem üst sınırına ulaşıldığını göstermez; erken durdurmayla uyumludur.

### 5.7 Topluluk ve eşik sonuçları

Tablo 8 aynı topluluk analizinin iç test sonuçlarını gösterir. B0×3, B3×2 ve Tümü×5 üyelerin özgün ve yatay çevrilmiş olasılıklarını eşit ağırlıkla birleştirir. +eşik satırları aynı olasılıkları doğrulamada öğrenilen derece eşikleriyle karara dönüştürür; yeni bir ağ eğitimi yapılmaz.

**Tablo 8.** Topluluk ve karar eşikleri; İç test; n=4.968

| Varyant | QWK | makro-F1 | sevk AUC | doğruluk | ECE |
|---|---|---|---|---|---|
| B0×3 | 0,814 | 0,627 | 0,926 | 0,627 | 0,028 |
| B0×3+eşik | 0,836 | 0,553 | 0,926 | 0,561 | 0,028 |
| B3×2 | 0,813 | 0,628 | 0,929 | 0,629 | 0,041 |
| B3×2+eşik | 0,836 | 0,510 | 0,929 | 0,523 | 0,041 |
| Tümü×5 | 0,820 | 0,640 | 0,931 | 0,640 | 0,022 |
| Tümü×5+eşik | 0,841 | 0,514 | 0,931 | 0,530 | 0,022 |

Tablo 8'de en yüksek QWK Tümü×5+eşik için 0,841, en düşük B3×2 için 0,813'tür; fark 0,028'dir. En yüksek makro-F1 Tümü×5 için 0,640, en düşük B3×2+eşik için 0,510 ve fark 0,131'dir. Tümü×5'e eşik uygulanması QWK'yi kaynak değerlerle 0,022 artırırken makro-F1'i 0,127 ve doğruluğu 0,110 azaltır. AUC 0,932 düzeyinde aynı kalır. Böylece QWK için öğrenilen kararın bütün ölçütlerde eş yönlü bir değişim oluşturmadığı görülür.

ECE sütunu aynı olasılıkların güvenini ölçer. Derece eşikleri olasılık vektörünü değiştirmediğinden eşikli ve eşiksiz satırlarda aynı ECE elde edilir. Bu durum eşikli kararın kalibre edildiği anlamına gelmez. Model içi topluluklar ve farklı mimarili topluluk aynı ağırlıklandırma kuralıyla kurulmuştur; hiçbir üyeye doğrulama performansına göre ayrı bir katsayı verilmemiştir. Tümü×5 sonucu hem üç B0 hem iki B3 üyesini içerdiğinden yalnız mimari çeşitliliği ile model sayısının etkisi bu tablodan ayrılamaz.

APTOS topluluk sonuçları Tablo 9'da sunulmuştur. Aynı doğrulama eşiklerinin dış veriye aktarılması, dış etiketlerle yeniden eşik ayarı yapılmasından ayrılır. Bu aktarım, eşik kuralının iç doğrulama ortamından başka bir dağılıma taşındığında nasıl davrandığını gösterir.

**Tablo 9.** Toplulukların dış doğrulaması; APTOS 2019; n=3.662

| Varyant | QWK | makro-F1 | sevk AUC | doğruluk | ECE |
|---|---|---|---|---|---|
| B0×3 | 0,863 | 0,464 | 0,966 | 0,705 | 0,062 |
| B0×3+eşik | 0,858 | 0,490 | 0,966 | 0,658 | 0,062 |
| B3×2 | 0,863 | 0,443 | 0,968 | 0,668 | 0,091 |
| B3×2+eşik | 0,852 | 0,436 | 0,968 | 0,608 | 0,091 |
| Tümü×5 | 0,869 | 0,464 | 0,968 | 0,698 | 0,056 |
| Tümü×5+eşik | 0,856 | 0,458 | 0,968 | 0,623 | 0,056 |

Tablo 9'da QWK Tümü×5 için 0,869 ile en yüksek, B3×2+eşik için 0,852 ile en düşüktür; kaynak değerlerle fark 0,018'dir. Tümü×5'e eşik uygulanınca QWK 0,856'ya, makro-F1 0,458'e ve doğruluk 0,623'e değişir. QWK azalması kaynak değerlerle 0,013'tür. İç testte QWK artışı sağlayan aynı karar kuralının APTOS'ta azalma üretmesi, eşik seçiminin yapıldığı dağılıma bağlılığını gösterir. Bu sonuç dış veri üzerinde yeni bir eşik araması yapılarak düzeltilmiş olarak raporlanmamıştır.

### 5.8 Messidor-2 dış doğrulama

Messidor-2 değerlendirmesi 1.744 derecelendirilebilir görüntü içerir. Sınıfların sırasıyla sayıları 1.017, 270, 347, 75 ve 35'tir. Bu dağılım yaklaşık eşit destekli iç testten farklıdır. Renk uyumunda yeşil kanal, eşik 10 ile retina alanı kırpma, 512 × 512'e ölçekleme ve CLAHE aynı tanımla kullanılmıştır. Sonuçlar Tablo 10'da verilmiştir; eşikler iç doğrulamada öğrenilen değerleri korur.

**Tablo 10.** Toplulukların dış doğrulaması; Messidor-2; n=1.744

| Varyant | QWK | makro-F1 | sevk AUC | doğruluk | ECE |
|---|---|---|---|---|---|
| B0×3 | 0,650 | 0,482 | 0,935 | 0,694 | 0,036 |
| B0×3+eşik | 0,669 | 0,416 | 0,935 | 0,657 | 0,036 |
| B3×2 | 0,765 | 0,530 | 0,950 | 0,729 | 0,056 |
| B3×2+eşik | 0,784 | 0,470 | 0,950 | 0,681 | 0,056 |
| Tümü×5 | 0,700 | 0,505 | 0,950 | 0,716 | 0,020 |
| Tümü×5+eşik | 0,740 | 0,438 | 0,950 | 0,664 | 0,020 |

Tablo 10'da en yüksek QWK B3×2+eşik için 0,784, en düşük B0×3 için 0,650 ve fark 0,134'tür. En yüksek makro-F1 B3×2 için 0,530, en düşük B0×3+eşik için 0,416 ve fark 0,114'tür. Tümü×5'in QWK'si 0,700'den eşikle 0,740'a yükselirken makro-F1 0,505'ten 0,438'e, doğruluk 0,716'dan 0,664'e iner. Sevk AUC her iki durumda 0,950'dir. Bu nedenle Messidor-2'de en yüksek QWK'ye sahip varyantla en yüksek makro-F1'e sahip varyant aynı değildir.

Messidor-2'nin çoğunluk sınıfı DR yoktur ve Proliferatif destek yalnız 35 görüntüdür. İç test ile dış veri doğruluğunun farklı olması, tek başına dış verinin daha kolay veya daha zor olduğunu kanıtlamaz; destek ve etiket dağılımı değişmiştir. Sevk AUC'nin hesaplanmasında yine derece en az iki pozitif kabul edilir. Maküla ödemi için ayrı çıktı olmadığı için literatürde DR veya ödem üzerinden tanımlanan birleşik sevk hedefi burada yeniden kurulmamıştır.

### 5.9 Literatürle karşılaştırma

Tümü×5'in Messidor-2 sevk AUC'si 0,950, Gulshan ve arkadaşlarının 0,990 sonucundan 0,040 düşük, Voets ve arkadaşlarının 0,853 sonucundan 0,097 yüksektir [1], [9]. Bu farklar aynı görüntülerde eşleştirilmiş karşılaştırmalar değildir. Mevcut 1.744 görüntülü alt küme, Gulshan'ın 1.748 görüntülü değerlendirmesiyle aynı büyüklükte değildir. Ayrıca sevk hedefinin maküla ödemini içerip içermemesi sonucun anlamını değiştirir. Bu nedenlerle sayısal fark, yöntemlerden birinin bütün klinik koşullarda üstünlüğü olarak kullanılmamıştır.

Chilukoti ve arkadaşlarının Messidor QWK'si 0,944'tür [6]. Tümü×5'in Messidor-2 eşiksiz ve eşikli değerleri 0,700 ve 0,740 olduğundan farklar sırasıyla 0,244 ve 0,204'tür. Ancak Messidor ile Messidor-2 adları, veri sürümü ve bölme protokolü açıklanmadan aynı deney olarak kabul edilmemiştir. Tablo 1 bu karşılaştırmalarda görev ve ölçüt ayrımını korur. Beş dereceli QWK ile sevk AUC'nin farklı sonuç vermesi de çelişki değildir: ilk ölçüt bütün derece kararlarını, ikincisi birleştirilmiş ikili olasılık sıralamasını değerlendirir.

Mevcut deneyler ortak bir iç bölme, iki dış veri ortamı ve açık karar tanımıyla raporlanmıştır. Bulguların kapsamı bu retrospektif görüntülerle sınırlıdır. Klinik iş akışındaki görüntülenebilirlik, hasta başına sevk, üst okuma ve prospektif izlem bu tablolardaki sonuçlardan çıkarılmamıştır. Bu boyutlar Abràmoff ve Ruamviboonsuk çalışmalarında farklı tasarımlar altında değerlendirilmiştir [2], [11]. Böylece literatür karşılaştırması yalnız sayıları yan yana vermekle kalmaz, hangi iddianın hangi deney birimiyle desteklendiğini de ayırır.
