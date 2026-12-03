"""Build CLASSIFICATION.tsv from the pipe-separated table below and print the counts.
Run from this folder: python3 -I build_classification.py
Classes: TEXT_REPAIR, DESIGN_GAP, LAB_ONLY, NOT_DEFECT. Items Q, T, C, N come from the delegate's report
(delegate_output/COLD_READ_PUP_BRIEF.md); items O are the author's own, found by reading and by two scripts in own_checks/.
"""
import collections
import csv

ROWS = """Q1|QUESTIONS|DESIGN_GAP|G3|line identity, alleles, Cre driver, background, supplier not stated; the programme has not read the Methods of the cited papers (full text not retrievable); R22 states the limit
Q2|QUESTIONS|TEXT_REPAIR|R2|the stated cross gives three non-knockout genotypes, the text said two
Q3|QUESTIONS|TEXT_REPAIR|R3|genotype and marking at P3 to P4 by the laboratory routine method, held by a person who neither harvests nor scores
Q4|QUESTIONS|TEXT_REPAIR|R12|visible-phenotype sentence reworded
Q5|QUESTIONS|LAB_ONLY||route of anticonvulsant administration; the unit consequence is G2
Q6|QUESTIONS|LAB_ONLY||start day before P9; events before P9 are reported, the criterion counts from P9
Q7|QUESTIONS|DESIGN_GAP|G2|interval method named (R5) but the untreated event rate in the P9 to P12 window is unknown; the criterion is passable only with enough untreated events (own_checks/a4_events_needed_output.txt)
Q8|QUESTIONS|TEXT_REPAIR|R5|comparison stated: knockout-minus-control difference in A4 against the same in A2
Q9|QUESTIONS|TEXT_REPAIR|R3|pup marking; camera and storage are laboratory choices
Q10|QUESTIONS|DESIGN_GAP|G3|event definitions for pups P4 to P9 and scoring agreement; pup-day defined in the text (R3); the published definitions sit in Methods the programme has not read
Q11|QUESTIONS|LAB_ONLY||EEG event criterion and recording duration; the laboratory writes them before the first implant
Q12|QUESTIONS|TEXT_REPAIR|R6|the genotype count is an input to the breeding budget, not a pass or fail; the decision is the operator's or the laboratory's
Q13|QUESTIONS|TEXT_REPAIR|R7|A3 deficit defined as the PRESENT test of log DI, raw one-sided p at most 0.05, direction as stated
Q14|QUESTIONS|DESIGN_GAP|G4|numerical definition of no change, equals and smaller in the block table needs pilot data and an interaction power; default not settled added (R15)
Q15|QUESTIONS|TEXT_REPAIR|R8|floor decided from pooled genotype-blind counts of the pilot animals and the laboratory's published control series
Q16|QUESTIONS|TEXT_REPAIR|R8|margin SD fixed as the blinded pooled SD of the pilot animals, recorded before unblinding
Q17|QUESTIONS|TEXT_REPAIR|R8|pilot SD is the blinded pooled SD of the pilot animals of that age, genotype ignored (conservative), per age
Q18|QUESTIONS|TEXT_REPAIR|R9|pairing rule stated: each knockout with one control of its own litter, matched on sex where possible, by random list, no control used twice
Q19|QUESTIONS|DESIGN_GAP|G4|interval and scale of the age-by-genotype interaction; needs a power statement for the interaction
Q20|QUESTIONS|TEXT_REPAIR|R10|glucose sentence disambiguated (null versus wild type); the glucometer is laboratory-only
Q21|QUESTIONS|TEXT_REPAIR|R11|slope taken between the two ages that bracket the arm; the null has two ages, linearity assumed and said
Q22|QUESTIONS|LAB_ONLY||minimum tissue mass per assay; pilot
Q23|QUESTIONS|LAB_ONLY||atlas level and cortical field fixed by the laboratory before the first animal
Q24|QUESTIONS|DESIGN_GAP|G3|neuron-targeted P17 to P18 counts not carried; the programme has not read them; starting breeding does not depend on them (R20)
T1|TERMS|TEXT_REPAIR|R4|UNCONFIRMED defined with the required action
T2|TERMS|TEXT_REPAIR|R1|files that travel with the brief named; every number also in the text
T3|TERMS|TEXT_REPAIR|R21|forecast-sheet reference replaced by the three categories stated in the text
T4|TERMS|TEXT_REPAIR|R21|programme notes labelled as secondary values, primary sources named
T5|TERMS|TEXT_REPAIR|R14|which test yields the Holm p stated (unpaired animal level); litter-matched is a confirmation
T6|TERMS|TEXT_REPAIR|R23|wild-type age series renamed control age series
T7|TERMS|TEXT_REPAIR|R12|garbled planning-value sentence rewritten
T8|TERMS|LAB_ONLY||DNA quantification in the lipid aliquot
T9|TERMS|TEXT_REPAIR|R12|stages named as defined below the table
T10|TERMS|TEXT_REPAIR|R14|labels used at three levels; level stated in the glossary
T11|TERMS|TEXT_REPAIR|R11|matched weight left to the laboratory to define before unblinding; the 1-day cut-off labelled a convention
T12|TERMS|TEXT_REPAIR|R18|fallback readout keeps the same slot in the Holm family; the change is reported
C1|CONFLICTS|TEXT_REPAIR|R13|exclusion of one animal versus cohort UNINFORMATIVE: scope restricted to the pre-seizure arms; arm outcome by the 5-pair rule
C2|CONFLICTS|TEXT_REPAIR|R14|cohort ABSENT is not equivalence; question-level ABSENT is; the reach limit is G1
C3|CONFLICTS|TEXT_REPAIR|R15|missing cells of the block table: one row added and a catch-all not settled
C4|CONFLICTS|TEXT_REPAIR|R16|pilot rule: unpaired SD against 0.85 and 0.43, SD of pair differences against 1.11 and 0.56; both must hold; checked 1.288/1.16 = 1.11 and 0.644/1.16 = 0.56
C5|CONFLICTS|TEXT_REPAIR|R17|satellite arms have 4 controls
C6|CONFLICTS|TEXT_REPAIR|R18|block table read on the PDGFR-alpha fraction of Olig2 at both ages when log DI is undefined at A1
C7|CONFLICTS|TEXT_REPAIR|R19|7 pairs apply only if the litter test were itself Holm-corrected; PRESENT uses it as a confirmation at raw 0.05, so the survival floor of 5 pairs is consistent
C8|CONFLICTS|DESIGN_GAP|G2|dam route makes the litter the unit: about 5 litters per 8 knockouts against 7 units needed; no replacement size
C9|CONFLICTS|TEXT_REPAIR|R20|which animals supply the control age series (study controls), the floor (pilot) and the detection thresholds (animals of another litter)
N1|NEEDS|LAB_ONLY||line supply, transfer agreement, permits
N2|NEEDS|LAB_ONLY||cameras, lighting, storage, scoring software
N3|NEEDS|LAB_ONLY||pup EEG electrodes and surgery
N4|NEEDS|LAB_ONLY||anticonvulsant class, vehicle, route
N5|NEEDS|LAB_ONLY||scoring manual and blind scorer
N6|NEEDS|LAB_ONLY||neonatal glucometer
N7|NEEDS|LAB_ONLY||microbalance for small tissue
N8|NEEDS|LAB_ONLY||sterol mass spectrometry platform and core
N9|NEEDS|LAB_ONLY||antibodies and control lysates
N10|NEEDS|LAB_ONLY||gel or plate format
N11|NEEDS|LAB_ONLY||image analysis and imaging
N12|NEEDS|LAB_ONLY||DNA method compatible with lipid extraction
N13|NEEDS|TEXT_REPAIR|R1|the script travels with the brief
N14|NEEDS|LAB_ONLY||breeding capacity for Stage 2
O1|OWN|DESIGN_GAP|G1|equivalence rule for ABSENT at 8 per arm: TOST power 0.23 at margin 1.0 SD with zero true difference (own_checks/tost_reach_output.txt); log DI needs an SD of about 0.43 or less
O2|OWN|TEXT_REPAIR|R2|the Cre-positive heterozygous control class is heterozygous in neurons: the sensitivity analysis compares it with the Cre-negative classes
O3|OWN|TEXT_REPAIR|R4|Olig2 and PDGFR-alpha densities added to the covariates of R1 and R4 (the protein aliquot has no oligodendrocyte-lineage normaliser of its own)
O4|OWN|DESIGN_GAP|G1|block-table rows 3 to 5 need ABSENT (equivalence) at A1, which has the reach limit of O1"""

with open("CLASSIFICATION.tsv", "w", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["item", "list", "class", "link", "note"])
    for line in ROWS.split("\n"):
        w.writerow(line.split("|", 4))

rs = list(csv.DictReader(open("CLASSIFICATION.tsv"), delimiter="\t"))
d = [x for x in rs if x["list"] != "OWN"]
for label, sub in (("delegate items", d), ("with own items", rs)):
    c = collections.Counter(x["class"] for x in sub)
    print(label, len(sub), dict(c), "text-repair share %.0f%%" % (100 * c["TEXT_REPAIR"] / len(sub)))
print("per list", dict(collections.Counter(x["list"] for x in rs)))
print("design gaps", sorted({x["link"] for x in rs if x["class"] == "DESIGN_GAP"}))
