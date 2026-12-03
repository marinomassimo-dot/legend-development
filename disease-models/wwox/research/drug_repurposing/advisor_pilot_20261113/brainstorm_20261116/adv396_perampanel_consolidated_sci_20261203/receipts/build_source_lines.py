#!/usr/bin/env python3
"""Build SOURCE_LINES_FOR_READER.md from the tags cited in the ADV-396 addendum.
Stdlib only. Amounts (drug concentrations, doses) are redacted from every copied line.
Usage: python3 -I build_source_lines.py <drug_repurposing dir> <addendum.md> <out.md>"""
import re, sys, os

base, addendum, out = sys.argv[1], sys.argv[2], sys.argv[3]
adv = "advisor_pilot_20261113/brainstorm_20261116/"
files = {
    "K1": "perampanel_20261122/README.md",
    "K2": "perampanel_20261122/clinical_mechanistic_update_20261126.md",
    "K3": "perampanel_ampa_splicing_20261123/README.md",
    "K4": "perampanel_gria2_editing_20261123/README.md",
    "K5": "perampanel_kainate_20261123/README.md",
    "K6": "perampanel_developmental_activity_20261123/README.md",
    "A382r": adv + "adv382_perampanel_ampa_arm_sci_20261203/RESULT_ADV382_SCI_20261203.md",
    "A382a": adv + "adv382_perampanel_ampa_arm_sci_20261203/ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md",
    "A383": adv + "adv383_perampanel_ampa_oligodendrocyte_sci_20261203/RESULT_ADV383_SCI_20261203.md",
    "A384": adv + "perampanel_paediatric_map_sci_20261203/RESULT_ADV384_SCI_20261203.md",
    "A385": adv + "perampanel_open_items_sci_20261203/RESULT_ADV385_SCI_20261203.md",
    "A386": adv + "adv386_perampanel_myelin_reads_design_sci_20261203/RESULT_ADV386_SCI_20261203.md",
}
V = {
    "V1": "Breton 2021 (PMID 34634460, PMC8609180), Europe PMC full-text XML, text search 2026-12-03: \"there were no significant changes in the decay time constant of mEPSCs (S-WT: 5.18 ± 0.78 ms; S-KO: 4.84 ± 1.11 ms; p = 0.2982), indicating no overt change in the proportion of the NMDAR:AMPA response\". Error type not stated in the sentence.",
    "V2": "Digby 2017 (PMID 27838344, PMC5154331), Europe PMC XML, text search 2026-12-03. Fig. 5 legend B: the AMPA-pocket tool \"blocked 80.5% ± 3.9% of the peak current (n = 5)\" (mouse medial entorhinal cortex layer III; error bars in the legends are s.e.m.). Results: the tool \"blocked more than 80% of the synaptically evoked peak inward current in mEC layer III neurons ... and 89% in BC layer V\". Results: Up states \"could still be evoked in the BC following complete blockade of non-NMDA ionotropic glutamate receptors\" with a competitive antagonist; Up states in the BC \"were completely blocked by\" the NMDAR antagonist (0 s, n = 5, p = 0.03).",
    "V3": "PubMed record PMID 32426918 (Wright 2020, DOI 10.1002/acn3.51030, PMC7318092), 2026-12-03. Title: \"Abolishing spontaneous epileptiform activity in human brain tissue through AMPA receptor inhibition.\" Abstract: \"DEC and PER inhibit this epileptiform activity in local field potential recordings as well as excitatory synaptic transmission.\" Tissue resected from children with intractable epilepsy.",
    "V4": "PubMed record PMID 34653311 (Brito da Silva 2022, DOI 10.1002/epi4.12549, PMC9436284), 2026-12-03. Title: \"The AMPA receptor antagonist perampanel suppresses epileptic activity in human focal cortical dysplasia.\" Abstract: \"this effect is due to a reduction in burst firing behavior in human FCD microcircuits.\" Ledger receipt FTR-20261109-34653311-81 (partial full text, Results read as text, no figure image) holds the verbatim locator \"Upon application of perampanel ([amount removed]), ictal events were abolished\".",
    "V5": "DOI to PMID conversion (PubMed tool, 2026-12-03): 10.1002/acn3.51030 = PMID 32426918 = PMC7318092; 10.1002/epi4.12549 = PMID 34653311 = PMC9436284. Two different papers. ADV-382 cites only the second; the SCI_CODEX 2026-11-22 dossier links only the first (DOI 10.1002/acn3.51030).",
    "V6": "Receipt ledger status for PMID 26985043 (the preterm-rabbit paper), run 2026-12-03: empty list (no receipt).",
    "V7": "Receipt FTR-20261126-37329172-01: study_id DOI 10.1002/acn3.51828 and PMID 37329172; evidence_depth partial_fulltext_read; coverage results read, tables read, abstract not_read, figures captions_only; \"Figure image not read.\"",
    "V9": "Search by SCI, 2026-12-03: files-with-match for the strings 8FWW, 9OSF, Asn557, Asp540, N557D, D540N over the result and addendum markdown files of ADV-382, ADV-383, ADV-384, ADV-385 and ADV-386: no file matched (the structural question appears only in the SCI_CODEX clinical update).",
    "V8": "PubMed abstract PMID 28608780 (Kougioumtzidou 2017, DOI 10.7554/eLife.28080), 2026-12-03: \"In both double- and triple-knockouts OP proliferation and number were unchanged but ~25% fewer oligodendrocytes survived in the subcortical white matter during development. ... The oligodendrocyte deficit resulted in ~20% fewer myelin sheaths\".",
}
# lines cited in section 2 of the addendum by "line N" wording rather than by tag
extra = {"A383": "10,11,31-33,36,42,44,46,48,58,85,106,108", "A384": "12,30,57,58,69,99",
         "A382r": "8,33", "A382a": "59,60", "A385": "59", "A386": "9,10,39-42,73,80,122,123"}

txt = open(addendum, encoding="utf8").read()
tags = {}
for m in re.finditer(r"\[([A-Za-z0-9,:\- ]+)\]", txt):
    for part in m.group(1).split(","):
        mm = re.fullmatch(r"([A-Z][A-Za-z0-9]*):(\d+)(?:-(\d+))?", part.strip())
        if mm and mm.group(1) in files:
            tags.setdefault(mm.group(1), set()).update(range(int(mm.group(2)), int(mm.group(3) or mm.group(2)) + 1))
for k, s in extra.items():
    for part in s.split(","):
        a, _, b = part.partition("-")
        tags.setdefault(k, set()).update(range(int(a), int(b or a) + 1))

amount = re.compile(r"(?<![\w.])\d[\d.,]*\s?(?:µM|μM|uM|nM|mM|mg/kg|mg|µg|ng/mL)\b")
link = re.compile(r"\]\(([^)]*)\)")
red = lambda s: link.sub(r"] <link target: \1>", amount.sub("[amount removed]", s))

o = ["# Source lines for the blind reader (ADV-396)\n",
     "\nLines copied verbatim from the cited files, line numbers as in the source file. Drug amounts (any concentration or dose) are replaced by [amount removed]. Tags V1 to V9 are SCI's own source checks of 2026-12-03.\n"]
for tag in sorted(files):
    if tag not in tags:
        continue
    lines = open(os.path.join(base, files[tag]), encoding="utf8").read().split("\n")
    o.append(f"\n## {tag}  ({files[tag].split('/')[-1]})\n\n")
    for n in sorted(tags[tag]):
        if 1 <= n <= len(lines):
            o.append(f"{tag}:{n}  {red(lines[n-1])}\n")
o.append("\n## SCI source checks\n\n")
for k in sorted(V):
    o.append(f"{k}  {V[k]}\n\n")
open(out, "w", encoding="utf8").write("".join(o))
print("line tags:", sum(len(s) for s in tags.values()), sorted(tags))
