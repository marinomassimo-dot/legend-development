import json, sys, urllib.request, os, collections
# usage: python3 -I dataset_meta.py collections.json groupsdir outfile
cj, gd, out = sys.argv[1:4]
cols = json.load(open(cj))
ds2col = {}
for c in cols:
    for ds in c["datasets"]:
        ds2col[ds["dataset_id"]] = (c["collection_id"], c["name"], c.get("doi"), c.get("publisher_metadata", {}) or {})
res = {}
for f in sorted(os.listdir(gd)):
    g = f[len("ids_"):-4]
    ids = open(os.path.join(gd, f)).read().split(",")
    stages = collections.Counter(); titles = set(); cells = 0; donors = set(); ok = 0; fail = 0; sus = collections.Counter(); assays = collections.Counter()
    for i in ids:
        cid, name, doi, pm = ds2col[i]
        url = f"https://api.cellxgene.cziscience.com/curation/v1/collections/{cid}/datasets/{i}"
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                d = json.load(r)
            ok += 1
        except Exception as e:
            fail += 1
            continue
        cells += d.get("cell_count") or 0
        for s in d.get("development_stage", []):
            stages[s["label"]] += 1
        for s in d.get("assay", []):
            assays[s["label"]] += 1
        titles.add(d.get("title"))
        for x in d.get("donor_id", []) or []:
            donors.add(x)
        sus[d.get("suspension_type", [""])[0] if d.get("suspension_type") else ""] += 1
        collname = name
        collpm = (doi, (pm or {}).get("journal"), (pm or {}).get("published_year"), (pm.get("authors") or [{}])[0].get("family") if pm and pm.get("authors") else None)
    res[g] = {"datasets_ok": ok, "datasets_fail": fail, "cells_total_in_datasets": cells, "n_donor_ids": len(donors),
              "stages": dict(stages), "assays": dict(assays), "suspension": dict(sus), "collection": collname, "collection_ref": collpm,
              "titles": sorted(t for t in titles if t)[:5]}
json.dump(res, open(out, "w"), indent=1)
for g, v in res.items():
    print(g, json.dumps(v)[:700])
