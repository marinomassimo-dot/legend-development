import json, urllib.request
UA = {"User-Agent": "generic-research-client/1.0"}
def get(u):
    return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read())
h = get("https://www.proteinatlas.org/ENSG00000186153.json")
json.dump(h, open("/home/desktop/.claude/jobs/e79ea6a5/tmp/data/hpa_wwox.json", "w"))
for k, v in h.items():
    if "ubcellular" in k or "location" in k.lower():
        print("HPA", k, "=>", json.dumps(v)[:500])
print("HPA keys with 'IF' or 'cell line':", [k for k in h if "cell" in k.lower() or k.startswith("IF")][:10])
u = get("https://rest.uniprot.org/uniprotkb/Q9NZC7.json")
json.dump(u, open("/home/desktop/.claude/jobs/e79ea6a5/tmp/data/uniprot_Q9NZC7.json", "w"))
print("UniProt entryVersion", u["entryAudit"]["entryVersion"], "lastAnnotationUpdate", u["entryAudit"]["lastAnnotationUpdateDate"])
for c in u.get("comments", []):
    if c["commentType"] == "SUBCELLULAR LOCATION":
        print("UniProt SUBCELLULAR LOCATION:", json.dumps(c)[:1800])
for f in u.get("features", []):
    if "mito" in json.dumps(f).lower() or f["type"] in ("Region",):
        print("UniProt feature", json.dumps(f)[:300])
for x in u.get("uniProtKBCrossReferences", []):
    if x["database"] in ("GO",):
        t = [p["value"] for p in x["properties"] if p["key"] == "GoTerm"][0]
        ev = [p["value"] for p in x["properties"] if p["key"] == "GoEvidenceType"][0]
        if "mito" in t.lower() or t.startswith("C:"):
            print("GO", x["id"], t, "|", ev)
