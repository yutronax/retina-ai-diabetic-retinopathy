"""Doğrulanmış bölümleri birleştirir, atıfları yeniden numaralar, HTML ve PDF üretir."""
import re, subprocess, sys
from pathlib import Path
import markdown

K = Path(__file__).parent
B = K / "bolumler2"
govde = (B / "00_baslik.md").read_text(encoding="utf-8")
for n in range(1, 9):  # 01..08 bölümler
    govde += "\n\n" + (B / f"{n:02d}_yeni.md").read_text(encoding="utf-8").strip() + "\n"

govde += "\n\n" + (B / "kaynakca.md").read_text(encoding="utf-8").strip() + "\n"
(K / "makale_v2_dogrulanmis.md").write_text(govde, encoding="utf-8")

# PDF için: dosya yolu dipnotlarını metinden çıkar (md kaynakta izlenebilirlik için kalır)
yol = r"`?(?:retina-ai-v2|arastirma|outputs|configs|src)/[^`;)\s]*`?(?::[\d,\-–]+)?"
govde_pdf = re.sub(r"\s*\((?:\s*" + yol + r"\s*[;,]?\s*)+\)", "", govde)
govde_pdf = re.sub(r"\s*\((?:[^()]*?;\s*)?" + yol + r"[^()]*\)", "", govde_pdf)
yol_ara = re.compile(r"(?:retina-ai-v2|outputs|configs|src|arastirma)/|\.(?:json|csv|py|yaml)\b")
def temizle_satir(l):
    if l.startswith(("|", "!", "#")) or not yol_ara.search(l):
        return l
    cumleler = re.split(r"(?<=[.!?])\s+(?=[A-ZÇĞİÖŞÜ0-9(])", l)
    return " ".join(c for c in cumleler if not yol_ara.search(c))
govde_pdf = "\n".join(temizle_satir(l) for l in govde_pdf.split("\n"))
html_govde = markdown.markdown(govde_pdf.replace("](../sekiller/", "](sekiller/"), extensions=["tables"])
css = """body{font-family:'Times New Roman',serif;font-size:11pt;line-height:1.45;max-width:17cm;margin:auto;text-align:justify}
h1{font-size:16pt;text-align:center}h2{font-size:13pt;margin-top:1.2em}h3{font-size:11.5pt}
table{border-collapse:collapse;margin:.6em auto;font-size:9pt}th,td{border:1px solid #888;padding:3px 6px}th{background:#eee}
figure{margin:.8em 0;page-break-inside:avoid;text-align:center}img{max-width:62%;max-height:8.5cm}figcaption{font-size:9pt;font-style:italic;margin-top:.2em}
@page{size:A4;margin:2cm}"""
html_govde = re.sub(r'<p><img alt="([^"]*)" src="([^"]*)" ?/?></p>', r'<figure><img src="\2" alt="\1"><figcaption>\1</figcaption></figure>', html_govde)
html = f"<!DOCTYPE html><html lang='tr'><head><meta charset='utf-8'><style>{css}</style></head><body>{html_govde}</body></html>"
(K / "makale_v2.html").write_text(html, encoding="utf-8")
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
subprocess.run([edge, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={K / 'makale_v2.pdf'}", (K / "makale_v2.html").as_uri()], check=True, timeout=120)
print("tamam")
