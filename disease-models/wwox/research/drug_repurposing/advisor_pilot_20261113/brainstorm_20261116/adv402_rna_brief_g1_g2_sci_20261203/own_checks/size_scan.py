#!/usr/bin/env python3
"""ADV-402 G1-4: in the downloaded Europe PMC XML files of pSpliceExpress user papers, list sentences that carry a size in bp or nt
AND a word that ties it to the insulin exons or the empty vector.
Usage: python3 -I size_scan.py <xml_dir> <out.tsv>   (local files only; no network)"""
import glob, os, re, sys

xdir, out = sys.argv[1], sys.argv[2]
size = re.compile(r"\b\d{2,4} ?(bp|nt|base pairs)\b", re.I)
tie = re.compile(r"insulin|\bIns\b|empty|no insert|vector only|vector alone|RIE|rat Ins", re.I)
rows = []
for fn in sorted(glob.glob(os.path.join(xdir, "PMC*.xml"))):
    x = open(fn, encoding="utf-8", errors="replace").read()
    if not re.search(r"pSpliceExpress|Exontrap|pET-?01", x, re.I):
        continue
    x = re.sub(r"<xref[^>]*>.*?</xref>", "", x, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", x)
    t = re.sub(r"\s+", " ", t).replace("&gt;", ">").replace("&lt;", "<")
    for s in re.split(r"(?<=[.;!?])\s+(?=[A-Z(])", t):
        if size.search(s) and tie.search(s):
            rows.append((os.path.basename(fn)[:-4], s[:500]))
with open(out, "w") as f:
    f.write("pmcid\tsentence\n")
    for r in rows:
        f.write("\t".join(r) + "\n")
print(len(rows), "sentences in", len({r[0] for r in rows}), "files")
