#!/usr/bin/env python3
"""ADV-450: build a candidate pool from PubMed queries (esearch + esummary), with PMC ids.

Usage: python3 -I pool.py OUT.tsv RETMAX TAG "query 1" "query 2" ...
Writes, per query, a header line '# Qn count=<total> retrieved=<k> query=<text>' and rows:
tag, qn, pmid, pmcid, year, journal, first_author, last_author, title.
Only the query strings are sent to NCBI. Throttle and back-off come from framework/scripts/eutils.py.
"""
import datetime
import json
import os
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, *([".."] * 8), "framework", "scripts")))
import eutils  # noqa: E402

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def get(url):
    return json.loads(eutils.get(url))


out, retmax, tag, queries = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4:]
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
lines = ["# run %s corpus=PubMed via NCBI esearch+esummary, retmax=%d, default sort" % (now, retmax)]
seen = {}
for qn, q in enumerate(queries, 1):
    s = get(BASE + "esearch.fcgi?db=pubmed&retmode=json&retmax=%d&term=%s" % (retmax, urllib.parse.quote(q)))["esearchresult"]
    ids = s.get("idlist", [])
    lines.append("# Q%d count=%s retrieved=%d query=%s" % (qn, s.get("count"), len(ids), q))
    print("Q%d count=%s retrieved=%d" % (qn, s.get("count"), len(ids)))
    for i in range(0, len(ids), 100):
        chunk = ids[i:i + 100]
        d = get(BASE + "esummary.fcgi?db=pubmed&retmode=json&id=" + ",".join(chunk))["result"]
        for pid in chunk:
            x = d.get(pid, {})
            au = [a["name"] for a in x.get("authors", [])]
            pmc = ""
            for a in x.get("articleids", []):
                if a.get("idtype") == "pmc":
                    pmc = a.get("value", "")
            row = [tag, str(qn), pid, pmc, x.get("pubdate", "")[:4], x.get("source", ""), au[0] if au else "", au[-1] if au else "", x.get("title", "").replace("\t", " ")]
            lines.append("\t".join(row))
            seen.setdefault(pid, row)
open(out, "w").write("\n".join(lines) + "\n")
print("distinct pmids", len(seen), "with pmcid", sum(1 for r in seen.values() if r[3]))
