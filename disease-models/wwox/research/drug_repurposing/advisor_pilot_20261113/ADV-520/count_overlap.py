#!/usr/bin/env python3
"""ADV-520: overlap of the 58 / 60 / 42 counts on a built page. Usage: count_overlap.py <built Pages dir>"""
import sys, re, html
from pathlib import Path

h = Path(sys.argv[1], "index.html").read_text(encoding="utf-8")
s = h[h.index('<section id="compound-analyses"'):]
s = s[:s.index("</section>")]
plain = lambda v: html.unescape(re.sub(r"<[^>]+>", " ", v))
cards = {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', s, re.S)}
full = {k: plain(v) for k, v in cards.items()}
vis = {k: plain(re.sub(r"<details>.*?</details>", "", v, flags=re.S)) for k, v in cards.items()}
A = {k for k, v in full.items() if "WWOX trial priority" in v}
B = {k for k, v in full.items() if "defer pediatric" in v}
C = {k for k, v in vis.items() if re.search("(?i)defer pediatric", v)}
D = {k for k, v in full.items() if re.search("(?i)defer pediatric", v)}
print("A 'WWOX trial priority' (cs, full card text):", len(A))
print("B 'defer pediatric' (cs, full card text):", len(B))
print("C 'defer pediatric' (case-insensitive, visible part only, ADV-512 method):", len(C))
print("D 'defer pediatric' (case-insensitive, full card text):", len(D))
print("A and B:", len(A & B), "| A not B:", len(A - B), "| B not A:", len(B - A))
print("C inside B:", len(C & B), "| C not in B (opening 'Defer pediatric' in capital):", len(C - B), "| B not in C (only in the collapsed part):", len(B - C))
print("D minus B (capital 'Defer pediatric' only):", len(D - B))
