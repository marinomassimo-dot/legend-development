#!/usr/bin/env python3
"""ADV-450: apply the repairs that follow from delegate_blind/output/BLIND_READER_REPORT.md to the map.

Usage: python3 -I apply_blind_repairs.py
Each pair is (old text, new text); a pair whose old text is not found is reported, not skipped silently.
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
P = os.path.join(ROOT, "MAP_GENERIC_CAPABILITY_ADV450_20261204.md")
t = open(P, encoding="utf-8").read()
PAIRS = [
    # BLOCKING: Rauch gap contradicted by the cited line
    ("patient lines (not isogenic)", "patient-derived lines; the sentence read also names a CRISPR-corrected isogenic line; recording platform not confirmed"),
    # Aicardi prose
    ("Most antagonist sentences use NBQX or CNQX **to isolate inhibitory currents** (e.g. Macdonald 2020, Aicardi 2022, Strauss 2022, Kovermann 2026)",
     "Most antagonist sentences use NBQX or CNQX **as a tool**: to isolate inhibitory currents (Macdonald 2020, Strauss 2022, Kovermann 2026) or to separate non-synaptic from synaptic field components (Aicardi 2022)"),
    ("AMPAR antagonist used to isolate mIPSCs or to separate synaptic and non-synaptic field components", "AMPAR antagonist used to isolate mIPSCs (Qu) or to separate non-synaptic and synaptic field components at the end of experiments (Zironi)"),
    # Kettenmann
    ("string hit in the pool, the body returned none of the age, antagonist or route strings, abstract not read",
     "string hit in the pool; the screen returned one age string (mice of 4 to 8 weeks, i.e. adult) and antagonist-string hits; abstract not read; counted as a group only at string level"),
    # Káradóttir age
    ("age window overlaps; **electrophysiology, not stage counts; no in vivo block**", "the P13 to P15 group lies in the age range of brief B2; brief B4 (P8) is not covered; **electrophysiology, not stage counts; no in vivo block**"),
    # DeSilva row split
    ("mouse, adult EAE; oligodendrocyte-specific inducible (PLP-CreER) genetic reduction of AMPAR activity; cultured oligodendrocytes from P2 or P3 rats | survival of myelinated axons; genetic reduction; the 2020 text cites intraperitoneal AMPAR antagonists in earlier EAE work",
     "Evonuk 2020: mouse EAE (a line sentence reads \"Mice were euthanized at P9\", context not read) and cultured oligodendrocytes from P2 or P3 rats; Mey 2024: adult mice 8 to 11 weeks, inducible PLP-CreER Gria4 deletion, EAE | Evonuk 2020: survival of myelinated axons with genetic reduction of AMPAR activity (the text cites intraperitoneal antagonists in earlier EAE work); Mey 2024: synapse and axon alterations in demyelination"),
    # tamoxifen timing
    ("mouse, tamoxifen at **P3**, readouts P8 to P15 and after injury", "mouse, inducible labelling at **P3**, readouts P8 to P15 and after injury"),
    # Sec 3 negative: regex and overreach
    ("(`receipts/scan_pool.py`, strings: a named AMPAR antagonist or perampanel, in the same sentence as intraperitoneal, i.p., gavage, subcutaneous, systemic, injected or administered)",
     "(`receipts/scan_pool.py`; regex 1 `NBQX|perampanel|talampanel|GYKI|CNQX|DNQX`, regex 2 `intraperitoneal|i\\.p\\.|gavage|subcutaneous|systemic|were injected|was injected|administered`, both inside one sentence; generic phrases such as \"AMPAR antagonists\" are NOT matched by regex 1, so sentences like the Evonuk 2020 line on antagonists given by intraperitoneal injection in earlier EAE work do not count and are listed as the limit)"),
    ("has **no published matching group** in this record. The wording is \"not found after these strings\", not \"never\" (second reader: section 7).",
     "was **not found after these strings** (49 of the 85 pooled records had a body; the route-word list is narrow; the five antagonist-and-myelin records were read at title level only). It is not \"never\", and a second reader is needed before a decision rests on it."),
    # Sec 2 denominators and overreach
    ("0** in the 96 pooled records (the Lis1 paper has two of three)", "0** among the 81 bodies screened, of which about ten were read at sentence level (the Lis1 paper has two of three)"),
    ("The Wwox platform of ADV-446 (Breton 2021, no AMPAR arm) remains the only preparation that has the first two together with a Wwox deletion.",
     "In the ADV-446 record the Wwox platform (Breton 2021, no AMPAR arm) is the only slice preparation found that has the first two together with a Wwox deletion (ADV-446 A2, A5; not re-queried)."),
    # Sec 4 counts and prediction 6
    ("Seven groups other than the WWOX line were read at methods-strings depth (table).", "Seven groups (eight papers) other than the WWOX line were read at methods-strings depth (table)."),
    ("is **7 read at methods-strings depth, about 45 by string** (unit: papers; many share a first author's lab), so the predicted at least 15 is MET at string level and not independently verified for 15 groups.",
     "is **7 groups (8 papers) read at methods-strings depth; 48 papers (not groups) match four string classes** (human-cell term, variant or editing term, functional-assay term, neuron term). Groups were not counted for the 48, so the predicted \"at least 15 groups\" is NOT SCORED; the 48 papers are a string count only."),
    ("many are other genes (SCN2A, CACNA1A, KCNQ2, CDKL5, SLC35A2, ANK2, IQSEC2, CYFIP2)", "many are other genes (SCN2A, CACNA1A, KCNQ2, CDKL5, SLC35A2, ANK2, IQSEC2, CYFIP2); about 40 of the 48 were not read"),
    # WWOX absence
    ("by the two WWOX-and-HEK/fibroblast queries (5 records, titles read; ADV-446 A7 stands)",
     "after the pool query `WWOX[tiab] AND (HEK293 OR fibroblasts OR patient-derived OR lymphoblastoid OR transfection) AND (variant OR missense OR mutation)` (5 records, titles read only; PubMed, 2018 to 2026, 2026-12-04); ADV-446 A7 stands"),
    # wording: per paper
    ("spontaneous activity and its persistence after block of GABAA, then NMDAR plus AMPAR blockers (the two glutamatergic blockers are given together in the sentences read)",
     "spontaneous slice activity imaged with a GABAA blocker and with glutamatergic blockers present (sentences read show the blockers together; order not shown)"),
    ("mouse, conditional Kcnq2 knockout in excitatory neurons, **P4 to P7** horizontal slices", "mouse, conditional Kcnq2 knockout in excitatory neurons, **P4 to P7** (as printed) horizontal slices"),
    ("wild-type mouse pups **P0 to P15**, medial prefrontal cortex slices", "wild-type male mouse pups **P0 to P15**, medial prefrontal cortex slices"),
    ("**closest generic design to a missense-versus-null comparison**", "design with both a missense line and a knockout line in the sentence read (it compares both against the isogenic parent; recording data not shown in the sentences, only plating for electrophysiology)"),
    ("CRISPR-engineered isogenic human neurons; neuronal networks on MEA; variants of one channel gene", "CRISPR-engineered isogenic human neurons (engineered, not patient-derived in the sentences read); neuronal networks on MEA; variants of one channel gene"),
    ("hiPSC-derived neurons; loss-of-function variants of ANK2", "hiPSC-derived neurons carrying engineered heterozygous loss-of-function variants of ANK2"),
    ("a **negative functional result** from a missense in this design", "a design in which the sentence read says cortical neurons showed no morphological or electrophysiological difference (homozygous engineered missense; the sample size is not in the sentence)"),
    ("patient-specific and isogenic iPSC-derived excitatory neurons; patient-derived organoids; ", "patient-specific and isogenic iPSC-derived excitatory neurons (KCNQ2); induced neurons on MEA plates from patient lines (CDKL5; the organoid label is the paper's title, MEA was on induced neurons); "),
    ("(41 neurons from WSM S organoids, 24 from WSM P, 40 from AAV-rescued; unit: neurons, the sentence read)", "(41 neurons from WSM S organoids, 24 from WSM P, 40 from AAV-rescued; unit: neurons; the number of organoids is not in the sentence)"),
    ("gene therapy \"normalising hyperexcitability\" (abstract; readout type not stated)", "patient-derived organoids \"milder phenotypes compared to knockout\" with hyperexcitability and delayed differentiation; gene therapy \"normalising hyperexcitability\" (abstract; readout type not stated)"),
    # Fit column and universal absence
    ("| Fit to the brief | Gap | COI shown |", "| Design resemblance to the brief (not a capability or availability statement) | Gap | COI shown |"),
    ("Not mapped by this method:", "COI column in sections 2 to 4: \"none\" or \"none shown\" means that no COI text was searched for in these records; only the ADV-446 notion (a group that holds a published claim on the same question) is tracked, and it applies to the WWOX rows. Not mapped by this method:"),
]
bad = 0
for a, b in PAIRS:
    if a in t:
        t = t.replace(a, b, 1)
    else:
        bad += 1
        print("NOT FOUND:", a[:90])
open(P, "w", encoding="utf-8").write(t)
print("applied", len(PAIRS) - bad, "of", len(PAIRS))
