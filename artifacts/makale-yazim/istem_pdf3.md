# Görev: makale v3 PDF betiği

WEB_TARAMA: artifacts/makale-yazim/tarama-pdf.md
REFERANS: YOK - mevcut arastirma/pdf_olustur2.py temel alınacak, dış kod gerekmiyor

`arastirma/pdf_olustur2.py`'yi temel alıp `arastirma/pdf_olustur3.py` yaz:
- Girdi: `arastirma/bolumler3/00_baslik.md`, `01_yeni.md`..`06_yeni.md`, ardından `kaynakca.md`, ardından `ek.md`.
- Çıktı: `arastirma/makale_v3_dogrulanmis.md`, `makale_v3.html`, `makale_v3.pdf` (Edge headless, pdf_olustur2 ile aynı yöntem).
- Ana metinde (Ek A'dan önce) pdf_olustur2'deki dosya yolu temizliği uygulanır; Ek A bölümü ve tablosu DOKUNULMADAN kalır (yollar Ek'te görünmeli).
- `**Tablo N.** ...` başlık paragrafı tablonun hemen üstünde kalsın (CSS: başlık paragrafından sonra sayfa kesilmesin, tablo bölünmesin).
- Şekil yolları `../sekiller/` → `sekiller/`; figcaption mevcut gibi.
- Betiği yaz, sonra çalıştır (`C:/Users/kuyus/venvs/retina/Scripts/python -I arastirma/pdf_olustur3.py`). Edge sandbox'ta çalışmazsa yalnız `py_compile` ile doğrula ve bunu yaz.
Başka dosyaya dokunma.
