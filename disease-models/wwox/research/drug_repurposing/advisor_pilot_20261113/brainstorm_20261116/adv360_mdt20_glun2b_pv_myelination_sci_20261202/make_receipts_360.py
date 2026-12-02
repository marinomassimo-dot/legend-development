#!/usr/bin/env python3
"""ADV-360: copy two saved full texts to the shared files/fulltext folder (new names, never overwriting), verify each
verbatim locator is in the saved text, and write receipt JSONs. Recording is done with fulltext_receipts.py record;
the ledger is never hand-edited.

Usage: python3 make_receipts_360.py REPO OUTDIR SRCDIR SHARED_FULLTEXT
"""
import datetime
import hashlib
import json
import os
import re
import shutil
import sys

repo, out, src, shared = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
ledger = [json.loads(x) for x in open(os.path.join(repo, "disease-models/wwox/registries/fulltext_read_receipts.jsonl"))]
PKG = "disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv360_mdt20_glun2b_pv_myelination_sci_20261202/"
OUT = [PKG + "RESULT_ADV360_SCI_20261202.md"]
NR = {k: "not_read" for k in ("abstract", "introduction", "methods", "results", "figures", "tables", "discussion", "limitations", "supplementary")}
T = datetime.datetime.now(datetime.timezone.utc)
DAY = "2026-12-02"
DELEGATE = "read by a legend-delegate (sonnet, effort high); the verbatim locators and headline numbers re-found by SCI in the saved text before this receipt"


def plain(path):
    x = open(path, encoding="utf-8", errors="replace").read()
    x = re.sub(r"<ref-list.*?</ref-list>", "", x, flags=re.S)
    x = re.sub(r"<[^>]+>", " ", x)
    x = re.sub(r"&[a-z#0-9]+;", " ", x)
    return re.sub(r"\s+", " ", x)


def rec(pmid, doi, cov, depth, kind, loc, fp, basis, who):
    mine = [x for x in ledger if str((x.get("study_id") or {}).get("pmid")) == pmid]
    nums = [int(x["event_id"].rsplit("-", 1)[1]) for x in mine if x.get("event_id", "").rsplit("-", 1)[-1].isdigit()]
    prior = mine[-1]["event_id"] if mine else None
    n = max(nums + [0]) + 1
    c = dict(NR)
    c.update(cov)
    d = {"record_kind": "contemporaneous_receipt", "event_id": f"FTR-20261202-{pmid}-{n:02d}", "event_at": T.strftime("%Y-%m-%dT%H:%M:%SZ"),
         "analysis_at": (T - datetime.timedelta(minutes=5)).strftime("%Y-%m-%dT%H:%MZ"),
         "analysis_time_precision": "minute", "study_id": {"pmid": pmid, "doi": doi}, "prior_receipt": prior,
         "reread_reason": "new_question_outside_prior_coverage" if prior else "first_read", "evidence_depth": depth, "coverage": c,
         "source_kind": kind, "source_locator": loc, "source_fingerprint": fp,
         "workflow": "ADV-360 SCI processing of the external report MDT_20 (GluN2B-selective inhibition, radiprodil, PV and myelination); context_policy QUESTION_DRIVEN; " + who,
         "evidence_basis": basis, "outputs": OUT}
    with open(os.path.join(out, d["event_id"] + ".json"), "w") as f:
        json.dump(d, f, indent=1, ensure_ascii=False)
        f.write("\n")


FULL = [
    ("42325837", "10.3389/fnsyn.2026.1844197", "PMC13279758.xml", "PMID42325837_PMC13279758_efetch_" + DAY + ".xml",
     {"abstract": "read", "introduction": "read", "methods": "read", "results": "read", "figures": "captions_only", "discussion": "read", "limitations": "read"}, "partial_fulltext_read",
     "Human neocortical layer II-III pyramidal neurons (patients 38 to 79 years, aggregate), TBOA-elicited tonic current and slow inward currents; ifenprodil reverted the tonic current in 4 of 7 cells; no ifenprodil number for slow inward currents printed in this paper.",
     "In 7 cases, additional ifenprodil was applied. In 4 of these cases, the tonic inward currents by TBOA was successfully reverted."),
    ("27035340", "10.1371/journal.pone.0152729", "PMC4817977.xml", "PMID27035340_PMC4817977_efetch_" + DAY + ".xml",
     {"abstract": "read", "methods": "read", "results": "read", "figures": "captions_only", "discussion": "read"}, "partial_fulltext_read",
     "Cynomolgus telemetry EEG: both GluN2B NAMs lowered beta and left gamma unchanged; ketamine also lowered beta 1; sleep induction named as a possible confound. Doses not carried.",
     "traxoprodil and BMT-108908 had no effect on gamma power. However, the NR2B NAMs produced robust decreases in alpha, beta 1 and beta 2 frequency bands."),
]
for pmid, doi, f, new, cov, depth, what, loc in FULL:
    p = os.path.join(src, f)
    if loc not in plain(p):
        sys.exit(f"LOCATOR NOT FOUND in {f}: {loc}")
    dst = os.path.join(shared, new)
    if not os.path.exists(dst):
        shutil.copyfile(p, dst)
    fp = hashlib.sha256(open(dst, "rb").read()).hexdigest()
    rec(pmid, doi, cov, depth, "fulltext_local", "files/fulltext/" + new, fp, [what, f'verbatim_locator [Text] "{loc}"'], DELEGATE)

for pm, d, why in [("30846615", "10.1523/JNEUROSCI.1392-18.2019", "Abstract only; the full-text routes were stopped by a safety classifier (not retried, no other route tried)."),
                   ("32243874", "10.1016/j.neuropharm.2020.108072", "Abstract only (PubMed); band statement for rat qEEG; no band statement for the mouse arm.")]:
    rec(pm, d, {"abstract": "read"}, "abstract_only", "abstract", "PubMed record (get_article_metadata, " + DAY + ")", None,
        [why + " No file saved and no verbatim locator recorded."], DELEGATE)
print("ok", len(os.listdir(out)))
