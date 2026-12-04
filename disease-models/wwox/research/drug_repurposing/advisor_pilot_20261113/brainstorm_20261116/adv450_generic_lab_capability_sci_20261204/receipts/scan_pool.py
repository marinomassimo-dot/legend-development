#!/usr/bin/env python3
"""ADV-450: scan the PMC open-access texts of a pool for sentences that match ALL given regular expressions.

Usage: python3 -I scan_pool.py POOL.tsv WIDTH REGEX1 REGEX2 [...]
A sentence is reported only if every regex matches inside the same sentence. Prints one line per
paper with the number of matching sentences and the first one, and a final count. Only PMC ids are sent.
"""
import os
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, *([".."] * 8), "framework", "scripts")))
import eutils  # noqa: E402

pool, width, rxs = sys.argv[1], int(sys.argv[2]), [re.compile(x) for x in sys.argv[3:]]
seen, rows = set(), []
for line in open(pool):
    f = line.rstrip("\n").split("\t")
    if line.startswith("#") or len(f) < 9 or f[2] in seen or not f[3]:
        continue
    seen.add(f[2])
    rows.append(f)
tested = hit_papers = 0
for f in rows:
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&retmode=xml&id=" + urllib.parse.quote(f[3].replace("PMC", ""))
    code, body = eutils.fetch(url)
    if code != 200 or not body:
        continue
    try:
        root = ET.fromstring(body)
    except ET.ParseError:
        continue
    b = root.find(".//body")
    if b is None:
        continue
    tested += 1
    text = re.sub(r"\s+", " ", " ".join("".join(p.itertext()) for p in b.iter("p")))
    sents = re.split(r"(?<=[.;])\s+(?=[A-Z(])", text)
    hits = [s for s in sents if all(r.search(s) for r in rxs)]
    if hits:
        hit_papers += 1
        print("%s %s %s | %s | %d: %s" % (f[3], f[4], f[7], f[8][:70], len(hits), hits[0][:width]))
print("open-access texts tested", tested, "of", len(rows), "with PMC id; papers with a matching sentence", hit_papers)
