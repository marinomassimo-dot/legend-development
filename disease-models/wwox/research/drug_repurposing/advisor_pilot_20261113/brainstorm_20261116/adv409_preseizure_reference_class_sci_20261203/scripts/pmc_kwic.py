#!/usr/bin/env python3 -I
"""ADV-409 route R4: fetch one Europe PMC open-access full text (XML) once, strip tags, write the plain text to
<outdir>/<PMC id>.txt and print keyword-in-context windows around the pre-onset terms. A non-200 answer ends the route
(logged, never retried). Usage: pmc_kwic.py <PMCID> <outdir> [extra_regex] [window_chars]"""
import re, sys, os, time, urllib.request
UA = "legend-research-script/1.0 (public literature query)"
pmc, outdir = sys.argv[1], sys.argv[2]
extra = sys.argv[3] if len(sys.argv) > 3 else ""
win = int(sys.argv[4]) if len(sys.argv) > 4 else 350
os.makedirs(outdir, exist_ok=True)
log = open(os.path.join(outdir, "route_log.tsv"), "a")
t0 = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML"
try:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=90) as r:
        status, xml = r.status, r.read().decode("utf-8", "replace")
except Exception as e:
    log.write(f"{t0}\tR4\t{pmc}\tFAILED {e!r}\n"); print("ROUTE ENDED", repr(e)); sys.exit(0)
txt = re.sub(r"<[^>]+>", " ", xml); txt = re.sub(r"\s+", " ", txt)
open(os.path.join(outdir, f"{pmc}.txt"), "w").write(txt)
log.write(f"{t0}\tR4\t{pmc}\tHTTP {status}\tchars={len(txt)}\n")
pat = r"pre-?seizure|presymptomatic|pre-?symptomatic|pre-?epilep|before (the )?(first |onset|seizure|spontaneous)|prior to (the )?(first |onset|seizure|spontaneous)|pre-?onset|seizure onset|onset of (spontaneous )?seizures|first seizure"
if extra: pat += "|" + extra
last = -10**9; n = 0
for m in re.finditer(pat, txt, re.I):
    if m.start() - last < win: continue
    last = m.start(); n += 1
    print(f"[{m.start()}] ..." + txt[max(0, m.start() - win):m.end() + win] + "...\n")
    if n >= 14: break
print("chars", len(txt), "windows", n)
