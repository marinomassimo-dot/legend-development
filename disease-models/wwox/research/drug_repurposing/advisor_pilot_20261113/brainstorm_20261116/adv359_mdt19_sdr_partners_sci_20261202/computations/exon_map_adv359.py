#!/usr/bin/env python3
"""ADV-359: which exon encodes each WWOX residue of interest (Ensembl REST, plain request, generic client name).
Transcript ENST00000566780 (414 aa) as in ADV-356. Output: exon table with CDS-coordinate ranges and protein residue ranges.
Usage: python3 -I exon_map_adv359.py
"""
import json
import urllib.request

H = {"Accept": "application/json", "User-Agent": "legend-research-client/1.0"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60) as r:
        return json.load(r)


t = get("https://rest.ensembl.org/lookup/id/ENST00000566780?expand=1;content-type=application/json")
strand = t["strand"]
tr = t["Translation"]
cds_start, cds_end = tr["start"], tr["end"]  # genomic coordinates
exons = sorted(t["Exon"], key=lambda e: e["start"], reverse=(strand == -1))
pos = 0  # cds nucleotides consumed
rows = []
for i, e in enumerate(exons, 1):
    lo, hi = e["start"], e["end"]
    # overlap with CDS on genomic coordinates
    a, b = max(lo, min(cds_start, cds_end)), min(hi, max(cds_start, cds_end))
    n = max(0, b - a + 1)
    c_from, c_to = (pos + 1, pos + n) if n else (None, None)
    pos += n
    rows.append({"exon": i, "genomic": f"{lo}-{hi}", "cds_nt": n, "c_range": f"c.{c_from}-{c_to}" if n else "UTR",
                 "aa_range": f"{(c_from - 1)//3 + 1}-{(c_to - 1)//3 + 1}" if n else "-"})
print(json.dumps({"transcript": t["id"], "strand": strand, "n_exons": len(exons), "cds_total_nt": pos, "rows": rows}, indent=1))


def exon_of_aa(aa):
    c = (aa - 1) * 3 + 1
    p = 0
    for r in rows:
        if r["cds_nt"] and p < c <= p + r["cds_nt"]:
            return r["exon"]
        p += r["cds_nt"]


print(json.dumps({f"aa{a}": exon_of_aa(a) for a in (137, 230, 296, 311, 320, 388, 397, 404, 407, 412, 414)}))
