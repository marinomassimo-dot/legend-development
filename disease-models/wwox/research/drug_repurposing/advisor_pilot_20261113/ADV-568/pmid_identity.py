"""ADV-568: for every changed card, the set of PMIDs and DOIs printed in the card is identical in base and new.
usage: pmid_identity.py <base_pages> <new_pages>"""
import html
import re
import sys
from pathlib import Path


def cards(root):
    h = Path(root, "index.html").read_text(encoding="utf-8")
    s = h.index('<section id="compound-analyses"')
    sec = h[s:h.index("</section>", s)]
    return {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', sec, re.S)}


def ids(c):
    t = html.unescape(re.sub(r"<[^>]+>", " ", c))
    return sorted(set(re.findall(r"PMID[:\s]*(\d{6,9})", t)) | set(re.findall(r"10\.\d{4,9}/[^\s,;)]+", t)))


b = cards(sys.argv[1])
n = cards(sys.argv[2])
chg = [k for k in b if b[k] != n[k]]
bad = [k for k in chg if ids(b[k]) != ids(n[k])]
print("changed cards compared:", len(chg))
print("changed cards whose PMID/DOI set differs:", bad)
print("total PMIDs/DOIs across changed cards, base and new:", sum(len(ids(b[k])) for k in chg), sum(len(ids(n[k])) for k in chg))
