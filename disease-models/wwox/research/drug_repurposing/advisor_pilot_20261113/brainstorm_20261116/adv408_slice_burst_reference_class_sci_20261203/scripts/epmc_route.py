#!/usr/bin/env python3 -I
"""ADV-408 route R1/R3: run one Europe PMC query once, apply the pre-declared screening regex
(burst term AND block term AND slice term in title+abstract), write a compact TSV of survivors.
Stdlib only. Usage: epmc_route.py <route_id> <outdir> [--citations PMID]
A non-200 answer ends the route: it is logged and never retried."""
import json, re, sys, time, urllib.parse, urllib.request, os

UA = "legend-research-script/1.0 (public literature query)"
BASE = "https://www.ebi.ac.uk/europepmc/webservices/rest"

BURST = r"epilept|interictal|ictal|seizure-like|network burst|giant depolari|bursting|burst|paroxysmal"
BLOCK = (r"\bAMPA|NBQX|CNQX|DNQX|GYKI|non-NMDA|kainate/AMPA|NMDA|\bAPV\b|\bAP5\b|\bAP-5\b|MK-801|MK801|"
         r"glutamate receptor antagonist|glutamate antagonist|ionotropic glutamate|dizocilpine|kynurenate|kynurenic")
SLICE = r"slice|organotypic"

def grp(terms, field="TITLE_ABS"):
    return "(" + " OR ".join(f'{field}:"{t}"' for t in terms) + ")"

BURSTQ = grp(["epileptiform", "interictal", "ictal", "seizure-like", "network bursts", "giant depolarizing",
              "bursting", "paroxysmal"])
SLICEQ = grp(["slice", "slices", "slice culture", "organotypic"])
IMM = grp(["immature", "neonatal", "juvenile", "postnatal", "developing", "developmental"])
AMPAQ = grp(["AMPA", "NBQX", "CNQX", "DNQX", "GYKI", "non-NMDA"])
NMDAQ = grp(["NMDA", "APV", "AP5", "MK-801", "glutamate receptor antagonist"])
ANYQ = grp(["AMPA", "NBQX", "CNQX", "DNQX", "GYKI", "non-NMDA", "NMDA", "APV", "AP5", "MK-801",
            "glutamate receptor antagonist"])
GEN = grp(["knockout", "knock-out", "knock-in", "mutant", "transgenic", "null mice", "deficient mice", "mutation"])
LOWMG = grp(["low magnesium", "low-magnesium", "magnesium-free", "Mg2+-free", "zero magnesium", "low Mg", "Mg-free",
             "nominally Mg", "low-Mg"])
OTHERMODEL = grp(["4-aminopyridine", "bicuculline", "picrotoxin", "gabazine", "high potassium", "elevated potassium",
                  "kainate", "pilocarpine", "penicillin", "high K"])
CULT = grp(["organotypic", "slice culture", "slice cultures"])
OPP = grp(["resistant", "persisted", "unaffected", "insensitive", "not affected", "remained", "increased", "enhanced"])
NEO = grp(["neonatal", "immature", "developing", "newborn"])
NETB = grp(["network bursts", "giant depolarizing", "giant depolarising", "GDP", "synchronous bursts"])

QUERIES = {
    "Q1": f"{BURSTQ} AND {SLICEQ} AND {IMM} AND {AMPAQ}",
    "Q2": f"{BURSTQ} AND {SLICEQ} AND {IMM} AND {NMDAQ}",
    "Q3": f"{GEN} AND {BURSTQ} AND {SLICEQ} AND {ANYQ} AND {grp(['spontaneous'])}",
    "Q4": f"{LOWMG} AND {IMM} AND {SLICEQ} AND {ANYQ}",
    "Q5": f"{OTHERMODEL} AND {IMM} AND {SLICEQ} AND {ANYQ} AND {BURSTQ}",
    "Q6": f"{CULT} AND {BURSTQ} AND {ANYQ}",
    "Q7": f"{OPP} AND {BURSTQ} AND {grp(['NBQX','CNQX','GYKI','non-NMDA'])} AND {NEO} AND {SLICEQ}",
    "Q8": f"{NEO} AND {NETB} AND {SLICEQ} AND {ANYQ}",
    # ADDENDUM A1 (post hoc, written after Q3 returned 6 records and before any genetic row was read):
    # the genetic stratum is the one closest to the target; Q3's 'spontaneous' term and field choice were too narrow.
    "Q9": f"{GEN} AND {grp(['epileptiform','interictal','ictal','seizure-like','network bursts','bursting','hyperexcitability','paroxysmal'])} AND {SLICEQ} AND {ANYQ} AND {IMM}",
}

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.status, r.read()

def screen(rec):
    text = " ".join(str(rec.get(k, "")) for k in ("title", "abstractText"))
    return (re.search(BURST, text, re.I) and re.search(BLOCK, text, re.I) and re.search(SLICE, text, re.I)) is not None

def main():
    route, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    log = open(os.path.join(outdir, "route_log.tsv"), "a")
    t0 = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    if "--citations" in sys.argv:
        pmid = sys.argv[sys.argv.index("--citations") + 1]
        url = f"{BASE}/MED/{pmid}/citations?format=json&pageSize=1000"
        key = f"{route}_cit_{pmid}"
        status, body = get(url)
        recs = json.loads(body).get("citationList", {}).get("citation", [])
        hits = len(recs)
        # citation list is lite (title only): screening regex cannot see abstracts; write ids for core fetch
        rows = [(r.get("id", ""), r.get("source", ""), r.get("pubYear", ""), r.get("title", "")) for r in recs]
        with open(os.path.join(outdir, f"{key}.tsv"), "w") as f:
            for row in rows:
                f.write("\t".join(map(str, row)) + "\n")
        log.write(f"{t0}\t{route}\t{key}\tHTTP {status}\tcitations={hits}\n")
        return
    q = QUERIES[route]
    url = f"{BASE}/search?query={urllib.parse.quote(q + ' AND SRC:MED')}&resultType=core&pageSize=100&format=json"
    try:
        status, body = get(url)
    except Exception as e:  # non-200 or network failure: route ends, never retried
        log.write(f"{t0}\t{route}\t-\tFAILED {e!r}\n")
        print("ROUTE ENDED", route, repr(e))
        return
    data = json.loads(body)
    hit = data.get("hitCount", 0)
    recs = data.get("resultList", {}).get("result", [])
    keep = [r for r in recs if screen(r)]
    with open(os.path.join(outdir, f"{route}_survivors.tsv"), "w") as f:
        for r in keep:
            f.write("\t".join([r.get("pmid", ""), r.get("pmcid", ""), str(r.get("pubYear", "")),
                               r.get("isOpenAccess", ""), (r.get("title", "") or "").replace("\t", " ")]) + "\n")
    with open(os.path.join(outdir, f"{route}_core.json"), "w") as f:
        json.dump(keep, f)
    log.write(f"{t0}\t{route}\t{route}\tHTTP {status}\thitCount={hit}\tfetched={len(recs)}\tscreen_survivors={len(keep)}\n")
    print(route, "hitCount", hit, "fetched", len(recs), "survivors", len(keep))

main()
