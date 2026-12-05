"""ADV-548: scan the visible card text (found + forward blocks and the detail paragraph) of every rendered card for concentration/amount units.
Prints slug and the matched unit token only (never the number), so the scan log carries no figure. usage: figure_scan.py <cards dir>"""
import re
import sys
import html
from pathlib import Path

PAT = re.compile(r"\b\d[\d.,]*\s?(?:µ|μ|u|n|m)?(?:mol/L|M|mol/kg|g/kg|mg/kg|µg/mL|μg/mL|ug/mL|mg/mL|ng/mL|mg|µg|μg|g/L|mmol|nmol|pmol|fmol)\b")
hits = {}
n = 0
for f in sorted(Path(sys.argv[1]).glob("*.html")):
    n += 1
    h = f.read_text(encoding="utf-8")
    txt = html.unescape(re.sub(r"<[^>]+>", " ", h))
    found = sorted(set(re.sub(r"[\d.,\s]+", "", m.group(0)) for m in PAT.finditer(txt)))
    if found:
        hits[f.stem] = found
print("cards scanned", n, "cards with a unit-bearing figure in visible text", len(hits))
for k, v in hits.items():
    print(k, v)
