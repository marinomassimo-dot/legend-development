#!/usr/bin/env python3
"""ADV-454: same sentence screen as epmc_body_screen.py but through NCBI efetch db=pmc (repo eutils throttle).
Usage: ncbi_body_screen.py REPO_ROOT IN_TSV OUT_TSV START END   (rows START..END of the unique-PMC list, 0-based)"""
import sys, re, csv, os, urllib.parse
import xml.etree.ElementTree as ET

root_dir, inp, outp, a, b = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
sys.path.insert(0, os.path.join(root_dir, "framework", "scripts"))
import eutils  # noqa: E402

DRUG = re.compile(r"NBQX|CNQX|DNQX|GYKI|perampanel|talampanel|topiramate|IEM-?1460|CP-?465|philanthotoxin|selurampanel|AMPA[ /-]*(?:receptor )?(?:\w+ )?antagonist|AMPA/kainate (?:receptor )?antagonist|kainate (?:receptor )?antagonist", re.I)
ROUTE = re.compile(r"intraperitoneal|i\.p\.|\bIP\b|subcutaneous|s\.c\.|systemic|gavage|intravenous|i\.v\.|were injected|was injected|injected|administered|administration|treated with|received", re.I)
AGE = re.compile(r"neonat|newborn|\bpups?\b|\bP\s?\d{1,2}\b|postnatal day|\bPND?\s?\d{1,2}\b|days? old|immature", re.I)
OL = re.compile(r"oligodendro|\bOPCs?\b|\bNG2\b|PDGFR|Olig2|myelin", re.I)

rows, seen = [], set()
for r in csv.DictReader(open(inp), delimiter="\t"):
    if r["pmcid"] and r["pmcid"] not in seen:
        seen.add(r["pmcid"]); rows.append(r)
rows = rows[a:b]
w = csv.writer(open(outp, "w", newline=""), delimiter="\t")
w.writerow(["pmcid", "pmid", "year", "title", "status", "first_sentence", "n_sent", "n_OL_words"])
for r in rows:
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&retmode=xml&id=" + urllib.parse.quote(r["pmcid"].replace("PMC", ""))
    code, body = eutils.fetch(url)
    if code != 200 or not body:
        w.writerow([r["pmcid"], r["pmid"], r["year"], r["title"], "NOBODY%s" % code, "", 0, 0]); continue
    try:
        x = ET.fromstring(body)
    except ET.ParseError:
        w.writerow([r["pmcid"], r["pmid"], r["year"], r["title"], "PARSEERR", "", 0, 0]); continue
    bd = x.find(".//body")
    if bd is None:
        w.writerow([r["pmcid"], r["pmid"], r["year"], r["title"], "NOBODYTAG", "", 0, 0]); continue
    text = re.sub(r"\s+", " ", " ".join("".join(p.itertext()) for p in bd.iter("p")))
    sents = re.split(r"(?<=[.;])\s+(?=[A-Z(])", text)
    hits = [s for s in sents if DRUG.search(s) and ROUTE.search(s) and AGE.search(s)]
    w.writerow([r["pmcid"], r["pmid"], r["year"], r["title"], "OK", hits[0][:400] if hits else "", len(hits), len(OL.findall(text))])
