"""Doğrulanmış bölümleri birleştirir, atıfları yeniden numaralar, HTML ve PDF üretir."""
import re, subprocess, sys
from pathlib import Path
import markdown

K = Path(__file__).parent
B = K / "bolumler"
govde = (B / "00_baslik.md").read_text(encoding="utf-8")
for n in range(1, 9):
    govde += "\n\n" + (B / f"{n:02d}_yeni.md").read_text(encoding="utf-8").strip() + "\n"

# Eski kaynakça girdileri
eski = {}
for m in re.finditer(r"(?m)^\[(\d+)\]\s+(.+)$", (B / "09_orijinal.md").read_text(encoding="utf-8")):
    eski[int(m.group(1))] = m.group(2).strip()

def genislet(s):
    out = []
    for p in s.split(","):
        p = p.strip()
        if re.match(r"^\d+[–-]\d+$", p):
            a, b = map(int, re.split(r"[–-]", p)); out += list(range(a, b + 1))
        elif p.isdigit():
            out.append(int(p))
    return out

sira = []
for m in re.finditer(r"\[(\d+(?:\s*[,–-]\s*\d+)*)\]", govde):
    for x in genislet(m.group(1)):
        if x not in sira and x in eski and x != 14:
            sira.append(x)
yeni = {e: i + 1 for i, e in enumerate(sira)}

def degistir(m):
    xs = [yeni[x] for x in genislet(m.group(1)) if x in yeni]
    return "[" + ",".join(map(str, sorted(set(xs)))) + "]" if xs else ""
govde = re.sub(r"\[(\d+(?:\s*[,–-]\s*\d+)*)\](?!\()", degistir, govde)
govde += "\n\n## Kaynaklar\n\n" + "\n\n".join(f"[{yeni[e]}] {eski[e]}" for e in sira) + "\n"
(K / "makale_dogrulanmis.md").write_text(govde, encoding="utf-8")

html_govde = markdown.markdown(govde.replace("](../sekiller/", "](sekiller/"), extensions=["tables"])
css = """body{font-family:'Times New Roman',serif;font-size:11pt;line-height:1.45;max-width:17cm;margin:auto;text-align:justify}
h1{font-size:16pt;text-align:center}h2{font-size:13pt;margin-top:1.2em}h3{font-size:11.5pt}
table{border-collapse:collapse;margin:.6em auto;font-size:9pt}th,td{border:1px solid #888;padding:3px 6px}th{background:#eee}
figure{margin:.8em 0;page-break-inside:avoid;text-align:center}img{max-width:62%;max-height:8.5cm}figcaption{font-size:9pt;font-style:italic;margin-top:.2em}
@page{size:A4;margin:2cm}"""
html_govde = re.sub(r'<p><img alt="([^"]*)" src="([^"]*)" ?/?></p>', r'<figure><img src="\2" alt="\1"><figcaption>\1</figcaption></figure>', html_govde)
html = f"<!DOCTYPE html><html lang='tr'><head><meta charset='utf-8'><style>{css}</style></head><body>{html_govde}</body></html>"
(K / "makale.html").write_text(html, encoding="utf-8")
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
subprocess.run([edge, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={K / 'makale.pdf'}", (K / "makale.html").as_uri()], check=True, timeout=120)
print("eski->yeni", yeni)
