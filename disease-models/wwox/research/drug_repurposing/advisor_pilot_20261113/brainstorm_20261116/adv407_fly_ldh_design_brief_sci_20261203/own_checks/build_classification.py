"""Classification of the 62 cold-read items (ADV-407). Writes CLASSIFICATION.tsv next to the brief and prints the counts.
Classes: TEXT_REPAIR, DESIGN_GAP, LAB_ONLY, NOT_A_DEFECT. Link: G1.. = design-gap cluster; R = repaired in version 1.1.
"""
import collections
import sys

T, D, L, N = "TEXT_REPAIR", "DESIGN_GAP", "LAB_ONLY", "NOT_A_DEFECT"
rows = [
    ("Q1", T, "R", "stepwise crossing scheme added (Section 6, steps 0 to 5); laboratory may build lines differently"),
    ("Q2", T, "R", "marker named (Sb), TM3/TM3 lethality stated as an unconfirmed assumption"),
    ("Q3", D, "G1", "hairpin load differed (1 against 2): arms redesigned so that every arm carries two hairpins (Section 4.2); rule change"),
    ("Q4", T, "R", "UAS count of the source's control stated per panel (0 in the Ldh panel, 1 in the amyloid-free panel)"),
    ("Q5", T, "R", "LacZ removed from the primary design; the use notice matters only for optional arm S"),
    ("Q6", T, "R", "Block B selection against curly wings and Sb stated (Section 6 step 4)"),
    ("Q7", T, "R", "F and M columns added to the arm table"),
    ("Q8", T, "R", "same vials followed from day 7 to 28; cohorts and counts by assay added (Section 6)"),
    ("Q9", T, "R", "separate cohorts stated; numbers per assay added"),
    ("Q10", L, "", "lactate method and unit: the laboratory's choice, stated in Section 7.3"),
    ("Q11", T, "R", "code holder is a person who does not film or score; applied to climbing (Section 7.2)"),
    ("Q12", T, "R", "censoring paragraph added to Section 9 (item 0)"),
    ("Q13", T, "R", "target row of the Section 9 table declared before the pilot is read; default three quarters"),
    ("Q14", D, "G3", "'no effect' has no equivalence margin: left open (Section 15 question 2)"),
    ("Q15", T, "R", "0.64 cm is a planning value; the laboratory uses its own pilot SD"),
    ("Q16", T, "R", "males removed after the 48 h mating window (Section 6 step 5)"),
    ("Q17", L, "", "bottle number and density: laboratory"),
    ("Q18", L, "", "reference genes and primers: laboratory"),
    ("Q19", L, "", "preferred option is the same crossing scheme for all arms; the choice stays the laboratory's"),
    ("Q20", D, "G4", "second Wwox hairpin 44546 and Abeta42 share chromosome 2: Block A only, Block B needs a recombinant: left open (Section 15 question 3)"),
    ("Q21", T, "R", "mutant alleles carry GAL4 under the Wwox promoter: confound and an extra arm named (Section 7.4a)"),
    ("Q22", T, "R", "planned effect size for O4 = the declared row of the Section 9 table"),
    ("Q23", L, "", "per-vial summary software; Kaplan-Meier median stated as the default"),
    ("Q24", T, "R", "NOT CHECKED overrides any outcome category (Section 10 rule iii)"),
    ("T1", T, "R", "Wwox-intact defined (arms 1 and 3)"),
    ("T2", T, "R", "X and Y placeholders replaced by F and M"),
    ("T3", T, "R", "w defined"),
    ("T4", T, "R", "design effect and n_eff defined in Section 2"),
    ("T5", T, "R", "A4 now in Section 6, referred to there"),
    ("T6", T, "R", "break-even standardised difference defined"),
    ("T7", T, "R", "baseline gate defined in Section 2"),
    ("T8", T, "R", "phrase replaced by a plain one"),
    ("T9", T, "R", "RING defined once: five drops, distance at the 4 s frame"),
    ("T10", T, "R", "Weibull shape defined"),
    ("T11", T, "R", "PARTIAL BODY defined"),
    ("T12", T, "R", "NOT CHECKED defined in Section 2"),
    ("T13", T, "R", "Holm correction defined"),
    ("C1", T, "R", "12 vials covers full removal at every rho and three quarters only at rho 0; sentence corrected (found independently by the author after dispatch and by the reader)"),
    ("C2", T, "R", "source UAS counts stated per panel"),
    ("C3", D, "G1", "same cluster as Q3"),
    ("C4", T, "R", "Block B yield 1 in 12 (140 females need about 1680 eclosed flies)"),
    ("C5", T, "R", "Monte Carlo method written as the 4-cell interaction contrast on 4(n-1) degrees of freedom"),
    ("C6", T, "R", "author error: the source's glial knockdown also shortened lifespan, only less (74 to 70 against 57 to 42 days); sentence corrected"),
    ("C7", T, "R", "figure labels added (Fig. 1B and 1D, 5C, 5E)"),
    ("C8", N, "", "the difference between arm 1 and the source's control is stated on purpose in Section 4.2"),
    ("C9", T, "R", "arm D (driver alone) added; arm S no longer called driver-alone"),
    ("C10", T, "R", "'two generations' now stated as an estimate for the scheme of Section 6"),
    ("C11", T, "R", "pilot is not read for the interaction; it covers the baseline gate and estimates SD and rho"),
    ("N1", T, "R", "see Q1"),
    ("N2", T, "R", "see Q5"),
    ("N3", T, "R", "source genotypes are summarised in Sections 4.1 and 4.2; the laboratory compares with the source paper's supplementary table (a public document)"),
    ("N4", L, "", "primers and reference genes"),
    ("N5", L, "", "instrument or kit"),
    ("N6", T, "R", "formulas are in the text; the script is optional"),
    ("N7", L, "", "apparatus details (the source's height, drops, frame given in Section 2)"),
    ("N8", L, "", "analysis code"),
    ("N9", L, "", "food recipe"),
    ("N10", L, "", "CyO stock identity"),
    ("N11", N, "", "optional arm; alleles listed in Section 4.1"),
    ("N12", D, "G2", "no rule for the floor of 'the knockdown worked': left open (Section 15 question 1)"),
    ("N13", L, "", "equipment for the optional sleep arm"),
    ("N14", N, "", "the marker chromosome is absent from every analysed fly"),
]
out = sys.argv[1]
with open(out, "w") as f:
    f.write("item\tclass\tlink\tnote\n")
    for r in rows:
        f.write("\t".join(r) + "\n")
c = collections.Counter(r[1] for r in rows)
print(len(rows), dict(c), {k: round(100 * v / len(rows)) for k, v in c.items()})
print("design-gap items:", [r[0] for r in rows if r[1] == D])
