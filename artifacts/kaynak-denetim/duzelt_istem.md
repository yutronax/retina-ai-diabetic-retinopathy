# Görev: ChatGPT kaynak denetimi bulgularını doğrula ve makaleye uygula

Çalışma kökü: C:\Users\kuyus\OneDrive\Belgeler\Masaüstü\projelerim\Medikal
Makale bölümleri (düzenlenecek, Markdown): `arastirma/bolumler4/01_ozet.md` … `08_sonuc.md`.
ChatGPT bulguları: `artifacts/kaynak-denetim/<bölüm>_chatgpt.md` (her bölüm için; satırlar: #, cümle, durum, kanıt, öneri).
Tam kaynak metinleri: `arastirma/kaynaklar/` — numara eşlemesi: [1]=ref2, [2]=e1, [3]=ref10, [4]=e4, [5]=e9, [6]=ref5, [7]=ref3, [8]=e7, [9]=e2, [10]=e3, [11]=e8, [12]=ref6, [13]=e5, [14]=ref4, [15]=e10 (`.txt` dosyaları).
Bizim ölçümler (TAM HASSASİYET): `retina-ai-v2/outputs/` altındaki JSON/CSV dosyaları (logs/metrics.json, logs/per_class.csv, seeds/*.json, seeds/aptos_*/metrics.json, external/*.json, b3/*.json, b3/logs_s*/history.json, ensemble/ensemble_sonuc_aptos.json, ensemble/ensemble_sonuc_messidor.json, analiz/sizinti_analizi.json, ensemble/messidor_dagilim.txt).

ÖNEMLİ: ChatGPT'ye verilen ölçümler 4 ondalığa yuvarlanmıştı ve kaynaklardan yalnız kısa alıntılar verilmişti. Bu yüzden bulgularının bir kısmı yanlış alarmdır. Her bulguyu kendin kontrol et:
1. "DOĞRULANAMAZ (kod)" bulgularını YOK SAY.
2. Yuvarlama/sayı bulguları (YANLIŞ): değeri ilgili JSON'dan TAM hassasiyetle oku, standart yuvarlamayla 3 ondalığa çevir. Makaledeki değer buna eşitse dokunma; değilse makaledeki metin ve tablo hücresini düzelt (Türkçe virgül).
3. "ALINTIDA YOK" literatür bulguları: ilgili TAM kaynak `.txt` dosyasında ara (Grep). Bilgi/sayı varsa dokunma. Yoksa cümleyi çıkar ya da kaynakta geçen biçime düzelt.
4. "YORUM" bulguları: cümleyi çıkar veya ChatGPT'nin önerdiği olgusal biçime çevir (yeni bilgi ekleme).
5. "BAŞLIK UYUMSUZ": 2.1'deki EyePACS (Cuadros ve Bresnick) paragrafı klasik görüntü işleme değil tarama sistemidir → 2.5 "Ticari ve otonom sistemler" altına taşı. 2.4 başlığını "Retinal temel modeller" yap (RETFound içeriğiyle uyumlu). 07_sinirlamalar'daki başlık bulgusunu bulguya göre değerlendir.
6. Gerçek YANLIŞ atıf içerikleri: örn. 02_giris'te Gulshan [1] sevk tanımı "orta veya daha ileri DR, sevk edilebilir diyabetik maküla ödemi ya da her ikisi" olmalı; Abràmoff [2] sayıları kaynağa göre düzelt; Rasta [3] ölçütü "duyarlılık ve özgüllük".
Kurallar: yeni kaynak, yeni sayı, yorum ekleme. Başlık/tablo/şekil/formül numaraları ve model adları (B0-T42, B3×2, Tümü×5) korunur. "Toplam: …" gibi denetim satırı yazma. Yalnız `arastirma/bolumler4/0*.md` dosyalarını değiştir, git commit yapma.

Sonunda `artifacts/kaynak-denetim/uygulama_raporu.md` yaz: her bölüm için | bulgu | karar (uygulandı / yanlış alarm: neden) | değişiklik |. Ve kısa özet: kaç bulgu uygulandı, kaç yanlış alarm.
