"""ADV-542: wording-only edits of the register (continuous_compounds/README.md) for riboflavin, citicoline,
tocopheryl_acetate and levocarnitine. Each replacement must match exactly once; nothing else is touched.
The bold lead sentence (Decision box) and every link are left unchanged.
usage: apply_register_edits.py <README.md>"""
import sys
from pathlib import Path

EDITS = [
    # tocopheryl_acetate (line 642): body between the bold lead and the first link
    ("Small epilepsy trials differ by age, formulation and endpoint. The adult study reports discrepant lipid-marker analyses, and the transport-deficient mouse separates spinal inflammatory RNA from detectable lipid injury. Reopen for WWOX-selective recovery of evoked activity coupled to lower oxidation per parent lipid.",
     "Three small add-on epilepsy trials of vitamin E: positive in 24 children (the only one using this acetate; PMID 2643513), no difference from placebo in 43 patients (D-alpha-tocopherol, crossover; PMID 8156959), and improved seizures and EEG in 65 adults (ester not stated; PMID 27099849). In the 65-adult trial the blood lipid-peroxidation marker (malondialdehyde) changed by P = 0.07 in the text and Table 2 but P = 0.003 in the Fig. 2 caption, and was already lower in the vitamin E group before treatment (P = 0.01). In 10-month-old male mice lacking the alpha-tocopherol transfer protein (PMID 33733036), spinal Tnf RNA rose on a vitamin-E-deficient diet (P = 0.02 in the text, a trend in the figure legend) and was normalised by alpha-tocopherol, while the spinal lipid-peroxidation marker did not differ (the mice may have been too young). Reopen for WWOX-selective recovery of evoked activity coupled to lower oxidation per parent lipid."),
    # citicoline (line 688)
    ("Mouse evidence supports remyelination in defined non-WWOX settings. Precursor proliferation can also raise myelin markers. A fixed cohort of mature WWOX cells with simultaneous flux, new sheaths and conduction would reopen the question.",
     "In cuprizone-fed mice (PMID 25524711; six per group), citicoline given from the start accelerated early remyelination, with no difference by week 6; of five shorter schedules, only the three that covered weeks 4 to 5 of the five weeks of cuprizone raised myelin staining and mature oligodendrocytes, with more dividing oligodendrocyte precursor cells. In Slc44a1 conditional-knockout mice, citicoline improved developmental myelination (PMID 41317319; three to four mice per panel); neither is a WWOX model. Reopen if, at a fixed number of oligodendrocytes and matched firing, restoring lipid synthesis in WWOX cells is followed by a functional gain (new sheaths, evoked conduction)."),
    # riboflavin (line 690)
    ("The RNA signal failed independent adult transfer; compound-specific neural rescue was limited even in the positive-control disorder. Direct WWOX cofactor formation and neural recovery remain open.",
     "The lower RNA of the riboflavin transporter SLC52A2 and of RFK and FLAD1, the enzymes that turn riboflavin into FAD, seen in juvenile Wwox-deficient mouse hippocampus and cortex and in a human knockout organoid, did not reproduce in adult Wwox P47T mouse hippocampus (GSE215425, five against five animals; two of the three rose). In motor neurons from two people with a riboflavin-transporter disorder (PMID 33468503), riboflavin alone closed about one-sixth to one-third of the neurite-length gap (our reading of Fig. 6C); the paper's calcium response was to ionomycin, not evoked activity."),
    # levocarnitine (line 696)
    ("A randomized pediatric valproate study supports a short-term difference in ammonia. CNS substrate-specific functional rescue in WWOX remains unmeasured. Three reported WWOX profiles and a CNS-specific control constrain how peripheral measures can be interpreted.",
     "In a randomized, double-blind, placebo-controlled trial in children on long-term valproate (Sidiartha et al., Mol Cell Biomed Sci 2021; 38 randomised, 32 analysed), 30 days of oral carnitine (form not specified) was followed by lower blood ammonia at one end-of-study measurement, with no baseline value. Three published WWOX case descriptions (PMIDs 30361190 and 42092735) list a normal acylcarnitine screen without values; in a brain-only Cpt2 knockout mouse, long-chain acylcarnitines accumulated in the brain with little influence on peripheral tissues (PMID 32123009, abstract only)."),
    # programme table, row 11 (riboflavin question) and row 12 (citicoline question)
    ("Can new cofactor synthesis and functional recovery reveal a reversible bottleneck despite normal whole-cell FAD?",
     "Can new cofactor synthesis and functional recovery reveal a reversible bottleneck even when whole-cell FAD sits within the control range, as in fibroblasts from a child with FLAD1 variants (PMID 27259049, Table 3)?"),
    ("Does precursor availability limit first-sheath formation and evoked conduction in WWOX?",
     "Does the supply of choline-derived lipid building blocks limit first-sheath formation and evoked conduction in WWOX?"),
]

p = Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
for old, new in EDITS:
    n = t.count(old)
    assert n == 1, (n, old[:60])
    t = t.replace(old, new)
p.write_text(t, encoding="utf-8")
print("applied", len(EDITS), "edits")
