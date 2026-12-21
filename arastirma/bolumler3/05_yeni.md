## 4. Tartışma

### 4.1. Temel Bulguların Değerlendirilmesi

Hazır bölümde eğitimle ortak 2.822 test hastası bulunurken yeniden oluşturulan üç ikili karşılaştırmada hasta örtüşmesi sıfırdı. APTOS renk uyumundan sonra QWK 1,0111, makro-F1 0,256 ve AUC 0,419 arttı; derece-MAE 0,947, Brier 0,289 ve ECE 0,101 azaldı. B3'ün en yüksek iç test QWK'si 0,805, B0'ın en yüksek iç test QWK'si 0,795'ti; fark 0,010'du.

### 4.2. Literatürle Karşılaştırma

Bu çalışmanın Messidor-2 sevk edilebilir DR AUC'si 0,950'ydi; Gulshan ve arkadaşlarının değeri 0,990 [1], Voets ve arkadaşlarının değeri 0,853'tü [9]. Farklar sırasıyla −0,040 ve 0,097'ydi. Bu çalışmanın Messidor-2 beş dereceli QWK'si eşiksiz 0,700 ve eşikli 0,740'tı; Chilukoti ve arkadaşlarının Messidor QWK'si 0,944'tü [6]. Görev ve ölçüt farkları Tablo 1'de gösterilmiştir.

### 4.3. Eşik Optimizasyonu ve Ölçütler Arasındaki İlişki

Beş modelli TTA topluluğunda eşik uygulaması iç test QWK'sini 0,021 ve Messidor-2 QWK'sini 0,040 artırdı; APTOS QWK'sini 0,013 azalttı. Aynı işlem iç test makro-F1'ini 0,126 ve doğruluğu 0,110; Messidor-2 makro-F1'ini 0,067 ve doğruluğu 0,052 azalttı. Eşikler olasılıkları değiştirmediğinden AUC değerleri değişmedi.

### 4.4. Çalışmanın Sınırlamaları

Eğitim etiketleri çoklu uzman uzlaşısıyla yeniden derecelendirilmedi; literatürde bireysel retina uzmanları için 0,82–0,91 kappa aralığı bildirilmiştir [13]. İç test bölümünde 3.365 artırılmış görüntü bulunmasına karşın yeniden oluşturulan bölümde hasta örtüşmesi sıfırdı. APTOS ham ve uyumlu QWK değerleri arasındaki fark 1,0111'di. Uyumlu APTOS'taki 370 hafif görüntünün hiçbiri hafif tahmin edilmedi; 219'u orta, 83'ü şiddetli olarak sınıflandı. Eşikler yalnız doğrulama QWK'sine göre öğrenildi. Nicel lezyon yerelleştirme doğrulaması ve bağımsız görüntü kalitesi sınıflandırması yapılmadı; DeepDRiD'de görüntü kalitesi ayrı alt görev olarak ele alınmıştır [12]. Bootstrap birimi dosya adından çıkarılan hasta kimliğine bağlıydı. Sonuçlar retrospektif veri kümelerine dayanıyordu ve prospektif sevk sonucu üretilmedi [11]. Dışa aktarılan modelin eşdeğerliği tek bir rastgele tensörde sınandı; cihazlar ve uygulama sürümleri arasında uçtan uca performans değerlendirmesi yapılmadı.
