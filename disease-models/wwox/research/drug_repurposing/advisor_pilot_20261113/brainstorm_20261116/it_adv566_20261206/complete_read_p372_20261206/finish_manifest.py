"""Adds acquisition recipes and the carried dependency block to the scaffolded manifest.
Usage: python3 -I finish_manifest.py <manifest> <earlier manifest>"""
import json, sys
mf, old = sys.argv[1:3]
m = json.load(open(mf)); o = json.load(open(old))
ZIP = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9739312/supplementaryFiles"
PDF = "files/fulltext/PMID36498839_assets/ijms-1941526-supplementary.pdf"
oldrec = {a["path"]: a for a in o["source_artifacts"]}
for a in m["source_artifacts"]:
    p = a["path"]
    if p.endswith("_Lin2022_PMC.xml"):
        r = oldrec[p]
        assert r["sha256"] == a["sha256"], p
        a["acquisition_recipe"] = r["acquisition_recipe"]
    elif "/supp_pages/" in p:
        a["acquisition_recipe"] = {"derived": True, "derived_from": PDF,
            "extractor": {"name": "poppler pdftoppm", "version": "24.02.0", "call": "pdftoppm -r 80 -jpeg <pdf> supp_pages/s", "join": ""},
            "acquired_on": "2026-12-06", "result_sha256": a["sha256"]}
    else:
        tier = "europepmc_rest_supplementaryfiles_zip" if p.endswith(".jpg") else "europepmc_rest_supplementaryfiles_zip_nested_s001"
        a["acquisition_recipe"] = {"resolved_url": ZIP, "http_method": "GET", "tier": tier,
            "user_agent_policy": "identified", "acquired_on": "2026-12-06", "derived": False, "result_sha256": a["sha256"]}
m["retraction_check"]["dependencies"] = o["retraction_check"]["dependencies"]
json.dump(m, open(mf, "w"), indent=1, ensure_ascii=False); open(mf, "a").write("\n")
print("ok", len(m["source_artifacts"]))
