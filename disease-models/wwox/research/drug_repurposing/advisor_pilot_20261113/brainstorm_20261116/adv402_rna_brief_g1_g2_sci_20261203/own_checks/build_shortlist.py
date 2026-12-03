#!/usr/bin/env python3
"""ADV-402: build a prioritised hits.json (Europe PMC result records) for epmc_fetch_scan.py.
Usage: python3 -I build_shortlist.py <out.json> <pmcid> [<pmcid> ...] -- <source.json> [<source.json> ...]
Records are taken, in the order of the pmcid list, from the first source file that holds them."""
import json, sys

a = sys.argv[1:]
out = a[0]
sep = a.index("--")
wanted = a[1:sep]
sources = a[sep + 1:]
recs = {}
for s in sources:
    for r in json.load(open(s))["resultList"]["result"]:
        if r.get("pmcid") and r["pmcid"] not in recs:
            recs[r["pmcid"]] = r
missing = [p for p in wanted if p not in recs]
# a pmcid that no source file holds (for example one found through the PubMed connector) gets a minimal record;
# epmc_fetch_scan.py treats it as open and records an error if the full text is not served
sel = [recs.get(p, {"pmcid": p, "isOpenAccess": "Y", "pmid": None, "pubYear": None}) for p in wanted]
json.dump({"resultList": {"result": sel}}, open(out, "w"))
print(len(sel), "records; missing:", missing)
