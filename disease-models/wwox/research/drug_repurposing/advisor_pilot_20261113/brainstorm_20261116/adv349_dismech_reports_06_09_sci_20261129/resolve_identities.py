import csv
import json
import re
import subprocess
import sys
import time
import urllib.request

TMP = "/home/desktop/.claude/jobs/b2f62ba4/tmp/adv349/"
SRC = "/home/desktop/legend-development/files/coordination/adv-codex-loop/mdt_20261129/COVERAGE_BY_PMID_MDT06_09.tsv"
REPO = "/home/desktop/legend-development/.claude/worktrees/sci_bo_20261129"
rows = list(csv.DictReader(open(SRC), delimiter="\t"))
out = []
for r in rows:
    pmid = r["pmid"]
    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:%s%%20AND%%20SRC:MED&format=json&resultType=core" % pmid
    try:
        d = json.load(urllib.request.urlopen(url, timeout=30))
        x = d["resultList"]["result"][0]
    except Exception as e:
        out.append({"pmid": pmid, "err": str(e)})
        continue
    out.append(
        {
            "pmid": pmid,
            "in_reports": r["in_reports"],
            "tracked_by_pmid": r["tracked_files"],
            "doi": x.get("doi", ""),
            "pmcid": x.get("pmcid", ""),
            "title": re.sub(r"<[^>]+>", "", x.get("title", "")),
            "first": (x.get("authorList", {}).get("author", [{}])[0].get("lastName", "")),
            "year": x.get("pubYear", ""),
            "journal": x.get("journalTitle", ""),
            "isOA": x.get("isOpenAccess", ""),
        }
    )
    time.sleep(0.15)
json.dump(out, open(TMP + "resolved.json", "w"), indent=1)
print(len(out), "resolved;", sum(1 for o in out if "err" in o), "errors")
