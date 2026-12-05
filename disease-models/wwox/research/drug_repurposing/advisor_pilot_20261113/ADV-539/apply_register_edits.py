import re, sys
from pathlib import Path

path = Path(sys.argv[1])
lines = path.read_text(encoding="utf-8").split("\n")

NEW = {
    "**Palmitoylethanolamide parked for pediatric WWOX trial priority.**": (
        "In cultured rat microglia, PEA raised CB2 receptor expression through PPAR-alpha (shown with a PPAR-alpha antagonist and with gene silencing), and the same paper reports "
        "that the cells became reactive, more migratory and more phagocytic, so the rise is not a sign of a quiet cell. In newborn rats after perinatal asphyxia, PEA moved the appearance "
        "of early reflexes earlier in the injured pups, but not equally for every endpoint (for gait onset the injury-by-treatment test was not significant). "
        "In adult female rats, acute PEA at the highest of three doses tested reduced distance traveled in an open field. "
        "Reopen for measured intact WWOX glial exposure, receptor dependence and selective evoked recovery beyond generalized suppression."),
    "**Levacetylleucine parked for pediatric WWOX trial priority.**": (
        "In mice given the drug by mouth, the supplementary table of Churchill et al. has no brain entry at the sampling time of the highest plasma level and marks brain ND at later times, "
        "so no brain level at the plasma peak is known. In human induced neurons from healthy and relapsing-remitting multiple sclerosis donors, the drug partly preserved neurite length "
        "when present during a microtubule-disrupting insult, at nominal culture-bath levels, and did not improve recovery when added afterwards. "
        "SLC16A7 (the lactate transporter MCT2) RNA is lower in all three WWOX bulk RNA datasets (mouse cortex, mouse hippocampus, human organoid). "
        "Reopen for measured parent or products with preferential WWOX recovery and preserved native lactate transfer."),
    "**Magnesium chloride parked for unselected pediatric trial priority.**": (
        "In a calculation with rat NMDA-receptor subunits expressed in frog oocytes, the largest rise of ionized magnesium in ventricular fluid reported in 30 patients with acute brain injury "
        "given intravenous magnesium would remove at most 2.66 percentage points more of the current measured with magnesium absent, across twelve subtype-and-voltage fits "
        "(an upper bound, not a measurement in WWOX tissue). The one serum chemistry of Wwox-null mice that lists magnesium (a single pooled sample per genotype, in a supplement of Aqeilan et al.) "
        "shows it lower in knockouts alongside very large sodium and potassium shifts, and a second mouse panel (Ludes-Meyers et al.) has no magnesium row, so a deficiency is not established. "
        "In mouse neocortical slices the two evoked field peaks of the WWOX neuronal knockout (Repudi et al.) both follow one stimulus, so their ratio does not measure paired-pulse or burst gain."),
    "**Levetiracetam parked for an unselected WWOX trial.**": (
        "A positive short pediatric trial supports focal-seizure efficacy. WWOX clinical attribution, local zinc engagement and developmental benefit remain unresolved. "
        "Zinc is the link to the circuit question: in cultured mouse hippocampal neurons (Rigo et al.), levetiracetam completely reversed zinc's inhibition of GABA-evoked currents, "
        "an on-off rather than graded effect."),
    "**Taurine parked.**": (
        "In cell-attached recordings of P2-P4 mouse cortex (Sava et al.), taurine at a culture-bath level increased firing in 20 of 35 pyramidal neurons and 17 of 30 GABAergic interneurons, "
        "so in this immature tissue the net action seen is excitation, not inhibition; WWOX tissue, later ages and exposure in children were not measured."),
}

done = []
for i, line in enumerate(lines):
    for head, new in NEW.items():
        if line.startswith(head) and head not in done:
            if head == "**Taurine parked.**":
                lines[i] = head + " " + new + line[len(head):]
            else:
                tail = line[line.index(" [", len(head)):] if " [" in line[len(head):] else ""
                lines[i] = head + " " + new + tail
            done.append(head)
assert len(done) == len(NEW), done
path.write_text("\n".join(lines), encoding="utf-8")
print("edited", len(done))
