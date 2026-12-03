#!/usr/bin/env python3 -I
"""ADV-409: print PMID, year, title and a truncated abstract from a saved PubMed-connector metadata JSON.
Usage: dump_meta.py <json_file> <abstract_chars> [pmid ...]  (no pmids = titles only)"""
import json, sys
d = json.load(open(sys.argv[1])); n = int(sys.argv[2]); want = set(sys.argv[3:])
arts = d["articles"]
if arts and not want:
    print(sorted(arts[0].keys()))
for a in arts:
    pm = str(a.get("pmid") or a.get("PMID") or a.get("id"))
    t = a.get("title", ""); y = a.get("pub_date") or a.get("year") or a.get("publication_date") or ""
    ab = a.get("abstract", "") or ""
    if isinstance(ab, list): ab = " ".join(map(str, ab))
    if want and pm not in want:
        continue
    print(f"### {pm} {str(y)[:10]} {t}")
    if want: print(ab[:n]); print()
