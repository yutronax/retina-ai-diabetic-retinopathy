# Görev: makale bölümü kaynak denetimi + yorumsuz yeniden yazım

Çalışma kökü: Medikal deposu. Okuyacağın bölüm: `arastirma/bolumler/{N}_orijinal.md`.

Kaynaklar (indirilmiş metinler): `arastirma/kaynaklar/refK.txt` (K = kaynak numarası; refK_meta.json künye). Kaynakça: `arastirma/bolumler/09_orijinal.md`.
- ref2 (Gulshan, JAMA) yalnız özet; ref7 (APTOS Kaggle sayfası) indirilemedi; ref14 gerçek bir kaynak değil (Gemini rapor özeti).

Bizim sonuçlarımız (tek doğru kaynak, sayıları buradan al):
- Test seed 42: `retina-ai-v2/outputs/logs/metrics.json`, `per_class.csv`
- Test seed 123/456: `retina-ai-v2/outputs/seeds/test_123.json`, `test_456.json`
- APTOS seed 42: `retina-ai-v2/outputs/external/metrics_uyumlu.json`, `metrics_ham.json`; seed 123/456: `retina-ai-v2/outputs/seeds/aptos_*/metrics.json`
- Kod: `retina-ai-v2/src/`, `retina-ai-v2/configs/config_gpu.yaml`, bölme: `retina-ai-v2/configs/split_manifest.csv`

Yapılacaklar:
1. Bölümdeki HER olgusal cümleyi (sayı, atıf, yöntem iddiası) kontrol et: atıflı cümle için ilgili refK metninde destek ara; bizim sistem/sonuç cümlesi için kodda/metrik dosyasında doğrula.
2. Rapor yaz: `arastirma/bolumler/{N}_kontrol.md` — tablo: | # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (kaynaktan kısa alıntı ≤20 kelime veya dosya:satır) |.
3. Yeniden yaz: `arastirma/bolumler/{N}_yeni.md` — aynı başlık, Türkçe akademik dil. Kurallar:
   - Yalnız DOĞRU cümlelerin içeriğini kullan. YANLIŞ olanı kaynağa göre düzelt; DESTEKSİZ/KAYNAK YOK olanı çıkar.
   - Yazarın kişisel yorumu, öngörüsü, abartı veya "önemlidir/kritiktir" türü değerlendirme ekleme. Yalnız kaynakta veya ölçümde olan bilgi.
   - Yeni kaynak uydurma. [14] atfını kullanma.
   - Sayıları metrik dosyalarındaki değerlerden 3 ondalıkla (Türkçe virgül) yaz.
   - Bölümde tablo varsa koru ve sayıları doğrula.
4. Başka dosyaya dokunma. Sonunda tek satır özet: kaç cümle, kaç DOĞRU/YANLIŞ/DESTEKSİZ.
