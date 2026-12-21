# Makale v3 Değişiklik Kaydı

Bu kayıt, `makale_v2_dogrulanmis.md` içeriğinin `makale_v3.md` içindeki yeni konumlarını ve birleştirmeleri gösterir. Yeni bilimsel bilgi, kaynak veya deney sonucu eklenmemiştir.

## Taşınan ve Birleştirilen İçerik

| v2 konumu | v3 konumu | İşlem |
|---|---|---|
| Başlık | Başlık | Önerilen dergi başlığıyla değiştirildi; kapsam terimleri korundu. |
| Özet | Özet | Amaç–yöntem–bulgular–sonuç sırasına getirildi; dosya yolları çıkarıldı; kısaltmalar açıldı; beş anahtar kelime bırakıldı. |
| 1. Giriş; 2.1–2.6 | 1. Giriş; 1.1 İlgili Çalışmalar | Klinik bağlam, ön işleme, EfficientNet, topluluk, büyük doğrulamalar, yeniden üretim, temel model ve gerçek yaşam çalışmaları tematik olarak birleştirildi. Tekrarlanan Gulshan, Abràmoff, Voets ve Ruamviboonsuk anlatımları birer kez verildi. |
| 3.1–3.6 | 1.2 Araştırma Boşluğu ve Amaç | Hasta bağımsızlığı, etiket belirsizliği, sınıf dengesizliği, çoklu ölçüt, dış veri ve açıklanabilirlik boşlukları araştırma amacıyla birleştirildi. |
| 4.1 | 2.1 | Beş sınıfın sırası olağan dille tanımlandı; yazılım sınıf adı Ek A'ya taşındı. |
| 4.2 | 2.2 | Hasta kimliği ve iki aşamalı grup bölme korundu; hata sınıfı ve yapılandırma anahtarları olağan dille anlatıldı. |
| 4.3 | 2.3 | Kırpma, yeşil kanal, CLAHE, Ben Graham düzeltmesi ve normalleştirme bir araya getirildi; işlem formülü (1) olarak numaralandırıldı. |
| 4.4 | 2.4 | Veri artırma adımları Türkçeleştirilerek sadeleştirildi. |
| 4.5 | 2.5 ve Tablo 2 | B0 ve B3 mimarileri ile hiperparametreleri tek karşılaştırma tablosunda birleştirildi; kod alan adları çıkarıldı. |
| 4.6 | 2.6 | Sınıf ağırlığı, çapraz entropi ve sıralı kayıp ayrı numaralı formüllerle verildi. |
| 4.8 | 2.7 | TTA, topluluk ve sıralı eşik araması tek yöntem alt bölümünde birleştirildi. |
| 4.7 | 2.8 | QWK, makro-F1, AUC, MAE, Brier, ECE ve hasta-bootstrap açıklamaları birleştirildi; formüller numaralandırıldı. |
| 4.9 | 2.9 | Grad-CAM ve model dışa aktarma olağan dille özetlendi; teknik giriş/çıkış adları Ek A'ya taşındı. |
| 5.1 | 3.1 ve Tablo 3 | Hazır/yeni bölme karşılaştırması korundu; tabloya başlık ve metin içi atıf eklendi. |
| 5.2 | 3.2, Tablo 4, Şekil 1–3 | İç test ölçütleri üç ondalığa getirildi; precision/recall Türkçeleştirildi; bütün şekillere metinde atıf eklendi. |
| 5.3 | 3.3, Tablo 5, Şekil 4–5 | Ham/uyumlu APTOS ölçütleri korundu. Ham karışıklık matrisi ve şekille yinelenen uyumlu karışıklık matrisi tablosu çıkarıldı; uyumlu matris yalnız Şekil 5 olarak bırakıldı. |
| 5.4 | 2.1, 2.3, 2.8 ve 3.6 | Messidor-2 veri dağılımı yöntem/veri bölümüne, değerlendirme sonuçları dış doğrulamaya taşındı. |
| 5.5 | 3.4 ve Tablo 6 | B0 ve B3 çoklu rastgelelik tohumu sonuçları tek tabloda birleştirildi. |
| 5.6 | 3.5, 3.6, Tablo 7–8 | 13 sütunlu tablo iç test ve dış doğrulama tablolarına bölündü. Tekil model satırları, aynı değerler Tablo 6'da bulunduğundan yinelenmedi. |
| 6. Sınırlamalar | 4.4 | Dokuz sınırlama Tartışma altına taşındı; dosya yolları Ek A'ya alındı. |
| 7. Sonuç | 5. Sonuç | Sonuçlar dosya yolları olmadan ve yinelenen uygulama ayrıntıları çıkarılarak korundu. |
| Kaynaklar | Kaynakça | Metinde atıf almayan eski [1] çıkarıldı; kalan kaynaklar ilk geçiş sırasına göre [1]–[15] numaralandırıldı ve IEEE biçimine getirildi. |
| Ana metindeki dosya yolları ve kod simgeleri | Ek A | Yeniden üretilebilirlik eşleme tablosunda toplandı. |

## Birleştirilen Tekrarlar

- Gulshan ve arkadaşlarının EyePACS-1/Messidor-2 sonuçları eski 1, 2.6, 3.4 ve 5.4'ten 1 ve 4.2'ye ayrıştırıldı; aynı veri açıklaması yinelenmedi.
- Abràmoff ve arkadaşlarının 900/819 katılımcı ile %87,2/%90,7/%96,1 sonuçları eski 1, 2.5 ve 2.6'dan Giriş ve Tablo 1'e birleştirildi.
- Voets yeniden üretimi eski 2.3, 2.6 ve 3.5'ten 1.1 ve 4.2'ye taşındı.
- Ruamviboonsuk prospektif çalışma bilgileri eski 2.5, 2.6, 3.5 ve 6'dan 1.1 ve 4.4'e taşındı.
- DeepDRiD hasta bağımsızlığı ve görüntü kalitesi anlatımları eski 3.1 ve 3.6'dan 1.2 ve 4.4'e ayrıştırıldı.

## Silinenler

- “Toplam: N cümle; DOĞRU/YANLIŞ/DESTEKSİZ/KAYNAK YOK” denetim satırları yayın metni olmadığı için tamamen silindi.
- Ana metindeki bütün yerel dosya yolları ve fonksiyon/sınıf/alan adları okunabilirlik için çıkarıldı; dosya eşlemeleri ve gerekli kod simgeleri Ek A'da korundu.
- APTOS ham karışıklık matrisi, ana sonuç tablosu ve şekil karşılaştırması bulunduğu için çıkarıldı. Sayısal ana ölçütler kaybolmadı.
- APTOS uyumlu karışıklık matrisi tablosu, aynı veriyi gösteren Şekil 5 ile yinelendiği için çıkarıldı; sınırlamalardaki 370, 219 ve 83 gözlemleri korundu.
- Geniş topluluk tablosundaki tekil model satırları, aynı tekil sonuçlar çoklu rastgelelik tohumu tablosunda bulunduğu için yinelenmedi. B0×3, B3×2 ve beş modelli toplulukların eşikli/eşiksiz sonuçları korundu.
- Kaynakçadaki Wu ve arkadaşları kaynağı metin içinde atıf almadığı için çıkarıldı.
- Sonuç bölümündeki sabit ön işleme meta verisi ve masaüstü uygulama sözleşmesi, yöntem 2.9 ve Ek A'da bulunduğu için sonuçtan çıkarıldı; olgu kaybı yoktur.

## Biçimsel Düzeltmeler

- Bölümler IMRaD düzenine getirildi; sınırlamalar 4.4'e taşındı.
- Bütün tablolar üst başlıklı ve numaralı hâle getirildi; bütün tablo ve şekillere metinde numarayla atıf eklendi.
- Ölçütler tablolarda üç ondalıkla ve Türkçe ondalık virgülle verildi.
- Teknik terimler Türkçeleştirildi; ilk kullanımda gerekli İngilizce açılımlar verildi.
- Tamamlanmış deneyler geçmiş zamanda, tanımlar geniş zamanda ve “Bu çalışma” ifadesiyle anlatıldı.
