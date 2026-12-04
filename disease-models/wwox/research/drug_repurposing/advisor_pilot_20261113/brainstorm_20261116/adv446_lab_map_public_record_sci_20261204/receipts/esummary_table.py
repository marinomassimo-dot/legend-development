#!/usr/bin/env python3
"""ADV-446: compact PubMed record table (PMID, year, journal, first and last author, title) from NCBI esummary.

Usage: python3 -I esummary_table.py OUT.tsv PMID [PMID ...]
Only PMIDs are sent to the service. No contact detail is read or written.
"""
import json
import sys
import urllib.parse
import urllib.request

out = sys.argv[1]
ids = sys.argv[2:]
url = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id="
       + urllib.parse.quote(",".join(ids)))
req = urllib.request.Request(url, headers={"User-Agent": "legend-research-client"})
with urllib.request.urlopen(req, timeout=60) as r:
    data = json.loads(r.read().decode())
rows = []
for pid in ids:
    d = data["result"].get(pid)
    if not d:
        rows.append([pid, "NOT RETURNED", "", "", "", "", ""])
        continue
    au = [a["name"] for a in d.get("authors", [])]
    first = au[0] if au else ""
    last = au[-1] if au else ""
    doi = ""
    pmc = ""
    for a in d.get("articleids", []):
        if a["idtype"] == "doi":
            doi = a["value"]
        if a["idtype"] == "pmc":
            pmc = a["value"]
    rows.append([pid, d.get("pubdate", ""), d.get("source", ""), first, last, d.get("title", "").replace("\t", " "), doi + (" | " + pmc if pmc else "")])
with open(out, "w") as f:
    f.write("pmid\tpubdate\tjournal\tfirst_author\tlast_author\ttitle\tdoi_pmc\n")
    for r in rows:
        f.write("\t".join(r) + "\n")
print(len(rows), "rows ->", out)
