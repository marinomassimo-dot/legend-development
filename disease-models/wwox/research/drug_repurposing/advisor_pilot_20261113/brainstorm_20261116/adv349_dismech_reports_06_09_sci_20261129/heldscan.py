import json
import os
import re
import subprocess

TMP = "/home/desktop/.claude/jobs/b2f62ba4/tmp/adv349/"
REPO = "/home/desktop/legend-development/.claude/worktrees/sci_bo_20261129"
CACHE = "/home/desktop/legend-development/files/fulltext/"
res = json.load(open(TMP + "resolved.json"))
cache_names = os.listdir(CACHE) if os.path.isdir(CACHE) else []


def gitgrep(term):
    p = subprocess.run(
        ["git", "grep", "-l", "-i", "-F", term, "--", ".", ":!disease-models/wwox/registries/paper_registry_current.md",
         ":!disease-models/wwox/registries/literature_tracking_log_current.md", ":!*/view/*"],
        cwd=REPO, capture_output=True, text=True)
    return [l for l in p.stdout.split("\n") if l]


out = []
for r in res:
    pmid = r["pmid"]
    hits = {}
    hits["pmid"] = gitgrep(pmid)
    hits["doi"] = gitgrep(r["doi"]) if r["doi"] else []
    hits["pmc"] = gitgrep(r["pmcid"]) if r["pmcid"] else []
    t = r["title"].strip().rstrip(".")
    key = t[:55]
    hits["title"] = gitgrep(key) if len(key) > 25 else []
    cache = [n for n in cache_names if pmid in n or (r["pmcid"] and r["pmcid"] in n) or (r["doi"] and r["doi"].replace("/", "_") in n)]
    out.append(
        {
            "pmid": pmid,
            "in_reports": r["in_reports"],
            "tracked_by_pmid_report": r["tracked_by_pmid"],
            "first": r["first"],
            "year": r["year"],
            "doi": r["doi"],
            "pmcid": r["pmcid"],
            "isOA": r["isOA"],
            "n_pmid": len(hits["pmid"]),
            "n_doi": len(hits["doi"]),
            "n_pmc": len(hits["pmc"]),
            "n_title": len(hits["title"]),
            "cache_files": len(cache),
            "extra_files_by_doi_pmc_title": sorted(set(hits["doi"] + hits["pmc"] + hits["title"]) - set(hits["pmid"]))[:3],
            "title": r["title"][:90],
        }
    )
json.dump(out, open(TMP + "heldscan.json", "w"), indent=1)
with open(TMP + "heldscan.tsv", "w") as f:
    cols = ["pmid", "in_reports", "tracked_by_pmid_report", "n_pmid", "n_doi", "n_pmc", "n_title", "cache_files", "isOA", "pmcid", "doi", "first", "year", "title"]
    f.write("\t".join(cols) + "\n")
    for o in out:
        f.write("\t".join(str(o[c]) for c in cols) + "\n")
zero = [o for o in out if o["n_pmid"] == 0]
print("zero by pmid:", len(zero))
print("of which found by doi/pmc/title/cache:", sum(1 for o in zero if o["n_doi"] or o["n_pmc"] or o["n_title"] or o["cache_files"]))
