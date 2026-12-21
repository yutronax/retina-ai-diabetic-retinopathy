# 6. Sınırlamalar — kaynak denetimi

| # | Cümle (kısa) | Kaynak | Durum (DOĞRU / YANLIŞ / DESTEKSİZ / KAYNAK YOK) | Kanıt (≤20 kelime alıntı veya dosya:satır) |
|---:|---|---|---|---|
| 1 | Etiketler yeniden uzlaşıyla derecelendirilmedi; 193 uyuşmazlık ve 0,82–0,91 QWK bildirildi. | [14]; `e5.txt`; yerel veri hazırlama akışı | DOĞRU | `e5.txt:1`: “193 discrepancies”; “ranged from 0.82 to 0.91” |
| 2 | Testte artırılmış görüntüler bulunur; yeni bölmede hasta örtüşmesi yoktur. | `sizinti_analizi.json` | DOĞRU | `sizinti_analizi.json:16-20,35-37` |
| 3 | Ham ve uyumlu APTOS “QWK farkı” −0,1745 ile 0,8367'dir. | `metrics_ham.json`; `metrics_uyumlu.json` | YANLIŞ | Değerler `:2` satırlarında; fark 1,0111'dir, verilenler fark değil iki QWK değeridir. |
| 4 | Mild hiç tahmin edilmedi; 370 örneğin 219'u Moderate, 83'ü Severe oldu. | `metrics_uyumlu.json` | DOĞRU | `metrics_uyumlu.json:16-22` |
| 5 | Eşikler doğrulama QWK'siyle seçildi; test makro-F1 ve doğruluk düştü. | `ensemble.py`; `ensemble_sonuc_aptos.json` | DOĞRU | `ensemble.py:76-84,107`; `ensemble_sonuc_aptos.json:248-252,278-282` |
| 6 | Grad-CAM var; nicel yerelleştirme doğrulaması ve bağımsız kalite sınıflandırıcısı yok. | `gradcam.py`; `model.py` | DOĞRU | `gradcam.py:23-49`; `model.py:5-34` yalnız sınıf çıkışlı modeller kurar. |
| 7 | Bootstrap hasta kimliği çıkarımına, başarısızsa dosya gövdesine dayanır. | `evaluate.py` | DOĞRU | `evaluate.py:114-116` |
| 8 | Sonuçlar retrospektiftir; [12] gerçek zamanlı, çok merkezli prospektif tasarımdır. | [12]; `e8_meta.json`; deney çıktıları | DOĞRU | `e8_meta.json:1`: “prospective interventional cohort study”; “nine primary care sites” |
| 9 | ONNX eşdeğerliği tek rastgele tensörde sınandı; çapraz platform uçtan uca çalışma yoktur. | `export_onnx.py` | DOĞRU | `export_onnx.py:23-30` |

Toplam: 9 cümle; DOĞRU: 8; YANLIŞ: 1; DESTEKSİZ: 0; KAYNAK YOK: 0.
