#!/usr/bin/env python3
"""ADV-400 own check: exon boundaries of the two COL4A5 control variants named in section 14.3.

Read-only public lookup (Ensembl REST, https://rest.ensembl.org), generic client string.
Usage: python3 -I col4a5_exons.py <ENST id> <out_dir>
Writes the raw JSON (sha256 printed) and prints, for c.2918 and c.3017, the exon c. span.
"""
import hashlib
import json
import sys
import urllib.request

enst, outdir = sys.argv[1], sys.argv[2]
url = f"https://rest.ensembl.org/lookup/id/{enst}?expand=1;content-type=application/json"
req = urllib.request.Request(url, headers={"User-Agent": "legend-research-client/1.0 (public read-only lookup)"})
raw = urllib.request.urlopen(req, timeout=60).read()
open(f"{outdir}/{enst}_lookup.json", "wb").write(raw)
print("sha256", hashlib.sha256(raw).hexdigest(), "bytes", len(raw))
d = json.loads(raw)
print("id", d["id"], "strand", d["strand"], "biotype", d["biotype"], "version", d.get("version"))
tr = d["Translation"]
exons = sorted(d["Exon"], key=lambda e: e["start"], reverse=(d["strand"] == -1))
tstart, tend = tr["start"], tr["end"]  # genomic, tstart<tend
# walk exons in transcript order, convert to cDNA positions, then to c. (A of ATG = c.1)
pos = 0
rows = []
for i, e in enumerate(exons, 1):
    length = e["end"] - e["start"] + 1
    rows.append((i, e["start"], e["end"], pos + 1, pos + length))
    pos += length
if d["strand"] == 1:
    cds_first_cdna = next(r[3] + (tstart - r[1]) for r in rows if r[1] <= tstart <= r[2])
else:
    cds_first_cdna = next(r[3] + (r[2] - tend) for r in rows if r[1] <= tend <= r[2])
print("cDNA position of A of ATG:", cds_first_cdna, "total cDNA nt:", pos)
print("exon\tgenomic_start\tgenomic_end\tlen\tc_first\tc_last")
for i, gs, ge, c1, c2 in rows:
    print(f"{i}\t{gs}\t{ge}\t{ge-gs+1}\t{c1-cds_first_cdna+1}\t{c2-cds_first_cdna+1}")
for target in (2918, 3017):
    for i, gs, ge, c1, c2 in rows:
        a, b = c1 - cds_first_cdna + 1, c2 - cds_first_cdna + 1
        if a <= target <= b:
            print(f"c.{target} lies in exon {i}: c.{a}-c.{b} ({b-a+1} nt); first base of the exon: {target == a}")
