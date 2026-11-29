#!/usr/bin/env python3
"""ADV-351: write the receipt JSONs (prepared; the ledger is never hand-edited; recording is done with fulltext_receipts.py record)."""
import json
import os
import sys

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
OUT = ["disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv351_dismech_mdt11_sci_20261129/RESULT_ADV351_SCI_20261129.md"]
NR = {k: "not_read" for k in ("abstract", "introduction", "methods", "results", "figures", "tables", "discussion", "limitations", "supplementary")}


def rec(pmid, doi, n, t, prior, reason, depth, cov, kind, loc, fp, basis):
    c = dict(NR)
    c.update(cov)
    d = {"record_kind": "contemporaneous_receipt", "event_id": f"FTR-20261129-{pmid}-{n}", "event_at": t, "analysis_at": t[:16] + "Z",
         "analysis_time_precision": "minute", "study_id": {"pmid": pmid, "doi": doi}, "prior_receipt": prior, "reread_reason": reason,
         "evidence_depth": depth, "coverage": c, "source_kind": kind, "source_locator": loc, "source_fingerprint": fp,
         "workflow": "ADV-351 SCI check of the external DisMech report MDT_11; context_policy QUESTION_DRIVEN",
         "evidence_basis": basis, "outputs": OUT}
    with open(os.path.join(out, d["event_id"] + ".json"), "w") as f:
        json.dump(d, f, indent=1, ensure_ascii=False)
        f.write("\n")


T = "2026-11-29T22:10:00Z"
rec("42422765", "10.1016/j.omta.2026.201791", "04", T, "FTR-20261128-42422765-03", "new_question_outside_prior_coverage", "queried_not_full_read",
    {"results": "read", "figures": "read", "discussion": "read", "methods": "read", "supplementary": "read"}, "fulltext_local",
    "files/fulltext/PMID42422765_Obeid2026_PMC_r2.xml", "7bea83346b708e541d2c432e5da4029f69673e1abc3c6fe70926ad0e3ec2eef2",
    ["One bounded read (operator lifted the restriction 2026-11-29) for five author questions; Figure 6, supplementary S7 and S8 viewed as images; no fetch, no contact.",
     "verbatim_locator [Discussion] \"While transgene expression was not quantitatively normalized across promoter conditions\"",
     "verbatim_locator [Discussion] \"Therapeutic rescue beyond this early postnatal window was not explored\"",
     "verbatim_locator [Methods] \"Comparisons between two groups were performed using two-tailed unpaired Student’s t tests.\"",
     "verbatim_locator [Methods] \"Data and code availability Not relevant.\""])
rec("33914858", "10.1093/brain/awab174", "44", T, "FTR-20261128-33914858-43", "new_question_outside_prior_coverage", "queried_not_full_read",
    {"methods": "read", "results": "read", "figures": "captions_only"}, "fulltext_local",
    "files/fulltext/PMID33914858_Repudi2021_Brain_operator_supplied.txt", None,
    ["Targeted re-read for the Cre driver of the GEO series GSE158682 and for the co-culture. Question: which driver the neuron-specific deletion uses and whether non-autonomy was tested.",
     "verbatim_locator [Methods] \"Synapsin I-Cre [Stock: 003966, B6.Cg-Tg(Syn1-cre)671Jxm/J]\""])
rec("30046109", "10.1038/s41586-018-0360-3", "67", T, "FTR-20261113-30046109-66", "new_question_outside_prior_coverage", "queried_not_full_read",
    {"results": "read", "methods": "read"}, "fulltext_local", "files/fulltext/PMC6423962_PMID30046109_europepmc_fulltext_2026-11-13.xml",
    "b8ff6a406dd2246698f373701de84b99c632540ab77d43ff99d2f343668ddb85",
    ["String search of the held text for teriflunomide (0 hits), statins and the named compounds; the statin sentence was read. No other coverage added.",
     "verbatim_locator [Results] \"statin drugs and methyl β-cyclodextrin treatment depleted cholesterol levels comparably without enhancing oligodendrocyte formation\""])
ABS = [("14567914", "10.1016/s0092-8674(03)00810-9"), ("38232534", "10.1016/j.intimp.2023.111481"), ("42684886", "10.1016/j.celrep.2026.117871"),
       ("34642237", "10.1212/NXI.0000000000001091"), ("35128409", "10.1039/d1cb00145k"), ("15082708", "10.1074/jbc.M313505200"),
       ("32602556", "10.1111/jnc.15113"), ("41785450", "10.1042/CS20258150")]
for p, d in ABS:
    rec(p, d, "01", T, None, "first_read", "abstract_only", {"abstract": "read"}, "abstract", "PubMed record (get_article_metadata, 2026-11-29)", None,
        ["Abstract only, read through the PubMed tool to check how the external report MDT_11 uses the citation; no file saved and no verbatim locator recorded "
         "(the question was the direction of the claim, answered in RESULT_ADV351 section 3, B1). Held-in-LEGEND status was resolved by PMID, DOI, PMC id and title first."])
