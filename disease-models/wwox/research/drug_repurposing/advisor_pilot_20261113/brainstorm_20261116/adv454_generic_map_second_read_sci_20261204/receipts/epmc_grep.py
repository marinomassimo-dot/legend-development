#!/usr/bin/env python3
"""ADV-454: print sentences of one Europe PMC open-access body that match ALL given regexes (case-insensitive).
Usage: epmc_grep.py PMCID WIDTH REGEX [REGEX ...]   (also searches figure legends and the abstract)"""
import sys, re, urllib.request
import xml.etree.ElementTree as ET

pmc, width, rxs = sys.argv[1], int(sys.argv[2]), [re.compile(x, re.I) for x in sys.argv[3:]]
url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML"
with urllib.request.urlopen(url, timeout=120) as r:
    root = ET.fromstring(r.read())
parts = []
for tag in ("abstract", "body"):
    for el in root.iter(tag):
        for p in el.iter():
            if p.tag in ("p", "title", "caption"):
                parts.append("".join(p.itertext()))
text = re.sub(r"\s+", " ", " ".join(parts))
sents = re.split(r"(?<=[.;])\s+(?=[A-Z(])", text)
n = 0
for s in sents:
    if all(r.search(s) for r in rxs):
        n += 1
        print(f"[{n}] {s[:width]}\n")
print("matching sentences:", n, "of", len(sents))
