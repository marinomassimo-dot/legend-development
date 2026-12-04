#!/usr/bin/env python3
"""Fetch Europe PMC fullTextXML for one PMC id into a temp dir (not kept in the repo) and print keyword windows.
usage: epmc_fetch_kwic.py PMCID OUTDIR REGEX [REGEX ...]
One request per PMC id; a non-200 answer ends the route (logged, no retry)."""
import sys, re, os, html, time, urllib.request, urllib.error

pmc, outdir, pats = sys.argv[1], sys.argv[2], sys.argv[3:]
url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML"
path = os.path.join(outdir, f"{pmc}.xml")
try:
    if not os.path.exists(path):
        with urllib.request.urlopen(url, timeout=40) as r:
            body = r.read()
            code = r.status
        with open(path, "wb") as f:
            f.write(body)
        print(f"ROUTE {url} HTTP {code} bytes {len(body)} {time.strftime('%Y-%m-%d %H:%M')}")
    else:
        print("ROUTE cached", path)
except urllib.error.HTTPError as e:
    print(f"ROUTE {url} HTTP {e.code} -> route ended, not retried")
    sys.exit(0)
except Exception as e:
    print(f"ROUTE {url} ERROR {e} -> route ended, not retried")
    sys.exit(0)

t = open(path, encoding="utf-8", errors="replace").read()
t = re.sub(r"<[^>]+>", " ", t)
t = html.unescape(t)
t = re.sub(r"\s+", " ", t)
for p in pats:
    n = 0
    for m in re.finditer(p, t):
        print(f"\n>> [{p}] ...{t[max(0, m.start() - 250): m.end() + 350]}...")
        n += 1
        if n >= 3:
            break
    if n == 0:
        print(f"\n>> [{p}] NO MATCH")
