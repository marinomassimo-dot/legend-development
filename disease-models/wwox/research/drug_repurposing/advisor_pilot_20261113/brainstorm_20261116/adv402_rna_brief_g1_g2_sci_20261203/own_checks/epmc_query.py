#!/usr/bin/env python3
"""ADV-402: one Europe PMC REST search; saves the JSON and prints the hit count.
Usage: python3 -I epmc_query.py <out.json> <pageSize> <query>
Generic client string; no e-mail, no key; no retry (a failure is printed and stands)."""
import json, sys, urllib.parse, urllib.request

out, size, query = sys.argv[1], sys.argv[2], sys.argv[3]
params = urllib.parse.urlencode({"query": query, "format": "json", "pageSize": size, "resultType": "lite"})
url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + params
req = urllib.request.Request(url, headers={"User-Agent": "legend-research-client/1.0"})
try:
    data = urllib.request.urlopen(req, timeout=40).read()
except Exception as e:
    print("ERROR", e)
    sys.exit(1)
open(out, "wb").write(data)
d = json.loads(data)
print(out.split("/")[-1], "hitCount", d.get("hitCount"), "returned", len(d["resultList"]["result"]))
