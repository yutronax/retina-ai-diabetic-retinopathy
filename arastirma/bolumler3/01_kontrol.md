## Kaynak Denetimi

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (≤20 kelime alıntı veya dosya:satır) |
|---:|---|---|---|---|
| 1 | B0 ve B3 ile beş sınıflı derecelendirme değerlendirildi. | Sistem kodu ve yapılandırmalar | DOĞRU | `configs/config_gpu.yaml:6,16`; `configs/config_b3_ordinal.yaml:6,16` |
| 2 | Hasta düzeyinde bölme; APTOS ve Messidor-2 dış doğrulaması yapıldı. | Sistem kodu ve sonuçlar | DOĞRU | `src/prepare_data.py:77-98`; `ensemble_sonuc_aptos.json:254-259`; `ensemble_sonuc_messidor.json:254-259` |
| 3 | Renk uyumu, çoklu tohum, TTA, topluluk ve sıralı eşikler incelendi. | Sistem kodu ve çıktılar | DOĞRU | `outputs/preprocess.json:19-21`; `src/ensemble.py:1-5,76-108,127-130` |
| 4 | QWK, makro-F1, MAE, AUC, Brier ve ECE kullanıldı. | Ölçüt kodu ve sonuçlar | DOĞRU | `src/utils.py:63-81`; `outputs/logs/metrics.json:2-7` |
| 5 | Yeniden oluşturulan bölümlerde hasta örtüşmesi sıfırdı. | Sızıntı analizi | DOĞRU | `outputs/analiz/sizinti_analizi.json:35-37` |
| 6 | B3 tohum 42/123 iç test ölçütleri verildi. | B3 test sonuçları | DOĞRU | `outputs/b3/test_b3_seed42.json:2-7`; `outputs/b3/test_b3_seed123.json:2-7` |
| 7 | Beş modelli TTA topluluğunun üç veri kümesindeki QWK değerleri verildi. | Topluluk sonuçları | DOĞRU | `ensemble_sonuc_aptos.json:318-369`; `ensemble_sonuc_messidor.json:318-369` |
| 8 | Hasta bölmesi ve renk uyumu, iç ve dış ölçümlerle raporlandı. | Sızıntı analizi, ön işleme ve sonuçlar | DOĞRU | `sizinti_analizi.json:24-37`; `preprocess.json:19-21`; `ensemble_sonuc_aptos.json:327-339` |

Atıf denetimi: Bu bölümde numaralı literatür atfı bulunmadığından numara–kaynak eşlemesi gerekmemiştir.

Toplam: 8 cümle; 8 DOĞRU, 0 YANLIŞ, 0 DESTEKSİZ.
