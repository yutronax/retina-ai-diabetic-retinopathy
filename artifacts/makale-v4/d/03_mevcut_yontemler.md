# Görev: makale v4 bölüm denetimi + düzeltme

WEB_TARAMA: artifacts/makale-v4/tarama-formul.md
REFERANS: YOK - makale denetimi; kanıt kaynakları arastirma/kaynaklar ve retina-ai-v2/outputs

Bölüm dosyası: `arastirma/bolumler4/03_mevcut_yontemler.md`. Kaynakça: `arastirma/bolumler4/kaynakca.md` (numara→kaynak eşlemesi künyedeki yazar/başlığı `arastirma/kaynaklar/*_meta.json` ile eşleştirerek; metinler `refK.txt`/`eK.txt`; ref2, e4, e5, e8 yalnız özet).
Bizim sonuçlar: `retina-ai-v2/outputs/` (logs/metrics.json, logs/per_class.csv, seeds/, external/, analiz/sizinti_analizi.json, b3/, ensemble/ensemble_sonuc_aptos.json, ensemble/ensemble_sonuc_messidor.json, ensemble/messidor_dagilim.txt); kod `retina-ai-v2/src/`, `retina-ai-v2/configs/`.

1. Her olgusal cümleyi, sayıyı ve formülü kontrol et (atıf → kaynak metni; bizim sistem/sonuç → kod veya metrik dosyası; formül → koddaki tanım).
2. Rapor yaz: `arastirma/bolumler4/denetim/03_mevcut_yontemler_kontrol.md` — | # | Cümle/formül (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ) | Kanıt (≤20 kelime alıntı veya dosya:satır) |.
3. Bölüm dosyasını YERİNDE düzelt: YANLIŞ olanı düzelt, DESTEKSİZ olanı çıkar; değerlendirme sıfatı/yorum ("başarılı", "önemli", "böylece ... görülür" türü çıkarım) varsa olgusal ifadeye çevir. Başlıklar, tablo/şekil/formül numaraları, isimlendirme (B0-T42, B3×2, DR yok/Hafif/Orta/Şiddetli/Proliferatif) aynı kalır. Kalan İngilizce terimleri ("checkpoint" → "model kontrol noktası") Türkçeleştir.
4. Rapor sayısı satırı ("Toplam: ...") bölüm dosyasına YAZILMAZ; yalnız rapor dosyasına.
Başka dosyaya dokunma.
