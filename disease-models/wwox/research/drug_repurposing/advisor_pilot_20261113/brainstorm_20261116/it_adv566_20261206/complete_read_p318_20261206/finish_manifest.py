"""Adds the dependency block and the acquisition recipes (copied from the earlier manifest of the same artefacts, same digests) to the scaffolded manifest."""
import json, sys
mf, old, dep = sys.argv[1:4]
m = json.load(open(mf))
o = json.load(open(old))
d = json.load(open(dep))
rec = {a["path"]: a for a in o["source_artifacts"]}
for a in m["source_artifacts"]:
    r = rec[a["path"]]
    assert r["sha256"] == a["sha256"], a["path"]
    a["acquisition_recipe"] = r["acquisition_recipe"]
m["retraction_check"]["dependencies"] = d
json.dump(m, open(mf, "w"), indent=1, ensure_ascii=False)
open(mf, "a").write("\n")
print("ok")
