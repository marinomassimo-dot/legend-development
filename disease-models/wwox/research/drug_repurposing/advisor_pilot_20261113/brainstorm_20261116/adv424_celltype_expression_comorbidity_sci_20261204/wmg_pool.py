import sys, json, urllib.request
# usage: python3 -I wmg_pool.py ORGANISM_TERM PFD_JSON OUTFILE   (query: WWOX/Wwox + the ADV-147 pool of 20 genes)
org, pfd, out = sys.argv[1:4]
dsids = sys.argv[4].split(",") if len(sys.argv) > 4 else []
d = json.load(open(pfd))
names = {}
for x in d["gene_terms"][org]:
    for k, v in x.items():
        names.setdefault(v.upper(), []).append(k)
pool = "HPRT1 TBP POLR2A YWHAZ PPIA UBE2D3 CSNK2B PSMB4 ARF1 TMEM59 SDHA GUSB TFRC HMBS PGK1 RAB7A VCP EEF2 NACA SNRPD1".split()
if org == "NCBITaxon:10090":
    pool = [p if p != "RAB7A" else "RAB7" for p in pool]
    pool = [p if p != "HPRT1" else "HPRT" for p in pool]
genes = ["WWOX"] + pool
ids = {}
for g in genes:
    c = names.get(g)
    if not c:
        print("NOT RESOLVED", g)
        continue
    if len(c) > 1:
        print("MULTI", g, c)
    ids[g] = c[0]
print(json.dumps(ids))
body = {"filter": {
    "dataset_ids": dsids, "development_stage_ontology_term_ids": [],
    "disease_ontology_term_ids": ["PATO:0000461"], "organism_ontology_term_id": org,
    "self_reported_ethnicity_ontology_term_ids": [], "sex_ontology_term_ids": [],
    "publication_citations": [], "gene_ontology_term_ids": list(ids.values())}, "is_rollup": True}
req = urllib.request.Request("https://api.cellxgene.cziscience.com/wmg/v2/query",
                             data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req, timeout=240) as r:
        data = r.read()
        print("HTTP", r.status, len(data))
        open(out, "wb").write(data)
        json.dump(ids, open(out + ".ids.json", "w"))
except Exception as e:
    print("ERR", repr(e)[:300])
    if hasattr(e, "read"):
        print(e.read()[:300])
