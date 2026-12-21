| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (≤20 kelime alıntı veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Hasta düzeyinde yeniden bölme, 2.822 ortak hastayı sıfıra indirdi. | `retina-ai-v2/outputs/analiz/sizinti_analizi.json` | DOĞRU | `test_hasta_trainde_de: 2822`; `ortusme_train_test: 0` |
| 2 | İki B3 testinde QWK, makro-F1 ve AUC değerleri. | `retina-ai-v2/outputs/b3/test_b3_seed42.json`; `retina-ai-v2/outputs/b3/test_b3_seed123.json` | DOĞRU | QWK 0,7977/0,8055; F1 0,6124/0,6055; AUC 0,9196/0,9233. |
| 3 | Beş modelli TTA topluluğunun test, APTOS ve Messidor-2 sonuçları. | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json` | DOĞRU | `topluluk+TTA`: QWK 0,8201/0,8690/0,7001; AUC 0,9315/0,9678/0,9499. |
| 4 | Öğrenilen eşiklerle QWK değerleri 0,841, 0,856 ve 0,740 oldu. | `retina-ai-v2/outputs/ensemble/ensemble_sonuc_aptos.json`; `retina-ai-v2/outputs/ensemble/ensemble_sonuc_messidor.json` | DOĞRU | `topluluk+TTA+esik`: test 0,8412; APTOS 0,8562; Messidor-2 0,7398. |

Toplam: 4 cümle; 4 DOĞRU, 0 YANLIŞ, 0 DESTEKSİZ.
