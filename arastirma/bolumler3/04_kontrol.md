# Bölüm 3 kaynak denetimi

Bölümde numaralı dış kaynak atfı yoktur; bu nedenle kaynakça numarası eşlemesi gerekmemiştir. Düzyazı cümlelerinin yanı sıra tablolardaki her veri satırı ayrı olgusal birim olarak denetlenmiştir.

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (≤20 kelime alıntı veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Hazır testte 3.374 hastanın 2.822’si eğitimde; 4.971 görüntünün 3.365’i artırılmış kopyadır. | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:16–22` |
| 2 | Yeni bölmelerde bütün hasta kesişimleri sıfırdır. | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:35–37` |
| 3 | Tablo 3 — Hazır eğitim: 24.847 görüntü, 7.362 hasta, 18.081 artırılmış görüntü. | Sızıntı analizi | YANLIŞ | Doğrusu 34.792, 10.314 ve 23.620’dir; `sizinti_analizi.json:4–7`. |
| 4 | Tablo 3 — Hazır doğrulama: 9.940 görüntü, 5.334 hasta, 6.766 kopya, eğitimle 4.309 ortak hasta. | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:10–14,23` |
| 5 | Tablo 3 — Hazır test: 4.971 görüntü, 3.374 hasta, 3.365 kopya, eğitimle 2.822 ortak hasta. | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:16–22` |
| 6 | Tablo 3 — Yeni eğitim: 24.855 görüntü, 7.367 hasta. | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:25–33` |
| 7 | Tablo 3 — Yeni doğrulama: 4.969 görüntü, 1.472 hasta, eğitimle ortak hasta yok. | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:25–36` |
| 8 | Tablo 3 — Yeni test: 4.968 görüntü, 1.475 hasta, eğitimle ortak hasta yok. | Sızıntı analizi | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:25–35` |
| 9 | B0/42 QWK 0,777; GA 0,745–0,806; makro-F1 0,603; GA 0,572–0,633; AUC 0,908; GA 0,890–0,924’tür. | İç test ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/metrics.json:2–3,7–22` |
| 10 | Derece-MAE 0,563, Brier 0,534 ve ECE 0,066’dır. | İç test ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/metrics.json:4–6` |
| 11 | Sınıf ölçütleri Tablo 4’te; ilgili grafikler Şekil 1–3’tedir. | Sınıf ölçütleri ve şekiller | DOĞRU | `per_class.csv:1–6`; `arastirma/sekiller/confusion_matrix.png`, `roc_referable.png`, `reliability.png` |
| 12 | Tablo 4 — Yok sınıfı ölçütleri ve destek 1.000’dir. | Sınıf ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/per_class.csv:2` |
| 13 | Tablo 4 — Hafif sınıfı ölçütleri ve destek 971’dir. | Sınıf ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/per_class.csv:3` |
| 14 | Tablo 4 — Orta sınıfı ölçütleri ve destek 1.000’dir. | Sınıf ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/per_class.csv:4` |
| 15 | Tablo 4 — Şiddetli sınıfı ölçütleri ve destek 999’dur. | Sınıf ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/per_class.csv:5` |
| 16 | Tablo 4 — Proliferatif sınıfı ölçütleri ve destek 998’dir. | Sınıf ölçütleri | DOĞRU | `retina-ai-v2/outputs/logs/per_class.csv:6` |
| 17 | Ham ve renk uyumlu APTOS sonuçları Tablo 5’te karşılaştırılmıştır. | APTOS dış değerlendirme | DOĞRU | `metrics_ham.json:2–7`; `metrics_uyumlu.json:2–7` |
| 18 | Renk uyumuyla QWK −0,175’ten 0,837’ye, F1 0,146’dan 0,402’ye, AUC 0,539’dan 0,958’e değişmiştir. | APTOS dış değerlendirme | DOĞRU | `metrics_ham.json:2–7`; `metrics_uyumlu.json:2–7` |
| 19 | Karşılaştırma Şekil 4’te, uyumlu APTOS matrisi Şekil 5’tedir. | Şekiller | DOĞRU | `arastirma/sekiller/aptos_uyum.png`; `arastirma/sekiller/aptos_cm.png` |
| 20 | Tablo 5 — Ham APTOS ölçütleri doğrudur. | Ham APTOS ölçütleri | DOĞRU | `retina-ai-v2/outputs/external/metrics_ham.json:2–7` |
| 21 | Tablo 5 — Uyumlu APTOS ölçütleri doğrudur. | Uyumlu APTOS ölçütleri | DOĞRU | `retina-ai-v2/outputs/external/metrics_uyumlu.json:2–7` |
| 22 | B0’ın 42, 123, 456; B3’ün 42 ve 123 tohumlu sonuçları Tablo 6’dadır. | Çoklu tohum çıktıları | DOĞRU | `logs/metrics.json`; `seeds/test_123.json`; `test_456.json`; `b3/test_b3_seed42.json`; `seed123.json` |
| 23 | B0 QWK 0,777–0,795, B3 QWK 0,798–0,805 aralığındadır. | Çoklu tohum çıktıları | DOĞRU | `metrics.json:2`; `test_456.json:2`; `test_b3_seed42.json:2`; `seed123.json:2` |
| 24 | B0 deneyleri Şekil 6’da gösterilmiştir. | Şekil | DOĞRU | `arastirma/sekiller/coklu_seed.png` |
| 25 | Tablo 6 — B0/42 iç test ve APTOS ölçütleri doğrudur. | İç test ve uyumlu APTOS | DOĞRU | `logs/metrics.json:2–7`; `external/metrics_uyumlu.json:2–7` |
| 26 | Tablo 6 — B0/123 iç test ve APTOS ölçütleri doğrudur. | Tohum 123 çıktıları | DOĞRU | `seeds/test_123.json:2–7`; `seeds/aptos_123/metrics.json:2–7` |
| 27 | Tablo 6 — B0/456 iç test ve APTOS ölçütleri doğrudur. | Tohum 456 çıktıları | DOĞRU | `seeds/test_456.json:2–7`; `seeds/aptos_456/metrics.json:2–7` |
| 28 | Tablo 6 — B3/42 iç test ölçütleri doğrudur. | B3 tohum 42 çıktısı | DOĞRU | `retina-ai-v2/outputs/b3/test_b3_seed42.json:2–7` |
| 29 | Tablo 6 — B3/123 iç test ölçütleri doğrudur. | B3 tohum 123 çıktısı | DOĞRU | `retina-ai-v2/outputs/b3/test_b3_seed123.json:2–7` |
| 30 | İç test topluluk sonuçları Tablo 7’dedir. | APTOS topluluk çıktısı | DOĞRU | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json:128–287` |
| 31 | Beş model + TTA’da eşik QWK’yi 0,820’den 0,841’e, F1’i 0,640’tan 0,514’e, doğruluğu 0,640’tan 0,530’a değiştirmiştir. | APTOS topluluk çıktısı | DOĞRU | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json:238–287` |
| 32 | Eşik, aynı varyantın AUC’sini değiştirmemiştir. | APTOS topluluk çıktısı | DOĞRU | Her iki test AUC’si 0,9315’tir; `ensemble_sonuc_aptos.json:238–287`. |
| 33 | Tablo 7 — B0×3 iç test ölçütleri doğrudur. | APTOS topluluk çıktısı | DOĞRU | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json:128–152` |
| 34 | Tablo 7 — B0×3 + eşik iç test ölçütleri doğrudur. | APTOS topluluk çıktısı | DOĞRU | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json:153–182` |
| 35 | Tablo 7 — B3×2 iç test ölçütleri doğrudur. | APTOS topluluk çıktısı | DOĞRU | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json:183–207` |
| 36 | Tablo 7 — B3×2 + eşik iç test ölçütleri doğrudur. | APTOS topluluk çıktısı | DOĞRU | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json:208–237` |
| 37 | Tablo 7 — Beş model + TTA iç test ölçütleri doğrudur. | APTOS topluluk çıktısı | DOĞRU | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json:238–262` |
| 38 | Tablo 7 — Beş model + TTA + eşik iç test ölçütleri doğrudur. | APTOS topluluk çıktısı | DOĞRU | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json:263–287` |
| 39 | APTOS ve Messidor-2 topluluk sonuçları Tablo 8’dedir. | İki topluluk çıktısı | DOĞRU | `ensemble_sonuc_aptos.json:128–287`; `ensemble_sonuc_messidor.json:128–287` |
| 40 | Beş model + TTA QWK: APTOS 0,869, Messidor-2 0,700; eşikliyken 0,856 ve 0,740’tır. | İki topluluk çıktısı | DOĞRU | `ensemble_sonuc_aptos.json:238–287`; `ensemble_sonuc_messidor.json:238–287` |
| 41 | Messidor-2 AUC 0,950’dir. | Messidor topluluk çıktısı | DOĞRU | Beş model + TTA AUC 0,9499; `ensemble_sonuc_messidor.json:238–287`. |
| 42 | Tablo 8 — B0×3 dış doğrulama ölçütleri doğrudur. | İki topluluk çıktısı | DOĞRU | Her iki dosyada `B0x3`; `ensemble_sonuc_*:128–152`. |
| 43 | Tablo 8 — B0×3 + eşik dış doğrulama ölçütleri doğrudur. | İki topluluk çıktısı | DOĞRU | Her iki dosyada `B0x3+esik`; `ensemble_sonuc_*:153–182`. |
| 44 | Tablo 8 — B3×2 dış doğrulama ölçütleri doğrudur. | İki topluluk çıktısı | DOĞRU | Her iki dosyada `B3x2`; `ensemble_sonuc_*:183–207`. |
| 45 | Tablo 8 — B3×2 + eşik dış doğrulama ölçütleri doğrudur. | İki topluluk çıktısı | DOĞRU | Her iki dosyada `B3x2+esik`; `ensemble_sonuc_*:208–237`. |
| 46 | Tablo 8 — Beş model + TTA dış doğrulama ölçütleri doğrudur. | İki topluluk çıktısı | DOĞRU | Her iki dosyada `tumu5`; `ensemble_sonuc_*:238–262`. |
| 47 | Tablo 8 — Beş model + TTA + eşik dış doğrulama ölçütleri doğrudur. | İki topluluk çıktısı | DOĞRU | Her iki dosyada `tumu5+esik`; `ensemble_sonuc_*:263–287`. |

17 cümle ve 30 tablo satırı (47 olgusal birim), 46 DOĞRU, 1 YANLIŞ, 0 DESTEKSİZ.
