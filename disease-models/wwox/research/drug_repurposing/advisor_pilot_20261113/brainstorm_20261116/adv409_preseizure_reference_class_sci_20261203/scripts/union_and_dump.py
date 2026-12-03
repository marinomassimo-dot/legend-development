#!/usr/bin/env python3 -I
"""ADV-409: deduplicate the survivors of Q1..Q10, order by (number of queries that returned the record, PMID)
and dump titles + abstracts to a reading file given as argv[2]. Usage: union_and_dump.py <receipts_dir> <out_txt>"""
import json, collections, re, sys, os
d, outp = sys.argv[1], sys.argv[2]
hits = collections.defaultdict(list); meta = {}
for q in ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9", "Q10"]:
    for r in json.load(open(os.path.join(d, f"{q}_core.json"))):
        k = r.get("pmid") or r.get("id")
        hits[k].append(q); meta[k] = r
order = sorted(hits, key=lambda k: (-len(hits[k]), k))
json.dump([[k, hits[k]] for k in order], open(os.path.join(d, "union_order.json"), "w"))
print("unique survivors", len(order))
with open(outp, "w") as out:
    for n, k in enumerate(order, 1):
        r = meta[k]
        a = re.sub(r"<[^>]+>", "", r.get("abstractText", "") or "")
        t = re.sub(r"<[^>]+>", "", r.get("title", "") or "")
        out.write(f"### {n} PMID {k} {r.get('pmcid','')} {r.get('pubYear')} [{'/'.join(hits[k])}]\n{t}\n{a}\n\n")
