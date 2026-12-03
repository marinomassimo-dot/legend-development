#!/usr/bin/env python3
"""ADV-402 route 5 (G1) and G2 support: fetch open full texts from Europe PMC and list sentences by topic.

Usage: python3 -I epmc_fetch_scan.py <hits.json> <xml_dir> <out.tsv> <regex> [--fetch]
- hits.json: a Europe PMC REST search result (resultType=lite, format=json).
- xml_dir: where full-text XML files are kept (outside git).
- regex: sentence filter, case-insensitive.
Only open-access records (isOpenAccess == 'Y' with a pmcid) are fetched; one request each, no retry.
Generic client string, no e-mail, no key.
"""
import json, re, sys, time, urllib.request, urllib.error, os

hits, xdir, out, rx = sys.argv[1:5]
fetch = "--fetch" in sys.argv
os.makedirs(xdir, exist_ok=True)
pat = re.compile(rx, re.I)
res = json.load(open(hits))["resultList"]["result"]
rows = []
log = []
for r in res:
    pmc = r.get("pmcid")
    if not pmc or r.get("isOpenAccess") != "Y":
        log.append((r.get("pmid"), pmc, "not open or no pmcid"))
        continue
    fn = os.path.join(xdir, pmc + ".xml")
    if fetch and not os.path.exists(fn):
        url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML"
        req = urllib.request.Request(url, headers={"User-Agent": "legend-research-client/1.0"})
        try:
            data = urllib.request.urlopen(req, timeout=40).read()
            open(fn, "wb").write(data)
            log.append((r.get("pmid"), pmc, f"fetched {len(data)}"))
        except Exception as e:  # recorded, not retried
            log.append((r.get("pmid"), pmc, f"error {e}"))
        time.sleep(0.6)
    if not os.path.exists(fn):
        continue
    x = open(fn, encoding="utf-8", errors="replace").read()
    x = re.sub(r"<xref[^>]*>.*?</xref>", "", x, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", x)
    t = re.sub(r"&lt;.*?&gt;", "", t)
    t = re.sub(r"\s+", " ", t)
    for s in re.split(r"(?<=[.;!?])\s+(?=[A-Z(])", t):
        if pat.search(s):
            rows.append((r.get("pmid"), pmc, r.get("pubYear"), s[:600]))
with open(out, "w") as f:
    f.write("pmid\tpmcid\tyear\tsentence\n")
    for row in rows:
        f.write("\t".join(str(c) for c in row) + "\n")
with open(out + ".log", "w") as f:
    for l in log:
        f.write("\t".join(str(c) for c in l) + "\n")
print(len(rows), "sentences;", sum(1 for l in log if l[2].startswith("fetched")), "fetched;",
      sum(1 for l in log if l[2].startswith("error")), "errors")
