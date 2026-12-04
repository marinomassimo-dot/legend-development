#!/usr/bin/env python3
"""ADV-446: run PubMed queries through NCBI esearch + esummary and print a compact table.

Usage: python3 -I pubmed_queries.py OUT.tsv RETMAX "query 1" "query 2" ...
Output columns: query_no, total_count, pmid, year, journal, first, last, title (truncated).
The query text, the total count and the run date are written to OUT.tsv header lines.
Only the query strings are sent to the service.
"""
import datetime
import json
import sys
import urllib.parse
import urllib.request

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
UA = {"User-Agent": "legend-research-client"}


def get(url):
    import time
    for attempt in range(5):
        time.sleep(1.0 + attempt * 2)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
    raise RuntimeError("rate limited after retries: " + url[:80])


DB = sys.argv[1]
out, retmax, queries = sys.argv[2], int(sys.argv[3]), sys.argv[4:]
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
lines = ["# run " + now + " corpus=" + DB + " via NCBI esearch (default relevance sort), retmax=" + str(retmax)]
for qn, q in enumerate(queries, 1):
    s = get(BASE + "esearch.fcgi?db=" + DB + "&retmode=json&retmax=%d&term=%s" % (retmax, urllib.parse.quote(q)))["esearchresult"]
    ids = s.get("idlist", [])
    lines.append("# Q%d count=%s query=%s" % (qn, s.get("count"), q))
    print("Q%d count=%s :: %s" % (qn, s.get("count"), q))
    if not ids:
        continue
    d = get(BASE + "esummary.fcgi?db=" + DB + "&retmode=json&id=" + ",".join(ids))["result"]
    for pid in ids:
        x = d.get(pid, {})
        au = [a["name"] for a in x.get("authors", [])]
        row = [str(qn), pid, x.get("pubdate", "")[:4], x.get("source", ""), au[0] if au else "", au[-1] if au else "", x.get("title", "").replace("\t", " ")]
        lines.append("\t".join(row))
        print("  " + " | ".join(row[1:])[:230])
open(out, "w").write("\n".join(lines) + "\n")
