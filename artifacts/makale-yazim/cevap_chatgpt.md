Akademik yazım ve sunum açısından makale incelemesi

Genel değerlendirme: Makale, mevcut yazım biçimiyle hakemli bir dergi makalesinden çok ayrıntılı bir teknik proje ve deney raporu görünümündedir. Akademik sunum açısından en önemli sorunlar; bağımsız bir Tartışma bölümünün bulunmaması, kaynak kod dosyalarına sürekli gönderme yapılması, literatürün tekrarlı sunulması ve deney sonuçlarının yeterince bütünleştirilmemesidir.

Yazım ve akademik sunum açısından kapsamlı düzeltme (Major Revision) önerilmektedir.

Bu değerlendirme yalnızca yazım, biçim, yapı ve akademik sunumu kapsamaktadır. Bilimsel içerik, sayılar ve kaynakların doğruluğu değerlendirilmemiştir.

A) En önemli 10 sorun
1. [Genel yapı] IMRaD düzeninin sağlanmaması

Sorun: Makale, Giriş–Yöntem–Bulgular–Tartışma (IMRaD) düzenini tam olarak karşılamamaktadır. Mevcut Yöntemler ve Mevcut Yöntemlerin Eksiklikleri bölümleri gereğinden fazla yer kaplarken bağımsız Tartışma bölümü bulunmamaktadır.

Somut düzeltme: Ana bölüm düzeni aşağıdaki biçime dönüştürülmelidir:

Giriş

Materyal ve Yöntem

Bulgular

Tartışma

Sonuç

Kaynakça

Literatür incelemesi Giriş altında, sınırlamalar ise Tartışma altında sunulmalıdır.

2. [Makalenin tamamı] Kaynak kodu ve dosya yollarının akademik metni bölmesi

Sorun: Neredeyse her cümlenin sonunda Python, YAML, JSON veya CSV dosyalarına gönderme yapılmaktadır. Bu kullanım, makalenin okunabilirliğini azaltmakta ve teknik dokümantasyon görünümü oluşturmaktadır.

Örneğin:

retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json

Somut düzeltme: Dosya yolları ana metinden kaldırılmalı, mevcut izlenebilirlik bilgileri ek materyalde veya ayrı bir yeniden üretilebilirlik tablosunda korunmalıdır. Akademik kaynaklar ile deney çıktılarının gösterimi birbirinden ayrılmalıdır.

Özette hiçbir yerel dosya yolu bulunmamalıdır.

3. [Tartışma] Bağımsız tartışma bölümünün bulunmaması

Sorun: Bulgular sayısal olarak sunulmakta ancak mevcut literatürle ilişkileri ayrı bir bölümde ele alınmamaktadır. Sınırlamalar bölümü bu işlevi tek başına karşılamamaktadır.

Somut düzeltme: Mevcut bilgiler kullanılarak Tartışma bölümü oluşturulmalı ve aşağıdaki konular ele alınmalıdır:

Hasta düzeyinde veri ayrımının değerlendirilmesi.

Renk uyumu öncesi ve sonrası sonuçların yorumlanması.

EfficientNet-B0 ve B3 sonuçlarının karşılaştırılması.

Topluluk öğrenmesi ve eşik uygulamasının farklı ölçütlere etkisi.

APTOS ve Messidor-2 sonuçlarının mevcut literatür bağlamında ele alınması.

Çalışmanın sınırlamaları.

Yeni bilimsel iddialar eklenmeden mevcut sonuçlar arasındaki ilişkiler açıklanmalıdır.

4. [Giriş] Araştırma boşluğu, amaç ve katkıların yeterince belirgin olmaması

Sorun: Giriş, önceki çalışmaların sayısal sonuçlarını aktardıktan sonra doğrudan kullanılan yöntemlere geçmektedir. Araştırma boşluğu ve çalışmanın amacı birbirinden açıkça ayrılmamıştır.

Somut düzeltme: Giriş aşağıdaki mantıksal sırayla yeniden düzenlenmelidir:

Problem tanımı → İlgili çalışmalar → Mevcut yöntemlerin sınırlamaları → Araştırma amacı → Çalışmanın katkıları.

Son paragrafta hasta düzeyinde bölme, renk uyumu, çoklu model değerlendirmesi ve dış doğrulama, mevcut çalışmanın kapsamı olarak bütünlüklü biçimde sunulmalıdır. Kanıtlanmamış özgünlük veya üstünlük ifadeleri kullanılmamalıdır.

5. [Özet] Amaç–yöntem–bulgular–sonuç bütünlüğünün eksikliği

Sorun: Özet, araştırma amacından çok deney hattının teknik tanımıyla başlamaktadır. Bölme algoritmasının hesaplama ayrıntıları ve dosya yolları özeti gereksiz yere yoğunlaştırmaktadır. Son cümle bir performans değeriyle bitmekte, genel sonuç değerlendirmesi bulunmamaktadır.

Ayrıca QWK ve TTA kısaltmaları ilk kullanımda açıklanmamıştır.

Somut düzeltme: Özet; amaç, yöntem, temel bulgular ve sonuç sırasıyla, en fazla 250 kelime olacak şekilde yeniden yazılmalıdır. Teknik uygulama ayrıntıları yöntem bölümüne taşınmalı ve anahtar kelime sayısı beşe indirilmelidir.

6. [Mevcut Yöntemler ve Eksiklikler] Literatür tekrarları

Sorun: Aynı çalışmalar farklı bölümlerde benzer bilgilerle tekrar edilmektedir.

Çalışma

	

Tekrarlandığı bölümler




Gulshan ve ark.

	

1, 2.6, 3.4, 5.4




Abràmoff ve ark.

	

1, 2.5, 2.6




Voets ve ark.

	

2.3, 2.6, 3.5




Ruamviboonsuk ve ark.

	

2.5, 2.6, 3.5, 6




DeepDRiD

	

3.1, 3.6

Bu atıfların farklı amaçlarla yeniden kullanılması tek başına sorun değildir; sorun, aynı açıklamaların ve sayısal ayrıntıların tekrar edilmesidir.

Somut düzeltme: Literatür, kronolojik veya çalışma bazlı uzun anlatımlar yerine tematik bir sentez biçiminde sunulmalıdır. Ayrıntılı karşılaştırma değerleri literatür tablosunda tutulmalı, metinde yalnızca araştırma amacıyla ilişkili noktalar açıklanmalıdır.

7. [Önerilen Sistem] Akademik yöntem anlatımı yerine yazılım dokümantasyonu kullanılması

Sorun: Fonksiyon adları, yapılandırma anahtarları, hata sınıfları ve dosya alanları yoğun biçimde kullanılmaktadır.

Örnekler: requires_grad, ValueError, warn_fallback, OrderedImageFolder.

Ayrıca model hiperparametreleri uzun ve karmaşık paragraflarda sıralanmaktadır.

Somut düzeltme: Yöntem bölümü, yazılımın nasıl kodlandığından çok deneysel yöntemin nasıl uygulandığını açıklamalıdır. Yeniden üretilebilirlik için gerekli parametreler korunmalı, ancak B0 ve B3 hiperparametreleri karşılaştırmalı tek bir tabloda sunulmalıdır.

Matematiksel ifadeler ayrı satırlarda, gerekli olanlar numaralandırılarak verilmelidir. Değişkenler ilk kullanıldıkları yerde tanımlanmalıdır.

8. [Bulgular] Tablo ve şekil sunumunun akademik biçime uygun olmaması

Sorun: Makalede 9 tablo ve 6 şekil yer almaktadır. Tabloların numaraları ve açıklayıcı başlıkları bulunmamaktadır. Şekiller numaralandırılmış olsa da çoğuna metin içerisinde açıkça atıf yapılmamıştır.

Özellikle 5.6 bölümündeki 13 sütunlu tablo, iki sütunlu dergi sayfa düzeninde okunabilirlik sorunu oluşturabilir. Uyumlu APTOS karışıklık matrisi hem tablo hem şekil olarak sunulmaktadır.

Somut düzeltme:

Tablo başlıkları tablonun üstünde, şekil açıklamaları şeklin altında verilmelidir.

Her tablo ve şekle metin içinde numarasıyla atıf yapılmalıdır.

Aynı veriyi gösteren tablo ve şekillerden biri ana metinden çıkarılmalıdır.

Geniş topluluk sonuçları tablosu iç test ve dış doğrulama sonuçları olarak ayrılabilir.

Ayrıntılı deney varyantları ek materyale taşınabilir.

Performans ölçütlerinde ortak bir ondalık basamak standardı uygulanmalıdır.

Şekillerin gerçek görselleri paylaşılmadığından çözünürlük, eksen yazıları, renk seçimi ve görsel okunabilirlik değerlendirilememiştir.

9. [Makalenin tamamı] Türkçe akademik dil ve terim tutarsızlığı

Sorun: Türkçe ve İngilizce teknik terimler düzensiz biçimde bir arada kullanılmaktadır. Ayrıca “bu çalışma”, “çalışmamız”, “bu proje” ve “bu sistem” ifadeleri arasında geçiş yapılmaktadır. Yöntem anlatımında geniş zaman ve geçmiş zaman karışmaktadır.

Somut düzeltme: Tamamlanmış deneyler geçmiş zamanla, matematiksel tanımlar ve genel yöntem açıklamaları geniş zamanla anlatılmalıdır. Çalışmanın tamamında ağırlıklı olarak nesnel ve edilgen akademik anlatım kullanılmalıdır.

Önerilen terminoloji:

Mevcut kullanım

	

Önerilen kullanım




Hasta-bazlı

	

Hasta düzeyinde




Seed

	

Rastgelelik tohumu




Epoch

	

Eğitim dönemi




Batch

	

Mini yığın




Dropout

	

Rastgele devre dışı bırakma (dropout)




Checkpoint

	

Model kontrol noktası




Precision

	

Kesinlik




Recall

	

Duyarlılık




One-vs-rest

	

Bire karşı diğerleri




Ordinal

	

Sıralı




TTA

	

Test zamanı veri artırma (TTA)




Bootstrap

	

Bootstrap yeniden örnekleme




Gaussian bulanıklaştırma

	

Gauss bulanıklaştırması




Manifest

	

Veri bölme kayıt listesi




Pivotal çalışma

	

Kilit klinik çalışma

Sınıfların İngilizce kod adları yöntem bölümünde bir kez tanımlanmalı, anlatımda Türkçe sınıf adları kullanılmalıdır.

10. [Kaynakça ve editoryal biçim] Atıf standardının karışık olması

Sorun: Metin içindeki numaralı atıflar IEEE benzeri bir biçimdeyken kaynakça APA benzeri yazar–yıl düzeninde hazırlanmıştır. Dolayısıyla tek bir kaynakça standardı uygulanmamaktadır.

Diğer biçim sorunları:

[1] numaralı kaynak kaynakçada bulunmasına rağmen metinde kullanılmamıştır.

İlk metin içi atıf [2] ile başlamaktadır.

[9], [11], [12] ve [13] numaralı kaynaklarda yazar listeleri et al. ile kısaltılmıştır.

[6] ve [16] numaralı ön baskı kaynaklarının gösterimi seçilecek dergi standardına uyarlanmalıdır.

Özet ve Sınırlamalar bölümlerindeki “DOĞRU”, “YANLIŞ”, “DESTEKSİZ” ve “KAYNAK YOK” değerlendirme satırları makale metninde kalmıştır.

Somut düzeltme: Numaralı atıf sistemine uygunluğu nedeniyle IEEE biçimi esas alınabilir. Kaynaklar ilk kullanım sırasına göre yeniden numaralandırılmalı, yazar listeleri ve künye alanları hedef derginin kurallarına göre düzenlenmelidir. Editoryal kontrol satırları yayımlanacak metinden tamamen çıkarılmalıdır.

Kaynakların bibliyografik doğruluğu araştırılmadığından gerçekten eksik olan dış künye bilgileri hakkında kesin hüküm verilmemiştir.

B) Önerilen yeni bölüm iskeleti
Önerilen makale başlığı

Fundus Fotoğraflarından EfficientNet Tabanlı Beş Sınıflı Diyabetik Retinopati Derecelendirmesi: Hasta Düzeyinde Veri Bölme, Renk Uyumu ve Dış Doğrulama

Bu başlık, mevcut başlıktaki temel yöntemleri korurken dış doğrulama kapsamını da görünür kılmaktadır.

Bölüm

	

İçerik




Özet

	

Araştırma amacı, yöntem, temel bulgular ve genel sonuç.




Anahtar Kelimeler

	

Çalışmayı temsil eden beş temel terim.




1. Giriş

	

Problem tanımı, araştırma bağlamı, literatür, araştırma boşluğu ve amaç.




1.1. İlgili Çalışmalar

	

Klasik yöntemler, derin öğrenme, topluluklar ve dış doğrulama çalışmaları.




1.2. Araştırma Boşluğu ve Çalışmanın Katkıları

	

Mevcut yöntemlerin sınırlamaları ve çalışmanın kapsamı.




2. Materyal ve Yöntem

	

Deneysel tasarım ve uygulanan yöntemlerin sistematik açıklaması.




2.1. Veri Kümeleri ve Sınıf Tanımları

	

Eğitim verisi, APTOS, Messidor-2 ve beş DR derecesi.




2.2. Hasta Düzeyinde Veri Bölme

	

Hasta kimliğinin belirlenmesi ve grup temelli veri ayrımı.




2.3. Görüntü Ön İşleme ve Renk Uyumu

	

Kırpma, yeşil kanal, CLAHE ve normalizasyon.




2.4. Veri Artırma

	

Eğitim sırasında uygulanan görüntü dönüşümleri.




2.5. Model Mimarileri ve Eğitim

	

EfficientNet-B0, B3 ve eğitim hiperparametreleri.




2.6. Kayıp Fonksiyonu

	

Sınıf ağırlıkları, çapraz entropi ve sıralı kayıp bileşeni.




2.7. Topluluk Öğrenmesi ve Eşik Optimizasyonu

	

Model birleştirme, TTA ve sıralı eşikler.




2.8. Performans Ölçütleri ve İstatistiksel Değerlendirme

	

QWK, makro-F1, ROC-AUC, MAE, Brier, ECE ve güven aralıkları.




2.9. Açıklanabilirlik ve Modelin Dışa Aktarılması

	

Grad-CAM, ONNX ve sayısal eşdeğerlik kontrolü.




3. Bulgular

	

Deneysel sonuçların tablo, şekil ve açıklamalarla sunulması.




3.1. Veri Sızıntısı Analizi

	

Hazır ve yeniden oluşturulan veri bölümlerinin karşılaştırılması.




3.2. İç Test Sonuçları

	

Tekil model, sınıf bazlı ölçütler ve güven aralıkları.




3.3. Renk Uyumunun Değerlendirilmesi

	

Ham ve uyumlu APTOS sonuçlarının karşılaştırılması.




3.4. Çoklu Rastgelelik Tohumu Deneyleri

	

EfficientNet-B0 ve B3 deney sonuçları.




3.5. Topluluk ve Eşik Optimizasyonu Sonuçları

	

Tekil, topluluk ve eşikli model sonuçları.




3.6. Dış Doğrulama Sonuçları

	

APTOS ve Messidor-2 değerlendirmelerinin bütünleştirilmesi.




4. Tartışma

	

Bulguların mevcut araştırma amacı ve literatür bağlamında yorumlanması.




4.1. Temel Bulguların Değerlendirilmesi

	

Hasta ayrımı, renk uyumu ve model sonuçlarının yorumlanması.




4.2. Literatürle Karşılaştırma

	

Mevcut kaynaklar üzerinden görev ve ölçüt farklılıklarının ele alınması.




4.3. Eşik Optimizasyonu ve Ölçütler Arasındaki İlişki

	

QWK, makro-F1 ve doğruluk sonuçlarının birlikte değerlendirilmesi.




4.4. Çalışmanın Sınırlamaları

	

Mevcut dokuz sınırlamanın tematik biçimde sunulması.




5. Sonuç

	

Araştırma amacına karşılık gelen temel sonuçların kısa özeti.




Beyanlar

	

Hedef derginin gerektirdiği etik, finansman, çıkar çatışması ve erişilebilirlik beyanları.




Kaynakça

	

Tek bir atıf standardına göre düzenlenmiş mevcut kaynaklar.




Ek Materyal

	

Ayrıntılı deney tabloları, teknik parametreler ve mevcut dosya referansları.

Beyanlar bölümü yapısal bir öneridir; makalede bulunmayan etik onay, finansman veya çıkar çatışması bilgileri varsayılarak eklenmemelidir.

C) Özetin yeniden yazılmış hâli
Adsız

Özet

Bu çalışmada, fundus fotoğraflarından diyabetik retinopatinin (DR) beş sınıflı derecelendirilmesi amacıyla EfficientNet-B0 ve EfficientNet-B3 tabanlı bir yaklaşım değerlendirilmiştir. Hasta düzeyinde veri bölme, görüntü
