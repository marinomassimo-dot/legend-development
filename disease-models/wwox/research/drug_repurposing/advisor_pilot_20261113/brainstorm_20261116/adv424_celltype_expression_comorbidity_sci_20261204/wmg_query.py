import sys, json, urllib.request
# usage: python3 -I wmg_query.py ORGANISM TISSUE GENE OUTFILE
org, tissue, gene, out = sys.argv[1:5]
body = {
    "filter": {
        "dataset_ids": [],
        "development_stage_ontology_term_ids": [],
        "disease_ontology_term_ids": ["PATO:0000461"],
        "organism_ontology_term_id": org,
        "self_reported_ethnicity_ontology_term_ids": [],
        "sex_ontology_term_ids": [],
        "publication_citations": [],
    },
    "is_rollup": True,
}
body["filter"]["gene_ontology_term_ids"] = [gene]
req = urllib.request.Request(
    "https://api.cellxgene.cziscience.com/wmg/v2/query",
    data=json.dumps(body).encode(),
    headers={"Content-Type": "application/json"},
)
try:
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
        print("HTTP", r.status, len(data))
        open(out, "wb").write(data)
except Exception as e:
    print("ERR", repr(e)[:300])
    if hasattr(e, "read"):
        print(e.read()[:300])
