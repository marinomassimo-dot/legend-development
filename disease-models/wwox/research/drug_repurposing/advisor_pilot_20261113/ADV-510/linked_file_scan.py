"""ADV-510: which repository files do the Compound Analyses cards link to, and how many of them print an
amount with a unit (counts only; no value is printed).
usage: python3 -I linked_file_scan.py <pages-out dir> <repo root>"""
import re, sys
from pathlib import Path

pkg, repo = sys.argv[1], sys.argv[2]
h = Path(pkg, "index.html").read_text(encoding="utf-8")
s = h.index('<section id="compound-analyses"')
e = h.index("</section>", s)
sec = h[s:e]
cards = {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', sec, re.S)}
base = "https://github.com/marinomassimo-dot/legend-development/blob/main/"
amt = re.compile(r'\d[\d.,]*\s?(ng|µg|ug|mg|µM|uM|nM|pM|pg|µmol|nmol|pmol|mmol|mM)\b(/\w+)?', re.I)
files = {}
ext = set()
for cid, c in cards.items():
    for href in re.findall(r'href="([^"]+)"', c):
        if href.startswith(base):
            files.setdefault(href[len(base):], set()).add(cid)
        elif href.startswith("http"):
            ext.add(href)
carry = {}
missing = []
for f, ids in files.items():
    p = Path(repo, f)
    if not p.exists():
        missing.append(f)
        continue
    t = p.read_text(encoding="utf-8", errors="replace")
    n = len(amt.findall(t))
    if n:
        carry[f] = (n, sorted(ids))
print("cards", len(cards), "| distinct repo-file links", len(files), "| missing locally", len(missing), "| external hrefs in cards", len(ext))
print("linked files with >=1 amount-with-unit match:", len(carry), "| cards linking at least one such file:", len({i for v in carry.values() for i in v[1]}))
pre = "disease-models/wwox/research/drug_repurposing/continuous_compounds/"
for f in ("fenfluramine/decision.md", "fenfluramine/README.md", "pridopidine/README.md",
          "l_ergothioneine/plasma_and_development_20261126.md", "diranersen/README.md"):
    k = pre + f
    print(f, "| matches:", carry.get(k, (0, []))[0], "| linked from", sorted(files.get(k, [])))
