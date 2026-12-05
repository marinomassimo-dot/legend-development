"""ADV-547: repair round on six register cards (continuous_compounds/README.md). Two kinds of edit only:
KIND A = correct to what the cited source says (identifier inside the sentence); KIND B = delete the clause.
Each replacement must match exactly once; nothing else is touched. Bold lead sentences, links, tags: unchanged.
usage: apply_register_edits.py <README.md>"""
import sys
from pathlib import Path

EDITS = [
    # T6 tiagabine: KIND A (locator replaces the referent-less parenthesis)
    ("disappeared when GAT-1 was blocked (both low),", "disappeared when GAT-1 was blocked (Fig. 1A),"),
    # C6 carisbamate: KIND A (the abstract's 20% is for the whole tested range)
    ("the higher at its top, where evoked excitatory currents fell by about a fifth (PMID 21824485, abstract only).",
     "over which evoked excitatory currents fell by about a fifth (PMID 21824485, abstract only)."),
    # PEA P1 (KIND A, KIND B for the card's own inference), P2, P3 (KIND A)
    ("In cultured rat microglia, PEA raised CB2 receptor expression through PPAR-alpha (shown with a PPAR-alpha antagonist and with gene silencing), and the same paper reports that the cells became reactive, more migratory and more phagocytic, so the rise is not a sign of a quiet cell. In newborn rats after perinatal asphyxia, PEA moved the appearance of early reflexes earlier in the injured pups, but not equally for every endpoint (for gait onset the injury-by-treatment test was not significant). In adult female rats, acute PEA at the highest of three doses tested reduced distance traveled in an open field.",
     "In cultured rat microglia (PMID 28336953), PEA raised CB2 receptor expression through PPAR-alpha (shown with a PPAR-alpha antagonist and with gene silencing), and the cells became reactive, more migratory and more phagocytic. In newborn male rats after perinatal asphyxia (PMID 36090655), PEA moved air-righting, gait, forelimb placing and grasp onsets earlier in the injured pups, but not auditory startle or negative geotaxis onset (gait: injury-by-treatment interaction not significant, p = 0.16). In adult female rats (PMID 39664446), acute PEA at the highest of three doses tested reduced open-field distance traveled."),
    # NR N2 (KIND A), N3 (KIND A)
    ("Mouse brain tracer data favor nicotinamide recycling (PMID 29685734).",
     "In mice given labelled NR or NMN, brain NAD carried only the nicotinamide label (PMID 29685734)."),
    ("whole-blood NAD rose in all six at the early time point while the occipital-lobe NAD signal did not rise at group level; the authors report a measurable cerebral increase at the later time point.",
     "whole-blood NAD rose in all six by day 8 while the occipital-lobe NAD signal did not rise at group level; in a second stage the authors report a measurable cerebral increase after four weeks of treatment."),
    # NR N7b (KIND A), N8 (KIND A), N9 (KIND B)
    ("removing SARM1 raised neurite NAD instead (PMID 39352636). Growth did not significantly change. The separate nicotinamide control used whole wild-type explants. The human measurements",
     "in neurites lacking SARM1, NR raised NAD instead (PMID 39352636, Fig. 5e-f). Neurite outgrowth did not change significantly (Fig. 5h). The human measurements"),
    # riboflavin R2 + R3 (KIND A; the reading of Fig. 6C is KIND B)
    ("In motor neurons from two people with a riboflavin-transporter disorder (PMID 33468503), riboflavin alone closed about one-sixth to one-third of the neurite-length gap (our reading of Fig. 6C); the paper's calcium response",
     "In iPSC-derived motor neurons from two people with a riboflavin-transporter disorder (PMID 33468503), riboflavin alone improved neurite length, most with the combination (Fig. 6B legend); the paper's calcium response"),
    # riboflavin R5 (programme-table question, KIND A)
    ("as in fibroblasts from a child with FLAD1 variants (PMID 27259049, Table 3)?",
     "as in one of three FLAD1-variant fibroblast lines (the other two below controls; PMID 27259049, Table 3)?"),
    # citicoline Ci1 (KIND B for schedule detail, abstract-depth KIND A), Ci2 (KIND A abstract depth), Ci3 (register word)
    ("In cuprizone-fed mice (PMID 25524711; six per group), citicoline given from the start accelerated early remyelination, with no difference by week 6; of five shorter schedules, only the three that covered weeks 4 to 5 of the five weeks of cuprizone raised myelin staining and mature oligodendrocytes, with more dividing oligodendrocyte precursor cells. In Slc44a1 conditional-knockout mice, citicoline improved developmental myelination (PMID 41317319; three to four mice per panel); neither is a WWOX model. Reopen if, at a fixed number of oligodendrocytes and matched firing, restoring lipid synthesis in WWOX cells is followed by a functional gain (new sheaths, evoked conduction).",
     "In cuprizone-fed mice (PMID 25524711, abstract only), citicoline enhanced myelin regeneration, which arose from more proliferating oligodendrocyte precursor cells and oligodendrocytes. In SLC44A1-deficient animals (PMID 41317319, abstract only), citicoline restored developmental myelination; neither is a WWOX model. Reopen when restoring lipid synthesis in WWOX cells, at a fixed number of oligodendrocytes and matched firing, is followed by a functional gain (new sheaths, evoked conduction)."),
]

p = Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
for old, new in EDITS:
    n = t.count(old)
    assert n == 1, (n, old[:70])
    t = t.replace(old, new)
p.write_text(t, encoding="utf-8")
print("applied", len(EDITS), "edits")
