#!/usr/bin/env python3
"""ADV-520: count the parked/defer trial-priority wording on a built page, by the regex each earlier count could have used.

Usage: count_page.py <built Pages dir>
"""
import sys, re, html
from pathlib import Path

h = Path(sys.argv[1], "index.html").read_text(encoding="utf-8")
s = h[h.index('<section id="compound-analyses"'):]
s = s[:s.index("</section>")]
cards = {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', s, re.S)}
plain = lambda v: html.unescape(re.sub(r"<[^>]+>", " ", v))
full = {k: plain(v) for k, v in cards.items()}
# the same, but only what is visible without opening "Evidence and scientific detail"
vis = {k: plain(re.sub(r"<details>.*?</details>", "", v, flags=re.S)) for k, v in cards.items()}
print("cards", len(cards))
pats = [("WWOX trial priority", 0), ("trial priority", re.I), ("defer pediatric", 0), ("Defer pediatric", 0), ("defer pediatric", re.I),
        ("Parked for", 0), ("Park for", 0), ("Park pediatric", 0), ("Deferred for", 0), ("park", re.I), ("defer", re.I)]
print("pattern | flags | cards (full card text) | occurrences | cards (visible part only)")
for p, fl in pats:
    c_full = sum(1 for v in full.values() if re.search(p, v, fl))
    occ = sum(len(re.findall(p, v, fl)) for v in full.values())
    c_vis = sum(1 for v in vis.values() if re.search(p, v, fl))
    print(f"{p!r} | {'I' if fl else 'cs'} | {c_full} | {occ} | {c_vis}")
