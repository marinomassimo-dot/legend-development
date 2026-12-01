#!/usr/bin/env python3
"""ADV-355: copy the saved sources to the shared files/fulltext folder (new names, never overwriting),
verify each verbatim locator is in the saved text, and write receipt JSONs (recording is done with
fulltext_receipts.py record; the ledger is never hand-edited).

Usage: python3 make_receipts_355.py REPO OUTDIR SRCDIR SHARED_FULLTEXT
SRCDIR holds the saved texts (PMC efetch XML, or the PMC page saved as HTML). The file for 40994429 is already in SHARED_FULLTEXT.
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
PKG = "disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv355_dismech_mdt17_sci_20261201/"
OUT = [PKG + "RESULT_ADV355_SCI_20261201.md"]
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


def rec(pmid, doi, cov, depth, kind, loc, fp, basis, who):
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
         "workflow": "ADV-355 SCI check of the external DisMech report MDT_17 (radiprodil and the GluN2B NAM class); context_policy QUESTION_DRIVEN; " + who, "evidence_basis": basis, "outputs": OUT}
    with open(os.path.join(out, d["event_id"] + ".json"), "w") as f:
        json.dump(d, f, indent=1, ensure_ascii=False)
        f.write("\n")


DELEGATE = "read by a legend-delegate (sonnet, effort high); every verbatim locator and every headline number re-found by SCI in the saved text before this receipt"
SELF = "read by SCI"
PART = "partial_fulltext_read"
QRY = "queried_not_full_read"
FULL = [
    # pmid, doi, srcfile, newname, coverage, depth, who, what, locator
    ("32106360", "10.1002/acn3.50998", "PMC7085998.xml", "PMID32106360_PMC7085998_efetch_" + DAY + ".xml",
     {"abstract": "read", "introduction": "read", "results": "read", "tables": "read", "figures": "captions_only", "discussion": "read"}, PART, DELEGATE,
     "Preparations (adult mouse audiogenic and 6 Hz; Wistar rat PN7, PN12, PN70 pentylenetetrazole), open-label phase 1b of three infants, who judged response, modelled versus measured occupancy.",
     "Radiprodil showed dose‐dependent protective effects against the tonic phase of generalized seizures only in PN7 and PN12"),
    ("40931040", "10.1038/s41401-025-01643-2", "PMC12633600.xml", "PMID40931040_PMC12633600_efetch_" + DAY + ".xml",
     {"abstract": "read", "introduction": "read", "methods": "read", "results": "read", "figures": "captions_only", "discussion": "read"}, PART, DELEGATE,
     "GluN2A modulator MPX-004 only (no GluN2B compound tested); adult mouse prefrontal cortex; native NMDAR-EPSC fraction in PV and SST cells; n per arm.",
     "over 80% inhibition of both GluN1/2 A and GluN1/2 A/2B responses"),
    ("35001412", "10.1111/bcp.15225", "PMC9305210.xml", "PMID35001412_PMC9305210_efetch_" + DAY + ".xml",
     {"abstract": "read", "introduction": "read", "methods": "read", "results": "read", "tables": "read", "figures": "captions_only", "discussion": "read"}, PART, DELEGATE,
     "Plasma 24S-hydroxycholesterol in healthy adult volunteers: compartment, population, number randomised, range of percentage reduction; nothing measured in brain or CSF.",
     "AUEC24 ranged from 46.82% to 62.66%"),
]
for pmid, doi, f, new, cov, depth, who, what, loc in FULL:
    p = os.path.join(src, f)
    if loc not in plain(p):
        sys.exit(f"LOCATOR NOT FOUND in {f}: {loc}")
    dst = os.path.join(shared, new)
    if not os.path.exists(dst):
        shutil.copyfile(p, dst)
    fp = hashlib.sha256(open(dst, "rb").read()).hexdigest()
    rec(pmid, doi, cov, depth, "fulltext_local", "files/fulltext/" + new, fp, [what, f'verbatim_locator [Text] "{loc}"'], who)

# own reads
own = [
    ("24391468", "10.1371/journal.pbio.1001743", os.path.join(src, "24391468.html"), "PMID24391468_PMC3876980_pmcpage_" + DAY + ".html",
     {"results": "read", "methods": "read", "figures": "captions_only"}, QRY, SELF,
     "Targeted read: rat dorsal root ganglion and OPC cocultures, MK-801 block with and without neuregulin, subunits found in the cocultures, adult-rat remyelination lesion; no GluN2B-selective agent used.",
     "In NRG+MK-801, myelination was reduced to only 25% of the level seen in control conditions in the absence of NRG"),
]
for pmid, doi, p, new, cov, depth, who, what, loc in own:
    if loc not in plain(p):
        sys.exit(f"LOCATOR NOT FOUND in {p}: {loc}")
    dst = os.path.join(shared, new)
    if not os.path.exists(dst):
        shutil.copyfile(p, dst)
    fp = hashlib.sha256(open(dst, "rb").read()).hexdigest()
    rec(pmid, doi, cov, depth, "fulltext_local", "files/fulltext/" + new, fp, [what, f'verbatim_locator [Text] "{loc}"'], who)

# 40994429: file already held (ADV-272 page); targeted re-read of Table 1 and the triheteromer paragraph
p = os.path.join(shared, "PMID40994429_ADV272_PMC12677382_pmcpage_20261125.html")
loc = "the potency and extent of inhibition are reduced in triheteromeric assemblies compared with diheteromeric NMDARs that contain two copies of GluN2B."
if loc not in plain(p):
    sys.exit("LOCATOR NOT FOUND in 40994429 page")
fp = hashlib.sha256(open(p, "rb").read()).hexdigest()
rec("40994429", "10.1093/brain/awaf355", {"abstract": "read", "methods": "read", "results": "read", "tables": "read", "discussion": "read", "figures": "captions_only"}, PART, "fulltext_local",
    "files/fulltext/PMID40994429_ADV272_PMC12677382_pmcpage_20261125.html", fp,
    ["Targeted re-read of Table 1 (IC50, Hill slope, maximum inhibition, number of oocytes), the triheteromer and kinetics paragraphs and the Discussion on interneurons.",
     f'verbatim_locator [Text] "{loc}"'], SELF)

ABS = [("32822519", "10.1111/bcp.14528"), ("38529699", "10.1111/bph.16361"), ("16155008", "10.1074/jbc.M502699200"), ("30176218", "10.1016/j.yexcr.2018.08.033"),
       ("16300633", "10.1111/j.1471-4159.2005.03543.x"), ("22238099", "10.1523/JNEUROSCI.4073-11.2012"), ("26482736", "10.1007/s00406-015-0649-2"),
       ("19250336", "10.1111/j.1471-4159.2009.06009.x"), ("42596612", "10.1111/bph.70630")]
for pm, d in ABS:
    rec(pm, d, {"abstract": "read"}, "abstract_only", "abstract", "PubMed record (get_article_metadata, " + DAY + ")", None,
        ["Abstract only, read through the PubMed tool" + ("" if pm == "42596612" else " by a delegate") + "; the full-text route failed, was not attempted or is subscription-only (see RESULT_ADV355 section 9); no file saved and no verbatim locator recorded."],
        SELF if pm == "42596612" else DELEGATE)
print("ok", len(os.listdir(out)))
