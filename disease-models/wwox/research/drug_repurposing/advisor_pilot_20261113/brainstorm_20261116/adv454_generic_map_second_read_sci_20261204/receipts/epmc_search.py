#!/usr/bin/env python3
"""ADV-454 own search: Europe PMC REST, my string set (fixed before reading ADV-450 strings).
Usage: epmc_search.py OUT_TSV  (writes id, source, pmid, pmcid, year, title, query tag)"""
import sys, json, urllib.parse, urllib.request, time, csv, datetime

DRUG = ('("AMPA receptor antagonist" OR "AMPA antagonist" OR "AMPA/kainate antagonist" OR "kainate receptor antagonist" '
        'OR NBQX OR CNQX OR "GYKI 52466" OR "GYKI 53655" OR perampanel OR talampanel OR topiramate OR "IEM-1460" '
        'OR "CP-465,022" OR philanthotoxin OR selurampanel OR "GluA2 knockout" OR "GluA1 knockout" OR "Gria2" OR "Gria1")')
LINEAGE = ('("oligodendrocyte precursor" OR OPC OR "NG2" OR PDGFRA OR Olig2 OR "oligodendrocyte lineage" OR premyelinating '
           'OR "myelin basic protein" OR "white matter" OR myelination)')
AGE = ('(neonatal OR newborn OR "postnatal day 7" OR "postnatal day 8" OR "postnatal day 9" OR "postnatal day 10" '
       'OR P7 OR P8 OR P9 OR P10 OR pups OR "developing brain" OR immature)')
ROUTE = '(intraperitoneal OR subcutaneous OR systemic OR "i.p." OR "s.c." OR injected OR administered)'

QUERIES = {
  "Q1_abs_drug_lineage_age": f'(ABSTRACT:{DRUG} OR TITLE:{DRUG}) AND (ABSTRACT:{LINEAGE} OR TITLE:{LINEAGE}) AND (ABSTRACT:{AGE} OR TITLE:{AGE})',
  "Q2_abs_drug_lineage": f'(ABSTRACT:{DRUG} OR TITLE:{DRUG}) AND (ABSTRACT:{LINEAGE} OR TITLE:{LINEAGE})',
  "Q3_ft_oa_drug_lineage_age_route": f'{DRUG} AND {LINEAGE} AND {AGE} AND {ROUTE} AND OPEN_ACCESS:y',
  "Q4_abs_drug_age_myelin": f'(ABSTRACT:{DRUG} OR TITLE:{DRUG}) AND (ABSTRACT:{AGE} OR TITLE:{AGE}) AND (ABSTRACT:(myelin* OR oligodendro*) OR TITLE:(myelin* OR oligodendro*))',
}

def fetch(q, maxn=1000):
    out, cursor, n = [], "*", 0
    hits = None
    while True:
        url = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=" + urllib.parse.quote(q) +
               "&format=json&resultType=lite&pageSize=100&cursorMark=" + urllib.parse.quote(cursor))
        with urllib.request.urlopen(url, timeout=240) as r:
            d = json.load(r)
        hits = d.get("hitCount")
        res = d.get("resultList", {}).get("result", [])
        out += res
        nxt = d.get("nextCursorMark")
        if not res or not nxt or nxt == cursor or len(out) >= maxn:
            break
        cursor = nxt
        time.sleep(0.3)
    return hits, out

def main():
    outp = sys.argv[1]
    rows = []
    with open(outp, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["query_tag", "hitCount", "source", "id", "pmid", "pmcid", "year", "title"])
        for tag, q in QUERIES.items():
            if len(sys.argv) > 2 and tag.split('_')[0] not in sys.argv[2:]:
                continue
            try:
                hc, res = fetch(q)
            except Exception as e:
                print(tag, "FAILED", repr(e), file=sys.stderr); continue
            print(tag, "hitCount", hc, "retrieved", len(res), file=sys.stderr)
            for r in res:
                w.writerow([tag, hc, r.get("source"), r.get("id"), r.get("pmid", ""), r.get("pmcid", ""),
                            r.get("pubYear", ""), (r.get("title") or "").replace("\t", " ")])
    print("date", datetime.date.today().isoformat(), file=sys.stderr)

main()
