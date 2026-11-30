#!/usr/bin/env python3
"""ADV-352: write receipt JSONs (prepared; recording is done with fulltext_receipts.py record; the ledger is never hand-edited)."""
import json
import os
import sys

repo, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
ledger = [json.loads(x) for x in open(os.path.join(repo, "disease-models/wwox/registries/fulltext_read_receipts.jsonl"))]
OUT = ["disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv352_dismech_mdt13_sci_20261130/RESULT_ADV352_SCI_20261130.md"]
NR = {k: "not_read" for k in ("abstract", "introduction", "methods", "results", "figures", "tables", "discussion", "limitations", "supplementary")}
T = "2026-11-30T17:00:00Z"


def rec(pmid, doi, cov, depth, kind, loc, fp, basis):
    mine = [x for x in ledger if str((x.get("study_id") or {}).get("pmid")) == pmid]
    nums = [int(x["event_id"].rsplit("-", 1)[1]) for x in mine if x.get("event_id", "").rsplit("-", 1)[-1].isdigit()]
    prior = mine[-1]["event_id"] if mine else None
    n = max(nums + [0]) + 1
    c = dict(NR)
    c.update(cov)
    d = {"record_kind": "contemporaneous_receipt", "event_id": f"FTR-20261130-{pmid}-{n:02d}", "event_at": T, "analysis_at": T[:16] + "Z",
         "analysis_time_precision": "minute", "study_id": {"pmid": pmid, "doi": doi}, "prior_receipt": prior,
         "reread_reason": "new_question_outside_prior_coverage" if prior else "first_read", "evidence_depth": depth, "coverage": c,
         "source_kind": kind, "source_locator": loc, "source_fingerprint": fp,
         "workflow": "ADV-352 SCI check of the external DisMech report MDT_13; context_policy QUESTION_DRIVEN", "evidence_basis": basis, "outputs": OUT}
    with open(os.path.join(out, d["event_id"] + ".json"), "w") as f:
        json.dump(d, f, indent=1, ensure_ascii=False)
        f.write("\n")


PART = "queried_not_full_read"
FT = "files/fulltext/"
rec("32000863", "10.1186/s40478-020-0883-3", {"abstract": "read", "figures": "captions_only"}, PART, "fulltext_local", FT + "PMID32000863_Cheng2020_PMC_r2.xml",
    "792b5b296863674d0295a7dba918ee7c59ade8cdff64ee8ec9d8f01bd12f00f5",
    ["Targeted sentence read: what is measured for GSK3beta, tissue, age, replicate wording.",
     "verbatim_locator [Fig legend] \"Increased activation of GSK3β was determined in the cerebellum, hippocampus and cerebral cortex of Wwox −/− mice at postnatal day 20, as evidenced by dephosphorylation of GSK3β at Ser9.\""])
rec("38719751", "10.26508/lsa.202302423", {"abstract": "read", "results": "read", "methods": "read"}, PART, "fulltext_local", FT + "PMID38719751_PMC11079605_europepmc.xml",
    "ad9ffff71cd03f76e7dc1875e7a4f3649e79040c23f9c41ad9123cfeafa4b297",
    ["Targeted sentence read (not the whole paper, no figure image): cell types, GSK3beta phosphosite, inhibitor and Fbw7 knockdown.",
     "verbatim_locator [Results] \"We found that the knockdown of Fbw7 restored the expression of the cholesterol synthase genes that was decreased by CAP treatment\""])
rec("30919030", "10.1007/s00401-019-01985-2", {"abstract": "read", "results": "read"}, PART, "fulltext_local", FT + "PMID30919030_PMC6570703_europepmc.xml",
    "2fc2021d832a45fa8016961b26cc426b9c4af424f1744cb48fd951e565ea5474",
    ["Targeted sentence read: diet window, process measured, cholesterol statements.",
     "verbatim_locator [Results] \"Plp1tgB and control mice were given a ketogenic diet (KD) or standard a chow diet (SD) between 2 and 12 weeks of age\""])
rec("33962394", "10.18632/aging.202969", {"abstract": "read", "results": "read"}, PART, "fulltext_local", FT + "PMID33962394_PMC8148504_europepmc.xml",
    "44de6af17352e77403a41892959351262195c11d375a98cb8a818d516e24f55b",
    ["Targeted sentence read: what was measured (RNA enrichment, myelin staining at the injured site).",
     "verbatim_locator [Results] \"Based on myelin staining, the myelin sheath area in the SCI_KD group was significantly larger than that in the spinal cord injury with standard diet (SCI_SD) group\""])
rec("37356666", "10.1016/j.jlr.2023.100407", {"abstract": "read", "introduction": "read"}, PART, "fulltext_local", FT + "PMID37356666_PMC10388205_europepmc.xml",
    "7b1dec1501d3fd668d3284c5776cda8c048ecdc1fba621717d8c8ab07d004bc8",
    ["Targeted sentence read: brain evidence in the review.",
     "verbatim_locator [Text] \"it is high in developing brain during the period of myelination and then is much lower in adult brain\""])
ABS = [("19126544", "10.1074/jbc.M807906200"), ("16054087", "10.1016/j.cmet.2005.04.010"), ("26589965", "10.1042/BSR20150234"),
       ("16825193", "10.1074/jbc.M604983200"), ("27385127", "10.1111/jnc.13721"), ("33942715", "10.7554/eLife.60467"),
       ("42684886", "10.1016/j.celrep.2026.117871"), ("26538655", "10.1523/JNEUROSCI.4968-14.2015"), ("40841354", "10.1038/s41467-025-62715-9"),
       ("29472293", "10.1074/jbc.RA117.000741"), ("15791206", "10.1038/sj.emboj.7600633"), ("23000407", "10.1016/j.bbrc.2012.09.076"),
       ("15992942", "10.1016/j.bbaexp.2005.05.006"), ("15784740", "10.1073/pnas.0409184102"), ("42142545", "10.1016/j.jnutbio.2026.110417"),
       ("30733434", "10.1038/s41467-019-08585-4"), ("42157466", "10.1021/acschemneuro.6c00111"), ("24168053", "10.1186/1471-2393-13-198"),
       ("40907095", "10.1016/j.seizure.2025.08.029"), ("40570615", "10.1016/j.pediatrneurol.2025.05.027")]
for p, d in ABS:
    rec(p, d, {"abstract": "read"}, "abstract_only", "abstract", "PubMed record (get_article_metadata, 2026-11-30)", None,
        ["Abstract only, read through the PubMed tool; no file saved and no verbatim locator recorded. Question and use are in RESULT_ADV352."])
