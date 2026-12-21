import re
import subprocess
from pathlib import Path

import fitz
import markdown
from latex2mathml.converter import convert

K = Path(__file__).parent
B = K / "bolumler4"
DOSYALAR = ["00_baslik.md", "01_ozet.md", "02_giris.md", "03_mevcut_yontemler.md", "04_eksiklikler.md", "05_onerilen_sistem.md", "06_deneyler.md", "07_sinirlamalar.md", "08_sonuc.md", "kaynakca.md"]
ana_metin = "\n\n".join((B / ad).read_text(encoding="utf-8-sig").strip() for ad in DOSYALAR) + "\n"
ek = (B / "ek.md").read_text(encoding="utf-8-sig").strip()
govde = ana_metin + "\n\n" + ek + "\n"
(K / "makale_v4.md").write_text(govde, encoding="utf-8")

yol = r"`?(?:retina-ai-v2|arastirma|outputs|configs|src)/[^`;)\s]*`?(?::[\d,\-–]+)?"
ana_pdf = re.sub(r"\s*\((?:\s*" + yol + r"\s*[;,]?\s*)+\)", "", ana_metin)
ana_pdf = re.sub(r"\s*\((?:[^()]*?;\s*)?" + yol + r"[^()]*\)", "", ana_pdf)
yol_ara = re.compile(r"(?:retina-ai-v2|outputs|configs|src|arastirma)/|\.(?:json|csv|py|yaml)\b")

def temizle_satir(satir):
    if satir.startswith(("|", "!", "#")) or not yol_ara.search(satir):
        return satir
    cumleler = re.split(r"(?<=[.!?])\s+(?=[A-ZÇĞİÖŞÜ0-9(])", satir)
    return " ".join(cumle for cumle in cumleler if not yol_ara.search(cumle))

ana_pdf = "\n".join(temizle_satir(satir) for satir in ana_pdf.splitlines())
govde_pdf = ana_pdf + "\n\n" + ek
formul_no = 0

def blok_formul(eslesme):
    global formul_no
    formul_no += 1
    mathml = convert(eslesme.group(1).strip(), display="block")
    return f'<div class="formula"><span class="math">{mathml}</span><span class="formula-no">({formul_no})</span></div>'

bloklar = {}
def blok_sakla(eslesme):
    anahtar = f"FORMULBLOK{len(bloklar)}X"
    bloklar[anahtar] = blok_formul(eslesme)
    return anahtar

metin = re.sub(r"\$\$(.*?)\$\$", blok_sakla, govde_pdf, flags=re.DOTALL)
satirlar = {}
def satir_formul(eslesme):
    anahtar = f"FORMULSATIR{len(satirlar)}X"
    satirlar[anahtar] = convert(eslesme.group(1).strip(), display="inline")
    return anahtar

metin = re.sub(r"(?<!\$)\$([^$\n]+?)\$(?!\$)", satir_formul, metin)
html_govde = markdown.markdown(metin.replace("](../sekiller/", "](sekiller/"), extensions=["tables"])
for anahtar, deger in {**bloklar, **satirlar}.items():
    html_govde = html_govde.replace(f"<p>{anahtar}</p>", deger).replace(anahtar, deger)
html_govde = re.sub(r'<p>(<strong>Tablo\s+\d+\.</strong>.*?)</p>\s*(<table>)', r'<div class="table-wrap"><p class="tablo-basligi">\1</p>\2', html_govde, flags=re.DOTALL)
html_govde = html_govde.replace("</table>", "</table></div>")
html_govde = re.sub(r'<p><img alt="([^"]*)" src="([^"]*)" ?/?></p>', r'<figure><img src="\2" alt="\1"><figcaption>\1</figcaption></figure>', html_govde)
css = """body{font-family:'Times New Roman',serif;font-size:10.5pt;line-height:1.38;max-width:17cm;margin:auto;text-align:justify}h1{font-size:16pt;text-align:center}h2{font-size:13pt;margin-top:1.1em}h3{font-size:11.5pt}.table-wrap{break-inside:avoid-page;page-break-inside:avoid}.tablo-basligi{margin-bottom:.2em}table{border-collapse:collapse;margin:.2em auto .6em;font-size:8.3pt;max-width:100%}th,td{border:1px solid #888;padding:2px 4px}th{background:#eee}figure{margin:.8em 0;page-break-inside:avoid;text-align:center}img{max-width:62%;max-height:8cm}figcaption{font-size:9pt;font-style:italic;margin-top:.2em}.formula{position:relative;text-align:center;margin:.7em 0;min-height:1.5em}.formula-no{position:absolute;right:0;top:50%;transform:translateY(-50%)}math{font-size:1em}@page{size:A4;margin:2cm}"""
html = f"<!DOCTYPE html><html lang='tr'><head><meta charset='utf-8'><style>{css}</style></head><body>{html_govde}</body></html>"
(K / "makale_v4.html").write_text(html, encoding="utf-8")
edge = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
subprocess.run([str(edge), "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={K / 'makale_v4.pdf'}", (K / "makale_v4.html").as_uri()], check=True, timeout=120)
pdf = fitz.open(K / "makale_v4.pdf")
pdf_metin = "".join(sayfa.get_text() for sayfa in pdf)
if "$" in pdf_metin or r"\frac" in pdf_metin:
    raise RuntimeError("PDF içinde ham LaTeX bulundu")
print(f"PDF sayfa sayısı: {len(pdf)}")
