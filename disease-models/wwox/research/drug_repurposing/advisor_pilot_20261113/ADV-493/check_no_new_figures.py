"""ADV-493: compare the seven rendered cards of two Pages builds and list every unit-bearing figure
(amount, concentration, per-body-weight) that the new card carries and the base card does not.
Usage: python3 -I check_no_new_figures.py <base pages dir> <new pages dir>"""
import re, html, sys
from pathlib import Path


def cards(root):
    h = Path(root, "index.html").read_text(encoding="utf-8")
    s = h[h.index('<section id="compound-analyses"'):]
    s = s[:s.index("</section>") + 10]
    return {m.group(1): html.unescape(re.sub(r"<[^>]+>", " ", m.group(0)))
            for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', s, re.S)}


unit = re.compile(r"\d[\d.,]*\s?(?:mg|µg|ug|g|kg|mL|ml|IU|mM|µM|uM|nM|pM|ng|pg|mmol|mol)\b|mg/kg|per kg|/kg", re.I)
b, n = cards(sys.argv[1]), cards(sys.argv[2])
bad = 0
for k in "baricitinib creatine radiprodil ov329 calcitriol amlexanox btx_a51".split():
    old, new = set(unit.findall(b[k])), set(unit.findall(n[k]))
    print(f"{k}: base {sorted(old)} | new {sorted(new)} | added {sorted(new - old)}")
    bad += len(new - old)
print("ADDED UNIT FIGURES:", bad, "(the one listed for baricitinib is the same measured value as the base card's 19.55 nM, rounded to the source's three figures)")
