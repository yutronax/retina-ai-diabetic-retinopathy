## 4. Tartışma — kaynak denetimi

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (≤20 kelime alıntı veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Hazır bölümde 2.822 ortak hasta; yeni üç örtüşme sıfır | Sistem sonucu | DOĞRU | `retina-ai-v2/outputs/analiz/sizinti_analizi.json:22,35-37` |
| 2 | APTOS renk uyumu ölçüt farkları | Sistem sonucu | DOĞRU | `retina-ai-v2/outputs/external/metrics_ham.json:2-7`; `metrics_uyumlu.json:2-7` |
| 3 | En yüksek B3/B0 QWK: 0,805/0,795; fark 0,010 | Sistem sonucu | DOĞRU | `retina-ai-v2/outputs/b3/test_b3_seed123.json:2`; `outputs/seeds/test_456.json:2` |
| 4 | Messidor-2 AUC: çalışma 0,950; Gulshan 0,990; Voets 0,853 | Sistem; [1]=ref2; [9]=e2 | DOĞRU | “0.990 ... for Messidor-2”; “0.853 ... on Messidor-2” |
| 5 | AUC farkları −0,040 ve 0,097 | Hesap: 0,950−0,990; 0,950−0,853 | DOĞRU | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json:337` |
| 6 | Messidor QWK: 0,700/0,740; Chilukoti 0,944 | Sistem; [6]=ref5 | DOĞRU | “QWK scores (0.901, 0.967 and 0.944)” |
| 7 | Görev ve ölçüt farkları Tablo 1'de | Tablo 1 | DOĞRU | `arastirma/bolumler3/02_orijinal.md:13` |
| 8 | Eşik: iç test +0,021; Messidor +0,040; APTOS −0,013 QWK | Sistem sonucu | DOĞRU | `ensemble_sonuc_aptos.json:328,335,358,365`; `ensemble_sonuc_messidor.json:335,365` |
| 9 | Eşik makro-F1 ve doğruluk düşüşleri | Sistem sonucu | DOĞRU | `ensemble_sonuc_aptos.json:329,332,359,362`; `ensemble_sonuc_messidor.json:336,339,366` |
| 10 | Eşikler olasılıkları ve AUC'yi değiştirmedi | Sistem kodu/sonucu | DOĞRU | `retina-ai-v2/src/ensemble.py:107-114`; `ensemble_sonuc_aptos.json:330,360` |
| 11 | Etiketler yeniden derecelendirilmedi; uzman QWK 0,82–0,91 | Sistem; [13]=e5 | YANLIŞ | Kaynak “kappa ... 0.82 to 0.91” der; QWK olduğunu belirtmez. |
| 12 | Artırılmış test görüntüleri özgünlerle ilişki olasılığını korudu | Sistem sonucu | DESTEKSİZ | `sizinti_analizi.json:19,35-37` kopya ve ayrıklığı verir; “ilişki olasılığı”nı ölçmez. |
| 13 | APTOS ham–uyumlu QWK farkı 1,0111 | Sistem sonucu | DOĞRU | `metrics_ham.json:2`; `metrics_uyumlu.json:2` |
| 14 | 370 hafif görüntüden 0 hafif, 219 orta, 83 şiddetli | Sistem sonucu | DOĞRU | `retina-ai-v2/outputs/external/metrics_uyumlu.json:16-21` |
| 15 | Eşikler yalnız doğrulama QWK'sine göre öğrenildi | Sistem kodu | DOĞRU | `retina-ai-v2/src/ensemble.py:76-87,107` |
| 16 | Lezyon/kalite doğrulaması yok; DeepDRiD kaliteyi ayrı görev yaptı | Sistem; [12]=ref6 | DOĞRU | “Sub-challenge 2: image quality estimation” |
| 17 | Bootstrap, dosya adından çıkarılan hasta kimliğine bağlıydı | Sistem kodu | DOĞRU | `retina-ai-v2/src/evaluate.py:114-116`; `src/prepare_data.py:52-53` |
| 18 | Retrospektif veri; prospektif sevk sonucu yok | Sistem; [11]=e8 | DOĞRU | [11]: “prospective interventional cohort study”; `configs/config_gpu.yaml:1-12` |
| 19 | Dışa aktarma tek rastgele tensörde sınandı; uçtan uca cihaz testi yok | Sistem kodu | DOĞRU | `retina-ai-v2/src/export_onnx.py:21-30` |

Toplam: 19 cümle; 17 DOĞRU, 1 YANLIŞ, 1 DESTEKSİZ, 0 KAYNAK YOK.
