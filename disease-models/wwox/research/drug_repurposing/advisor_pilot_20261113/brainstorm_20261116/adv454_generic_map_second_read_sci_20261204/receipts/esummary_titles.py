#!/usr/bin/env python3
"""ADV-454: compact PubMed esummary (title, year, journal, first and last author) via the repo eutils throttle.
Usage: esummary_titles.py REPO_ROOT PMID [PMID ...]"""
import sys, os, json
root_dir = sys.argv[1]
sys.path.insert(0, os.path.join(root_dir, "framework", "scripts"))
import eutils  # noqa: E402
ids = ",".join(sys.argv[2:])
code, body = eutils.fetch("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=" + ids)
d = json.loads(body)["result"]
for u in d["uids"]:
    r = d[u]
    au = r.get("authors", [])
    print(u, r.get("pubdate", "")[:4], r.get("source", "")[:28], "| first:", au[0]["name"] if au else "", "| last:", r.get("lastauthor", ""), "|", r.get("title", "")[:150])
