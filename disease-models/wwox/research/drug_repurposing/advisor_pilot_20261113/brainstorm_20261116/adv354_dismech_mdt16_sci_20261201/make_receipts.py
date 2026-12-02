#!/usr/bin/env python3
"""ADV-354: copy the saved sources to the shared files/fulltext folder (new names, never overwriting),
verify each verbatim locator is in the saved text, and write receipt JSONs (recording is done with
fulltext_receipts.py record; the ledger is never hand-edited).

Usage: python3 make_receipts_354.py REPO OUTDIR SRCDIR SHARED_FULLTEXT
"""
import datetime
import hashlib
import html
import json
import os
import re
import shutil
import sys

repo, out, src, shared = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
ledger = [json.loads(x) for x in open(os.path.join(repo, "disease-models/wwox/registries/fulltext_read_receipts.jsonl"))]
PKG = "disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv354_dismech_mdt16_sci_20261201/"
OUT = [PKG + "RESULT_ADV354_SCI_20261201.md"]
NR = {k: "not_read" for k in ("abstract", "introduction", "methods", "results", "figures", "tables", "discussion", "limitations", "supplementary")}
T = datetime.datetime.now(datetime.timezone.utc)
DAY = "2026-12-01"


def plain(path):
    x = open(path, encoding="utf-8", errors="replace").read()
    x = re.sub(r"<ref-list.*?</ref-list>", "", x, flags=re.S)
    x = re.sub(r"<script.*?</script>|<style.*?</style>", "", x, flags=re.S)
    x = re.sub(r"<(/?)(p|sec|title|caption|tr|row|table-wrap|label|div|li|h\d)\b[^>]*>", " ", x)
    x = re.sub(r"<[^>]+>", "", x)
    x = html.unescape(x)
    return re.sub(r"\s+", " ", x)


def rec(pmid, doi, cov, depth, kind, loc, fp, basis):
    mine = [x for x in ledger if str((x.get("study_id") or {}).get("pmid")) == pmid]
    nums = [int(x["event_id"].rsplit("-", 1)[1]) for x in mine if x.get("event_id", "").rsplit("-", 1)[-1].isdigit()]
    prior = mine[-1]["event_id"] if mine else None
    n = max(nums + [0]) + 1
    c = dict(NR)
    c.update(cov)
    d = {"record_kind": "contemporaneous_receipt", "event_id": f"FTR-20261201-{pmid}-{n:02d}", "event_at": T.strftime("%Y-%m-%dT%H:%M:%SZ"),
         "analysis_at": (T - datetime.timedelta(minutes=5)).strftime("%Y-%m-%dT%H:%MZ"),
         "analysis_time_precision": "minute", "study_id": {"pmid": pmid, "doi": doi}, "prior_receipt": prior,
         "reread_reason": "new_question_outside_prior_coverage" if prior else "first_read", "evidence_depth": depth, "coverage": c,
         "source_kind": kind, "source_locator": loc, "source_fingerprint": fp,
         "workflow": "ADV-354 SCI check of the external DisMech report MDT_16; context_policy QUESTION_DRIVEN", "evidence_basis": basis, "outputs": OUT}
    with open(os.path.join(out, d["event_id"] + ".json"), "w") as f:
        json.dump(d, f, indent=1, ensure_ascii=False)
        f.write("\n")


FULL = [
    # pmid, doi, srcfile, newname, what, verbatim locator
    ("24174662", "10.1523/JNEUROSCI.2619-13.2013", "pmc24174662.html", "PMID24174662_PMC3812502_pmcpage_" + DAY + ".html",
     "Targeted read of the PMC article page (one plain request): preparations, EC50, subunit tests, brain-pool statement, synthetic analogues.",
     "EC50 estimates were 0.11 μm for SGE-201 (N = 7 cells), and 1.2 μm for 24(S)-HC (N = 5 cells)."),
    ("30594698", "10.1016/j.neuropharm.2018.12.028", "30594698_PMC6424632.xml", "PMID30594698_PMC6424632_efetch_" + DAY + ".xml",
     "Targeted read: mouse age and sex, tonic and evoked NMDA current, GluN2A and GluN2B antagonists, knockout and parvalbumin interneuron arms.",
     "1 μM 24HC significantly increased the Itonic of APV-sensitive INMDA to 220 % of control level"),
    ("24878244", "10.1016/j.neuropharm.2014.05.027", "24878244_PMC4107067.xml", "PMID24878244_PMC4107067_efetch_" + DAY + ".xml",
     "Targeted read: preparations, 25-hydroxycholesterol effect alone, occlusion, non-competitive profile, enantioselectivity, brain concentrations cited.",
     "we observed a suppressed maximal response to SGE201, reflecting non-competitive inhibition"),
    ("41162707", "10.1038/s41586-025-09695-4", "41162707_PMC12951714.xml", "PMID41162707_PMC12951714_efetch_" + DAY + ".xml",
     "Targeted read: recombinant receptor, 24S-HC pocket in GluN2B, overlap with pregnenolone-sulphate site.",
     "binds to a juxtamembrane pocket in the GluN2B subunit and stabilizes the fully open-gate conformation"),
    ("39224978", "10.1161/STROKEAHA.124.047803", "39224978_PMC11421972.xml", "PMID39224978_PMC11421972_efetch_" + DAY + ".xml",
     "Targeted read: preparation and the single-concentration anchor quoted by the report.",
     "At 10 μM, it dramatically increases the steady-state currents by 51% and slightly increases the peak currents by 20%."),
    ("39963730", "10.1111/epi.18287", "39963730_PMC12097479.xml", "PMID39963730_PMC12097479_efetch_" + DAY + ".xml",
     "Targeted read: abstract, key points and the three proposed mechanisms; authors are company-affiliated.",
     "The data support three potential mechanisms of action"),
    ("41784472", "10.1002/epi.70164", "41784472_PMC13285253.xml", "PMID41784472_PMC13285253_efetch_" + DAY + ".xml",
     "Targeted read: design, numbers randomised, primary endpoint and result, responder analysis, plasma 24HC statement.",
     "a difference of −15.64% (p = .061)"),
    ("41891667", "10.1002/epi.70216", "41891667_PMC13360899.xml", "PMID41891667_PMC13360899_efetch_" + DAY + ".xml",
     "Targeted read: primary endpoint and result, plasma 24HC fall, discussion statement on children.",
     "The difference in median change from baseline in MMD seizure frequency for soticlestat versus placebo was −1.17% (p = .785)"),
    ("34634460", "10.1016/j.nbd.2021.105529", "34634460_PMC8609180.xml", "PMID34634460_PMC8609180_efetch_" + DAY + ".xml",
     "Targeted read: age, genotype, slice and animal counts for bursting, D-APV and carbenoxolone arms.",
     "36 of n = 42 slices from 24 S-KO mice"),
    ("32661514", "10.1093/braincomms/fcaa043", "32661514_PMC7357967.xml", "PMID32661514_PMC7357967_efetch_" + DAY + ".xml",
     "Targeted read: synaptosomal fractions in efavirenz-treated 5XFAD and 9-month Cyp46a1-null mice.",
     "Synaptosomal fractions from the brain of efavirenz-treated 5XFAD mice had essentially unchanged cholesterol levels as compared to control 5XFAD mice."),
    ("26831894", "10.1186/s12879-016-1381-x", "26831894_PMC4735961.xml", "PMID26831894_PMC4735961_efetch_" + DAY + ".xml",
     "Targeted read: four children, ages, presentation, CYP2B6 variants, outcome on stopping.",
     "All abnormal central nervous system manifestations abated after efavirenz discontinuation."),
    ("21633320", "10.1097/INF.0b013e318223b680", "21633320_PMC3278073.xml", "PMID21633320_PMC3278073_efetch_" + DAY + ".xml",
     "Targeted read: age, timing, genotype, outcome on stopping.",
     "The child was homozygous for the CYP2B6–516T/T genotype, which is associated with poor efavirenz clearance."),
]
PART = "queried_not_full_read"
for pmid, doi, f, new, what, loc in FULL:
    p = os.path.join(src, f)
    if loc not in plain(p):
        sys.exit(f"LOCATOR NOT FOUND in {f}: {loc}")
    dst = os.path.join(shared, new)
    if not os.path.exists(dst):
        shutil.copyfile(p, dst)
    fp = hashlib.sha256(open(dst, "rb").read()).hexdigest()
    rec(pmid, doi, {"abstract": "read", "results": "read", "methods": "read"}, PART, "fulltext_local", "files/fulltext/" + new, fp,
        [what, f'verbatim_locator [Text] "{loc}"'])
ABS = [("35932989", "10.1016/j.nbd.2022.105835"), ("37011526", "10.1016/j.yebeh.2023.109173"), ("12810827", "10.1194/jlr.M300164-JLR200"),
       ("25377730", "10.1111/bph.13007")]
for p, d in ABS:
    rec(p, d, {"abstract": "read"}, "abstract_only", "abstract", "PubMed record (get_article_metadata, " + DAY + ")", None,
        ["Abstract only, read through the PubMed tool; no file saved and no verbatim locator recorded. Question and use are in RESULT_ADV354."])
print("ok", len(os.listdir(out)))
