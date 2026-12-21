# Görev: çoklu tohum grafiğini makaledeki isimlerle yeniden çiz

WEB_TARAMA: artifacts/makale-v4/tarama-formul.md
REFERANS: YOK - matplotlib ile yerel grafik; veriler retina-ai-v2/outputs

`arastirma/sekil_ciz.py` yaz ve çalıştır (`C:/Users/kuyus/venvs/retina/Scripts/python -I arastirma/sekil_ciz.py`). `arastirma/sekiller/coklu_seed.png` dosyasının üzerine yazar:
- İki panel: "İç test (n=4.968)" ve "APTOS 2019 (n=3.662)"; ölçütler x ekseninde: "QWK", "Makro-F1", "Sevk AUC".
- Çubuk serileri ve lejant etiketleri: "B0-T42", "B0-T123", "B0-T456" (seed yerine).
- Veriler: iç test `retina-ai-v2/outputs/logs/metrics.json` (T42), `retina-ai-v2/outputs/seeds/test_123.json`, `test_456.json`; APTOS `retina-ai-v2/outputs/external/metrics_uyumlu.json` (T42), `retina-ai-v2/outputs/seeds/aptos_123/metrics.json`, `aptos_456/metrics.json`. Anahtarlar: qwk, macro_f1, referable_roc_auc.
- y ekseni "Değer", 0–1, dpi 160, boyut 10×4 inç, Türkçe karakterler doğru görünsün.
Başka dosyaya dokunma.
