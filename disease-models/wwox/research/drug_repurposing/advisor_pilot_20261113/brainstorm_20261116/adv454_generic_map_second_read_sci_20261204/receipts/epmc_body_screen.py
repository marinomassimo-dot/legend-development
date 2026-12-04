#!/usr/bin/env python3
"""ADV-454: sentence-level screen of Europe PMC open-access bodies (my own regexes, fixed before reading
ADV-450's scan_pool.py regexes). Usage: epmc_body_screen.py IN_TSV OUT_TSV
IN_TSV = my_epmc_hits_Q3Q4.tsv (needs pmcid column). A paper is flagged when ONE sentence contains
a drug name AND a route word AND an age word, and the body also contains an oligodendrocyte-lineage word
at least 3 times. Output: pmcid, pmid, year, title, n flagged sentences, first flagged sentence (<=400 chars)."""
import sys, re, csv, urllib.request, time
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

DRUG = re.compile(r"NBQX|CNQX|DNQX|GYKI|perampanel|talampanel|topiramate|IEM-?1460|CP-?465|philanthotoxin|selurampanel|AMPA[ /-]*(?:receptor )?(?:\w+ )?antagonist|AMPA/kainate (?:receptor )?antagonist|kainate (?:receptor )?antagonist", re.I)
ROUTE = re.compile(r"intraperitoneal|i\.p\.|\bIP\b|subcutaneous|s\.c\.|systemic|gavage|intravenous|i\.v\.|were injected|was injected|injected|administered|administration|treated with|received", re.I)
AGE = re.compile(r"neonat|newborn|\bpups?\b|\bP\s?\d{1,2}\b|postnatal day|\bPND?\s?\d{1,2}\b|days? old|immature", re.I)
OL = re.compile(r"oligodendro|\bOPCs?\b|\bNG2\b|PDGFR|Olig2|myelin", re.I)

def get(pmc):
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML"
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=90) as r:
                return r.read()
        except Exception as e:
            time.sleep(2 + attempt * 3)
    return None

def screen(row):
    pmc = row["pmcid"]
    body = get(pmc)
    if not body:
        return (pmc, row["pmid"], row["year"], row["title"], "NOBODY", "", 0)
    try:
        root = ET.fromstring(body)
    except ET.ParseError:
        return (pmc, row["pmid"], row["year"], row["title"], "PARSEERR", "", 0)
    b = root.find(".//body")
    if b is None:
        return (pmc, row["pmid"], row["year"], row["title"], "NOBODYTAG", "", 0)
    text = re.sub(r"\s+", " ", " ".join("".join(p.itertext()) for p in b.iter("p")))
    nol = len(OL.findall(text))
    sents = re.split(r"(?<=[.;])\s+(?=[A-Z(])", text)
    hits = [s for s in sents if DRUG.search(s) and ROUTE.search(s) and AGE.search(s)]
    return (pmc, row["pmid"], row["year"], row["title"], "OK", hits[0][:400] if hits else "", len(hits), nol)

def main():
    rows, seen = [], set()
    for r in csv.DictReader(open(sys.argv[1]), delimiter="\t"):
        if r["pmcid"] and r["pmcid"] not in seen:
            seen.add(r["pmcid"]); rows.append(r)
    print("papers with PMC id", len(rows), file=sys.stderr)
    out = open(sys.argv[2], "w", newline="")
    w = csv.writer(out, delimiter="\t")
    w.writerow(["pmcid", "pmid", "year", "title", "status", "first_sentence", "n_sent", "n_OL_words"])
    with ThreadPoolExecutor(max_workers=3) as ex:
        for res in ex.map(screen, rows):
            res = list(res) + [""] * (8 - len(res))
            w.writerow(res); out.flush()
    out.close()

main()
