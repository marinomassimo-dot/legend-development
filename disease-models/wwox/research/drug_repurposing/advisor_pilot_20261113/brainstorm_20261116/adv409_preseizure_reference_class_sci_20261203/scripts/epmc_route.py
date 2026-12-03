#!/usr/bin/env python3 -I
"""ADV-409 route R1/R3: run one Europe PMC query once with the pre-declared string, apply the pre-declared
screening regex (PS term AND animal term AND epilep/seizure AND GEN term in title+abstract), write survivors.
Stdlib only. Usage: epmc_route.py <Qn> <outdir>   |   epmc_route.py <route_id> <outdir> --cite <PMID> [--refs]
A non-200 answer ends the route: it is logged and never retried."""
import json, re, sys, time, urllib.parse, urllib.request, os

UA = "legend-research-script/1.0 (public literature query)"
BASE = "https://www.ebi.ac.uk/europepmc/webservices/rest"

PS_TERMS = ["before seizure onset", "prior to seizure onset", "pre-seizure", "preseizure", "presymptomatic",
            "pre-symptomatic", "pre-epileptic", "before the onset of seizures", "prior to the onset of seizures",
            "before the first seizure", "pre-onset", "before epilepsy onset", "before the onset of epilepsy"]
GEN_TERMS = ["knockout", "knock-out", "knock-in", "mutant", "transgenic", "conditional", "null mice", "mutation"]
ANI_TERMS = ["mouse", "mice", "rat", "murine"]

def grp(terms, field="TITLE_ABS"):
    return "(" + " OR ".join(f'{field}:"{t}"' for t in terms) + ")"

PS, GEN, ANI = grp(PS_TERMS), grp(GEN_TERMS), grp(ANI_TERMS)
EPI = '(TITLE_ABS:"epilep*" OR TITLE_ABS:"seizure*")'

QUERIES = {
    "Q1": f"{PS} AND {ANI} AND {EPI} AND {GEN}",
    "Q2": f'{PS} AND {ANI} AND ({grp(["developmental and epileptic encephalopathy", "early-onset epilep*", "infantile spasm*"])})',
    "Q3": f'{PS} AND {grp(["oligodendrocyte", "oligodendrocyte precursor", "OPC", "myelin", "myelination"])} AND {EPI} AND {ANI}',
    "Q4": f'{PS} AND {grp(["interneuron", "parvalbumin", "somatostatin", "GABAergic"])} AND {EPI} AND {GEN}',
    "Q5": f'{PS} AND {grp(["phosphorylation", "GSK-3", "GSK3", "STAT3", "STAT1", "mTOR", "sterol", "cholesterol", "metabolic", "mitochondrial"])} AND {EPI} AND {ANI}',
    "Q6": f'{PS} AND {grp(["astrocyte", "astroglia", "GFAP"])} AND {EPI} AND {ANI}',
    "Q7": f'{grp(["no difference", "unaltered", "unchanged", "did not differ", "normal"])} AND {PS} AND {EPI} AND {GEN} AND {ANI}',
    "Q8": f'{PS} AND {grp(["postnatal day", "neonatal", "pup*", "embryonic"])} AND {EPI} AND {GEN} AND {grp(["migration", "proliferation", "differentiation", "cell number", "synapse"])}',
}

# ADDENDUM A1 (POST HOC, written after Q1-Q8 returned hit counts 29/4/2/9/14/4/4/1 = 31 unique records, many off-topic,
# and after seeing those 31 titles, BEFORE any abstract was read): the planned phrase list was too narrow.
# PS2 widens the pre-onset phrases; Q9 adds a gene list (human early-onset epilepsy / DEE genes), Q10 the readout-class words.
PS2_TERMS = PS_TERMS + ["before the first seizure", "prior to the first seizure", "preceding seizure onset",
    "before the appearance of seizures", "before spontaneous seizures", "prior to spontaneous seizures",
    "before the onset of spontaneous seizures", "prior to epileptogenesis", "before epileptogenesis",
    "before the development of seizures", "before the onset of spike-wave", "prior to the onset of spike-wave",
    "before spike-wave", "asymptomatic"]
GENES = ["Scn1a", "Scn2a", "Scn8a", "Scn1b", "Kcnq2", "Kcnq3", "Kcnt1", "Kcna1", "Stxbp1", "Cdkl5", "Arx", "Syngap1",
         "Gabrg2", "Gabrb3", "Grin2a", "Grin2b", "Depdc5", "Tsc1", "Tsc2", "Pten", "Cacna1a", "Tbc1d24", "Hcn1",
         "Dnm1", "Pcdh19", "Cntnap2", "Nprl2", "Nprl3", "Ube3a", "Foxg1", "Mecp2"]
PS2 = grp(PS2_TERMS)
QUERIES["Q9"] = f"{PS2} AND {grp(GENES)} AND {ANI}"
QUERIES["Q10"] = (f'{PS2} AND {grp(["oligodendrocyte", "myelin", "interneuron", "parvalbumin", "astrocyte", "phosphorylation", "GSK-3", "sterol", "cholesterol", "mTOR", "cell number", "migration", "synapse"])} '
                  f'AND {EPI} AND {GEN} AND {ANI}')
RE_PS2 = re.compile("|".join(re.escape(t).replace(r"\ ", r"[\s-]?") for t in PS2_TERMS), re.I)
RE_GENES = re.compile("|".join(GENES), re.I)

RE_PS = re.compile("|".join(re.escape(t).replace(r"\ ", r"[\s-]?") for t in PS_TERMS), re.I)
RE_GEN = re.compile(r"knockout|knock-out|knock-in|mutant|transgenic|conditional|null mice|mutation", re.I)
RE_ANI = re.compile(r"\bmouse\b|\bmice\b|\brat\b|\brats\b|murine", re.I)
RE_EPI = re.compile(r"epilep|seizure", re.I)

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.status, r.read()

def screen(rec, route="Q1"):
    text = " ".join(str(rec.get(k, "")) for k in ("title", "abstractText"))
    if route == "Q9":
        return all(rx.search(text) for rx in (RE_PS2, RE_ANI, RE_EPI, RE_GENES))
    if route == "Q10":
        return all(rx.search(text) for rx in (RE_PS2, RE_ANI, RE_EPI, RE_GEN))
    return all(rx.search(text) for rx in (RE_PS, RE_ANI, RE_EPI, RE_GEN))

def main():
    route, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    log = open(os.path.join(outdir, "route_log.tsv"), "a")
    t0 = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    if "--cite" in sys.argv:
        pmid = sys.argv[sys.argv.index("--cite") + 1]
        kind = "references" if "--refs" in sys.argv else "citations"
        url = f"{BASE}/MED/{pmid}/{kind}?format=json&pageSize=1000"
        try:
            status, body = get(url)
        except Exception as e:
            log.write(f"{t0}\t{route}\t{kind}_{pmid}\tFAILED {e!r}\n")
            print("ROUTE ENDED", repr(e))
            return
        recs = json.loads(body).get("citationList", {}).get("citation", [])
        with open(os.path.join(outdir, f"{route}_{kind}_{pmid}.tsv"), "w") as f:
            for r in recs:
                f.write("\t".join(map(str, (r.get("id", ""), r.get("source", ""), r.get("pubYear", ""), r.get("title", "")))) + "\n")
        log.write(f"{t0}\t{route}\t{kind}_{pmid}\tHTTP {status}\tn={len(recs)}\n")
        print(route, kind, pmid, len(recs))
        return
    q = QUERIES[route]
    url = f"{BASE}/search?query={urllib.parse.quote(q + ' AND SRC:MED')}&resultType=core&pageSize=100&format=json"
    try:
        status, body = get(url)
    except Exception as e:
        log.write(f"{t0}\t{route}\t-\tFAILED {e!r}\n")
        print("ROUTE ENDED", route, repr(e))
        return
    data = json.loads(body)
    hit = data.get("hitCount", 0)
    recs = data.get("resultList", {}).get("result", [])
    keep = [r for r in recs if screen(r, route)]
    with open(os.path.join(outdir, f"{route}_survivors.tsv"), "w") as f:
        for rank, r in enumerate(recs, 1):
            if r in keep:
                f.write("\t".join([str(rank), r.get("pmid", ""), r.get("pmcid", ""), str(r.get("pubYear", "")),
                                   r.get("isOpenAccess", ""), (r.get("title", "") or "").replace("\t", " ")]) + "\n")
    with open(os.path.join(outdir, f"{route}_core.json"), "w") as f:
        json.dump(keep, f)
    log.write(f"{t0}\t{route}\t{route}\tHTTP {status}\thitCount={hit}\tfetched={len(recs)}\tscreen_survivors={len(keep)}\n")
    print(route, "hitCount", hit, "fetched", len(recs), "survivors", len(keep))

main()
