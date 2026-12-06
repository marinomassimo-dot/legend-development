"""ADV-568: count molar/mass unit-bearing figures OUTSIDE the Compound Analyses section of a Pages build (index.html rest, other text files,
report PDFs through pdftotext). Reports kinds and counts per file; every digit in a printed context is masked.
usage: package_molar_scan.py <pages dir>"""
import html
import re
import subprocess
import sys
from pathlib import Path

UNIT = re.compile(r"\b\d[\d.,]*\s?(?:[–-]\s?\d[\d.,]*\s?)?(?:µ|μ|u|n|m|p)?(?:mol/L|M|mol/kg|g/kg|mg/kg|µg/mL|μg/mL|ug/mL|mg/mL|ng/mL|mg|µg|μg|g/L|mmol|nmol|pmol|fmol)\b")
WORDS = re.compile(r"\b\d[\d.,]*\s?(?:micro|nano|milli|pico)?(?:grams?|molar|moles?)(?:\s+per\s+(?:millilit|lit|gram|kilogram)\w*)?", re.I)
root = Path(sys.argv[1])
sec_text = ""
tot = 0
for f in sorted(root.rglob("*")):
    if not f.is_file():
        continue
    if f.suffix == ".pdf":
        txt = subprocess.run(["pdftotext", "-q", str(f), "-"], capture_output=True, text=True).stdout
    elif f.suffix in (".html", ".md", ".json", ".txt", ".tsv", ".js", ".css"):
        txt = f.read_text(encoding="utf-8", errors="replace")
        if f.name == "index.html":
            s = txt.index('<section id="compound-analyses"')
            e = txt.index("</section>", s) + len("</section>")
            txt = txt[:s] + " " + txt[e:]
        if f.suffix in (".html", ".json"):
            txt = html.unescape(re.sub(r"<[^>]+>", " ", txt))
    else:
        continue
    txt = re.sub(r"\s+", " ", txt)
    hits = [m for m in list(UNIT.finditer(txt)) + list(WORDS.finditer(txt))]
    if hits:
        tot += len(hits)
        print(f"{f.relative_to(root)}: {len(hits)} unit-bearing figure(s)")
        for m in hits[:6]:
            ctx = txt[max(0, m.start() - 70): m.end() + 40]
            print("    ", re.sub(r"\d", "#", ctx))
print("TOTAL figures outside the section:", tot)
