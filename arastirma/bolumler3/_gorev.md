# Görev: makale bölümü kaynak denetimi + yorumsuz yeniden yazım

WEB_TARAMA: yok (ağ yok)
REFERANS: arastirma/kaynaklar/, retina-ai-v2/outputs/

Çalışma kökü: Medikal deposu. Bölüm: `arastirma/bolumler3/{N}_orijinal.md`. Makalenin kaynakça listesi: `arastirma/bolumler3/kaynakca.md` (numaralar bu listeye göre). Numara→kaynak dosyası eşlemesini künyedeki yazar/başlığı `arastirma/kaynaklar/*_meta.json` künyeleriyle eşleştirerek bul (refK.txt / eK.txt metinleri). Dosya yolları makalenin Ek A tablosunda: `arastirma/bolumler3/ek.md`. ref2, e4, e5, e8 yalnız özet; e9/e10 arXiv özeti; ref7 metni yok.

Bizim sonuçlar (tek doğruluk kaynağı): `retina-ai-v2/outputs/` altındaki logs/metrics.json, logs/per_class.csv, seeds/*, external/*, analiz/sizinti_analizi.json, ensemble/ensemble_sonuc_aptos.json, ensemble/ensemble_sonuc_messidor.json, ensemble/messidor_dagilim.txt, b3/*; kod `retina-ai-v2/src/`, `retina-ai-v2/configs/`.

Yapılacaklar:
1. Bölümdeki HER olgusal cümleyi kontrol et (atıflı cümle → ilgili kaynak metni; bizim sistem/sonuç → kod veya metrik dosyası). Atıf numarasının doğru kaynağı gösterdiğini de kontrol et.
2. Rapor: `arastirma/bolumler3/{N}_kontrol.md` — | # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (≤20 kelime alıntı veya dosya:satır) |.
3. Yeniden yaz: `arastirma/bolumler3/{N}_yeni.md` — aynı başlık ve alt başlıklar, aynı atıf numaraları, tablo/şekil numaraları ve formül numaraları. Ana metne dosya yolu veya kod adı ekleme. YANLIŞ olanı düzelt, DESTEKSİZ/KAYNAK YOK olanı çıkar; yazar yorumu, değerlendirme sıfatı ("önemli", "umut verici", "başarılı") ekleme. Tablolar ve şekil satırları korunur (sayılar doğrulanmış olmalı).
4. Başka dosyaya dokunma. Son satır: kaç cümle, kaç DOĞRU/YANLIŞ/DESTEKSİZ.
