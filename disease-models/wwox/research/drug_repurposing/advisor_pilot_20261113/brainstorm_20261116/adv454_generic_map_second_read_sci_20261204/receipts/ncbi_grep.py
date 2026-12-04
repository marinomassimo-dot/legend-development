#!/usr/bin/env python3
"""ADV-454: print sentences of one PMC body (NCBI efetch, repo eutils throttle) matching ALL regexes.
Usage: ncbi_grep.py REPO_ROOT PMCID WIDTH REGEX [REGEX ...]"""
import sys, os, re, urllib.parse
import xml.etree.ElementTree as ET
root_dir, pmc, width = sys.argv[1], sys.argv[2], int(sys.argv[3])
rxs = [re.compile(x, re.I) for x in sys.argv[4:]]
sys.path.insert(0, os.path.join(root_dir, "framework", "scripts"))
import eutils  # noqa: E402
code, body = eutils.fetch("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&retmode=xml&id=" + urllib.parse.quote(pmc.replace("PMC", "")))
print("HTTP", code, "bytes", len(body or b""))
x = ET.fromstring(body)
parts = []
for tag in ("abstract", "body"):
    for el in x.iter(tag):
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
