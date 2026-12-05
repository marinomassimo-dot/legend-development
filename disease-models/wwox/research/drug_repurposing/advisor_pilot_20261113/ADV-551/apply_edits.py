"""ADV-551: last round of seven identifier edits on four register cards (continuous_compounds/README.md).
KIND A = correct or complete with the identifier INSIDE the sentence (source passage quoted in the result file);
KIND B = delete the clause (the dated note keeps it). Each old string must match exactly once.
usage: apply_edits.py <README.md> [--table]   (--table prints the old / new / kind table as Markdown)"""
import sys
from pathlib import Path

Q1 = 'tiagabine[tiab] AND (occupancy[tiab] OR "GAT-1"[tiab]) AND (PET[tiab] OR positron[tiab])'
Q2 = ('(GAT-1[tiab] OR GAT1[tiab] OR "GABA transporter"[tiab]) AND (PET[tiab] OR positron[tiab]) AND '
      '(human[tiab] OR humans[tiab] OR volunteers[tiab]) AND occupancy[tiab]')
Q3 = 'tiagabine[tiab] AND flumazenil[tiab]'

# (id, card, kind, old, new)
EDITS = [
    ("T1", "tiagabine", "B",
     " Source-reviewed additions of 2026-12-05 (open full text; one is a preprint) do not change this card's deferred status.",
     ""),
    ("T2", "tiagabine", "A",
     "No human GAT-1 occupancy by tiagabine was found in PubMed on 2026-12-05 (three abstract-level queries).",
     "No human GAT-1 occupancy by tiagabine was found in PubMed (abstract-level search, 2026-12-05) with: "
     f"(1) {Q1}, 3 records, all radioligand-development papers by title, none a human occupancy measurement; "
     f"(2) {Q2}, 0 records; "
     f"(3) {Q3}, 9 records, none a GAT-1 occupancy measurement by title."),
    ("C1", "carisbamate", "B",
     "Retain as an exposure-conditional comparator for late recruitment; no pediatric WWOX trial priority is assigned now.",
     "Retain as an exposure-conditional comparator; no pediatric WWOX trial priority is assigned now."),
    ("N1", "nicotinamide_riboside", "A",
     "NMNAT2 RNA decreases in three WWOX bulk profiles (mouse cortex, mouse hippocampus, human organoids).",
     "NMNAT2 RNA decreases, control against knockout, in three WWOX bulk profiles: mouse cortex (GSE158682, 4 v 3 samples), "
     "mouse hippocampus (GSE158681, 2 v 3) and human organoids (GSE156243, 2 v 4); the mouse knockout is neuronal, at postnatal day 17."),
    ("N2", "nicotinamide_riboside", "A",
     "In mouse hippocampal nuclei, from one deposited count matrix per genotype, NMNAT2 RNA is lower",
     "In mouse hippocampal nuclei at postnatal day 17 (GSE158684, one deposited count matrix per genotype: 3182 control and "
     "2920 neuronal-knockout nuclei), NMNAT2 RNA is lower"),
    ("N3a", "nicotinamide_riboside", "A",
     "In a spectroscopy study of healthy adults given oral NR (PMID 41858901), whole-blood NAD rose in all six by day 8",
     "In a two-stage spectroscopy study of oral NR (PMID 41858901), whole-blood NAD rose in all six healthy adults of stage 1 by day 8"),
    ("N3b", "nicotinamide_riboside", "A",
     "in a second stage the authors report a measurable cerebral increase after four weeks of treatment.",
     "in a second stage (six healthy adults and six people with Parkinson's disease, analysed pooled for the brain result) "
     "the authors report a measurable cerebral increase after four weeks of treatment."),
    ("R1", "riboflavin", "A",
     "seen in juvenile Wwox-deficient mouse hippocampus and cortex and in a human knockout organoid, did not reproduce",
     "seen in juvenile mouse hippocampus (GSE158681, 2 control against 3 neuronal-knockout samples) and cortex (GSE158682, 4 against 3) "
     "and in a human knockout organoid (GSE156243, 2 wild-type against 4 knockout samples), did not reproduce"),
]

if __name__ == "__main__":
    p = Path(sys.argv[1])
    t = p.read_text(encoding="utf-8")
    for eid, card, kind, old, new in EDITS:
        n = t.count(old)
        assert n == 1, (eid, n, old[:70])
        t = t.replace(old, new)
    if "--table" in sys.argv:
        for eid, card, kind, old, new in EDITS:
            print(f"{eid}\t{card}\t{kind}\t{len(old)}\t{len(new)}")
    else:
        p.write_text(t, encoding="utf-8")
        print("applied", len(EDITS), "edits")
