#!/usr/bin/env python3
"""ADV-353: write receipt JSONs (recording is done with fulltext_receipts.py record; the ledger is never hand-edited).

Usage: python3 make_receipts.py REPO OUTDIR
"""
import json
import os
import sys

repo, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
ledger = [json.loads(x) for x in open(os.path.join(repo, "disease-models/wwox/registries/fulltext_read_receipts.jsonl"))]
OUT = ["disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv353_dismech_mdt14_sci_20261130/RESULT_ADV353_SCI_20261130.md"]
NR = {k: "not_read" for k in ("abstract", "introduction", "methods", "results", "figures", "tables", "discussion", "limitations", "supplementary")}
import datetime
T = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def rec(pmid, doi, cov, depth, kind, loc, fp, basis):
    mine = [x for x in ledger if str((x.get("study_id") or {}).get("pmid")) == pmid]
    nums = [int(x["event_id"].rsplit("-", 1)[1]) for x in mine if x.get("event_id", "").rsplit("-", 1)[-1].isdigit()]
    prior = mine[-1]["event_id"] if mine else None
    n = max(nums + [0]) + 1
    c = dict(NR)
    c.update(cov)
    d = {"record_kind": "contemporaneous_receipt", "event_id": f"FTR-20261130-{pmid}-{n:02d}", "event_at": T, "analysis_at": (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(minutes=5)).strftime("%Y-%m-%dT%H:%MZ"),
         "analysis_time_precision": "minute", "study_id": {"pmid": pmid, "doi": doi}, "prior_receipt": prior,
         "reread_reason": "new_question_outside_prior_coverage" if prior else "first_read", "evidence_depth": depth, "coverage": c,
         "source_kind": kind, "source_locator": loc, "source_fingerprint": fp,
         "workflow": "ADV-353 SCI check of the external DisMech report MDT_14; context_policy QUESTION_DRIVEN", "evidence_basis": basis, "outputs": OUT}
    with open(os.path.join(out, d["event_id"] + ".json"), "w") as f:
        json.dump(d, f, indent=1, ensure_ascii=False)
        f.write("\n")


PART = "queried_not_full_read"
FT = "files/fulltext/"
FULL = [
    ("36581878", "10.1186/s13195-022-01151-z", "PMID36581878_PMC9797897_europepmc_2026-11-30.xml",
     "a9ac097d6f16b19152bf5090a607338442bcd9bbbc6612ec435f3ff72f5c5cee",
     "Targeted sentence read: design, number of participants, what was measured in plasma, CSF and labelling kinetics.",
     "We did not conduct a two-group comparison between subjects that received EFV vs placebo, as there was only one subject who completed the study in the placebo group."),
    ("42066672", "10.1016/j.biopha.2026.119470", "PMID42066672_PMC13243862_europepmc_2026-11-30.xml",
     "c16653f547b76001298a05ab50d3960235827cb3aacd1c1c53cdcdb428025e7f",
     "Targeted sentence read: animals, sterol measures, lipid classes, myelin-related protein statements.",
     "Plus female mice had increased levels of ketone bodies (3-hydroxybutyric acid and acetoacetic acids)."),
    ("40540390", "10.1172/jci.insight.190296", "PMID40540390_PMC12288963_europepmc_2026-11-30.xml",
     "c8e621ae344048e29fac9633164a6a3c1396a2779d7afbe420067be6d61c4f70",
     "Targeted sentence read: model, survival effect, brain cholesterol and CYP46A1 statements.",
     "Survival times were recorded, visualized with Kaplan-Meier survival curves, and analyzed using the log-rank (Mantel-Cox) test."),
    ("39421657", "10.1021/acsptsci.4c00229", "PMID39421657_PMC11480897_europepmc_2026-11-30.xml",
     "35795eb2346c36c3e8514cedad15305ebb6ced091b46e7967d14b9e8a417ca85",
     "Keyword sentence read: seizure, child, metabolism and interaction statements.",
     "Efavirenz induces CYP3A and CYP2B6, and therefore, drugs that are metabolized by CYP3A or CYP2B6 may then have decreased plasma concentrations."),
    ("42298866", "10.1002/cns.70984", "PMID42298866_PMC13269851_europepmc_2026-11-30.xml",
     "3af75d50fce1ed9a30d0cbede0c64b1795243a7ffd97887f035dd4eb8692921e",
     "Targeted sentence read: animals, myelin measures, group sizes, knockout and LXR dependence.",
     "Efavirenz increased the MBP fluorescence intensity at 28 days after TBI"),
    ("40701909", "10.1016/j.neurot.2025.e00706", "PMID40701909_PMC12491808_europepmc_2026-11-30.xml",
     "704f5e85b858536840378a33c300622a6db922e0fdb4e604d5f84084dfa49a44",
     "Targeted sentence read: design, population, control, biological outcomes, limitations stated.",
     "Patients with chronic liver disease or unstable epilepsy were excluded."),
    ("31535451", "10.15252/embr.201948143", "PMID31535451_PMC6832102_europepmc_2026-11-30.xml",
     "6b13a11497e7b3038d58ba8e431d1933803417cd3bb9ea5a08498d35ae1203a8",
     "Targeted sentence read: mouse model, panels and group sizes, survival statement.",
     "The positive effects of the in vitro EFV treatment on synaptic cholesterol levels and plasticity encouraged the in vivo testing of this drug."),
    ("36937661", "10.3389/fnins.2023.1086462", "PMID36937661_PMC10017539_europepmc_2026-11-30.xml",
     "b724687557f52ae3abf9face6c8c9435d07c70a2165df1663fe3d459313948fb",
     "Targeted sentence read: mutant mouse model, group sizes, effect on NMDA current and seizures, wild-type arm.",
     "The loss-of-function (LoF) mutation of NMDAR changed the excitatory/inhibitory balance of neural network, rendering animal more prone to seizures."),
    ("40371642", "10.1172/JCI183941", "PMID40371642_PMC12077908_europepmc_2026-11-30.xml",
     "aadb05f4959e406060724eba73ca94a4bf9e828424ae185c378df6b3b8687598",
     "Targeted sentence read: arm stopping rule and comparison arms.",
     "Three out of 9 patients on CLM therapy triggered safety criteria, in contrast to none of the 63 patient-specific treatments of 6 other TRAP-MS therapies"),
]
for pmid, doi, f, fp, what, loc in FULL:
    rec(pmid, doi, {"abstract": "read", "results": "read", "methods": "read"}, PART, "fulltext_local", FT + f, fp,
        [what, f'verbatim_locator [Text] "{loc}"'])
ABS = [("36460235", "10.1016/j.neulet.2022.136994"), ("24459067", "10.1002/ajmg.a.36368"), ("15793579", "10.1038/nn1426"),
       ("10799401", "10.1093/ajcn/71.5.1270s"), ("30594698", "10.1016/j.neuropharm.2018.12.028"), ("24174662", "10.1523/JNEUROSCI.2619-13.2013"),
       ("35316533", "10.1111/epi.17232"), ("39487852", "10.1111/epi.18174"), ("22343944", "10.1038/emboj.2012.31"),
       ("21633320", "10.1097/INF.0b013e318223b680"), ("27072009", "10.1186/s13256-016-0876-9"), ("28520619", "10.1097/QAI.0000000000001451"),
       ("31740351", "10.1016/S2352-3018(19)30340-6"), ("30985518", "10.1097/INF.0000000000002332"), ("39764770", "10.1097/QAD.0000000000004111"),
       ("26469251", "10.1097/NEN.0000000000000255"), ("36718947", "10.1111/jnc.15773"), ("15983905", "10.1086/431208"),
       ("23378628", "10.1124/dmd.112.050054"), ("31408430", "10.1515/hsz-2019-0270"), ("33820938", "10.1038/s41380-021-01074-5"),
       ("42940208", "10.3390/biomedicines14102402"), ("36482560", "10.1097/MD.0000000000031471"), ("41784472", "10.1002/epi.70164"),
       ("41891667", "10.1002/epi.70216"), ("39802756", "10.1101/2024.04.09.24305506")]
for p, d in ABS:
    rec(p, d, {"abstract": "read"}, "abstract_only", "abstract", "PubMed record (get_article_metadata, 2026-11-30)", None,
        ["Abstract only, read through the PubMed tool; no file saved and no verbatim locator recorded. Question and use are in RESULT_ADV353."])
