"""Doğrulanmış bölümleri birleştirir, atıfları yeniden numaralar, HTML ve PDF üretir."""
import re, subprocess
from pathlib import Path
import markdown

K = Path(__file__).parent
B = K / "bolumler3"
ana_metin = (B / "00_baslik.md").read_text(encoding="utf-8")
for n in range(1, 7):
    ana_metin += "\n\n" + (B / f"{n:02d}_yeni.md").read_text(encoding="utf-8").strip() + "\n"

ana_metin += "\n\n" + (B / "kaynakca.md").read_text(encoding="utf-8").strip() + "\n"
ek = (B / "ek.md").read_text(encoding="utf-8").strip()
govde = ana_metin + "\n\n" + ek + "\n"
(K / "makale_v3_dogrulanmis.md").write_text(govde, encoding="utf-8")

yol = r"`?(?:retina-ai-v2|arastirma|outputs|configs|src)/[^`;)\s]*`?(?::[\d,\-–]+)?"
ana_pdf = re.sub(r"\s*\((?:\s*" + yol + r"\s*[;,]?\s*)+\)", "", ana_metin)
ana_pdf = re.sub(r"\s*\((?:[^()]*?;\s*)?" + yol + r"[^()]*\)", "", ana_pdf)
yol_ara = re.compile(r"(?:retina-ai-v2|outputs|configs|src|arastirma)/|\.(?:json|csv|py|yaml)\b")

def temizle_satir(satir):
    if satir.startswith(("|", "!", "#")) or not yol_ara.search(satir):
        return satir
    cumleler = re.split(r"(?<=[.!?])\s+(?=[A-ZÇĞİÖŞÜ0-9(])", satir)
    return " ".join(cumle for cumle in cumleler if not yol_ara.search(cumle))

ana_pdf = "\n".join(temizle_satir(satir) for satir in ana_pdf.split("\n"))
govde_pdf = ana_pdf + "\n\n" + ek
html_govde = markdown.markdown(govde_pdf.replace("](../sekiller/", "](sekiller/"), extensions=["tables"])
html_govde = re.sub(
    r'<p>(<strong>Tablo\s+\d+\.</strong>.*?)</p>\s*(<table>)',
    r'<p class="tablo-basligi">\1</p>\2',
    html_govde,
    flags=re.DOTALL,
)
css = """body{font-family:'Times New Roman',serif;font-size:11pt;line-height:1.45;max-width:17cm;margin:auto;text-align:justify}
h1{font-size:16pt;text-align:center}h2{font-size:13pt;margin-top:1.2em}h3{font-size:11.5pt}
.tablo-basligi{break-after:avoid-page;page-break-after:avoid;margin-bottom:.2em}table{border-collapse:collapse;margin:.2em auto .6em;font-size:9pt;break-inside:avoid-page;page-break-inside:avoid}th,td{border:1px solid #888;padding:3px 6px}th{background:#eee}
figure{margin:.8em 0;page-break-inside:avoid;text-align:center}img{max-width:62%;max-height:8.5cm}figcaption{font-size:9pt;font-style:italic;margin-top:.2em}
@page{size:A4;margin:2cm}"""
html_govde = re.sub(r'<p><img alt="([^"]*)" src="([^"]*)" ?/?></p>', r'<figure><img src="\2" alt="\1"><figcaption>\1</figcaption></figure>', html_govde)
html = f"<!DOCTYPE html><html lang='tr'><head><meta charset='utf-8'><style>{css}</style></head><body>{html_govde}</body></html>"
(K / "makale_v3.html").write_text(html, encoding="utf-8")
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
subprocess.run([edge, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={K / 'makale_v3.pdf'}", (K / "makale_v3.html").as_uri()], check=True, timeout=120)
print("tamam")
