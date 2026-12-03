#!/usr/bin/env python3
"""Builds CLASSIFICATION.tsv for ADV-405 (delegate items of the cold read of brief v1, plus own items)."""
rows = """Q1|QUESTIONS|TEXT_REPAIR|R1|order sheet defined (four items, no amount); Section 2 and Section 12
Q2|QUESTIONS|TEXT_REPAIR|R2|Section 14 written (later stages)
Q3|QUESTIONS|TEXT_REPAIR|R3|exposure days reported and read as after N days; no minimum set (UNCONFIRMED); age range of absence statement fixed
Q4|QUESTIONS|DESIGN_GAP|G1|activity match as a number: tolerance rule added (narrower than T's own index reduction), instrument and tolerance remain the laboratory's
Q5|QUESTIONS|DESIGN_GAP|G2|engagement floor stated with its reason; FLAT needs it reported
Q6|QUESTIONS|TEXT_REPAIR|R6|cross-fostering allowed only if equal in all litters and recorded; dam route decided by the laboratory per compound
Q7|QUESTIONS|TEXT_REPAIR|R7|roles and blinding paragraph added
Q8|QUESTIONS|TEXT_REPAIR|R8|strain identity; genotype only if the background segregates a modified allele
Q9|QUESTIONS|LAB_ONLY||layer 4 landmark and section plane added to the laboratory list
Q10|QUESTIONS|TEXT_REPAIR|R10|recount share, agreement statistic and floor added to the laboratory list
Q11|QUESTIONS|TEXT_REPAIR|R11|required and optional counts paragraph
Q12|QUESTIONS|DESIGN_GAP|G3|closed by rule change: primary analysis has no covariate; adjusted analysis is a pre-declared sensitivity analysis
T1|TERMS|TEXT_REPAIR|R12|O1 or O4 pointed to Section 10
T2|TERMS|TEXT_REPAIR|R13|contrasts renamed K1 to K3; arm Cb
T3|TERMS|TEXT_REPAIR|R14|TCF7 defined as not used
T4|TERMS|TEXT_REPAIR|R15|SV2A explained; compound named by the order sheet
T5|TERMS|TEXT_REPAIR|R16|sentinel defined in Section 2
T6|TERMS|TEXT_REPAIR|R17|I1 to I3, K1 to K3, UNCONFIRMED broadened
T7|TERMS|TEXT_REPAIR|R18|origin tags and depth labels defined in Section 2
C1|CONFLICTS|TEXT_REPAIR|R19|P0 to P21 searched; P7 to P17 stated as interval of interest
C2|CONFLICTS|NOT_DEFECT||4-pup litter leaves no spare, 7-pup leaves 3: consistent, as the reader says
C3|CONFLICTS|TEXT_REPAIR|R20|log sizes of 15 and 10 percent were rises; falls given beside them (0.163, 0.105)
C4|CONFLICTS|TEXT_REPAIR|R21|script supplied stand-alone, output identical to the first run
C5|CONFLICTS|TEXT_REPAIR|R22|degrees of freedom explained; 1.81 for a two-arm test at 0.0167
C6|CONFLICTS|DESIGN_GAP|G2|sentinels are siblings, not the counted pups: stated as an assumption
C7|CONFLICTS|TEXT_REPAIR|R23|sentence on seizure reworded
N1|NEEDS|TEXT_REPAIR|R1|same as Q1
N2|NEEDS|TEXT_REPAIR|R2|same as Q2
N3|NEEDS|LAB_ONLY||activity-index method and validation (gap G1 stays open)
N4|NEEDS|LAB_ONLY||slice rig and criteria (gap G2 stays open)
N5|NEEDS|LAB_ONLY||antibodies
N6|NEEDS|LAB_ONLY||extra pups for detector thresholds
N7|NEEDS|LAB_ONLY||colony and time-mating
N8|NEEDS|LAB_ONLY||video set-up and twitch definition
N9|NEEDS|LAB_ONLY||EEG method
N10|NEEDS|LAB_ONLY||anaesthesia, euthanasia, fixation
N11|NEEDS|LAB_ONLY||exposure marker assay (reported only as a fraction)
N12|NEEDS|TEXT_REPAIR|R21|script and software
O1|OWN|DESIGN_GAP|G4|reach of FLAT at 8 per arm (Section 8 point 4; funder decision, Section 15 question 3)
O2|OWN|DESIGN_GAP|G5|exposure window length decides which route can show (Section 15 question 4)""".split("\n")
out = ["item\tlist\tclass\tlink\tnote"]
for r in rows:
    a = r.split("|")
    out.append("\t".join(a))
open("CLASSIFICATION.tsv", "w").write("\n".join(out) + "\n")
d = [r.split("|") for r in rows if not r.startswith("O")]
from collections import Counter
c = Counter(x[2] for x in d)
print(len(d), dict(c), "share TEXT_REPAIR %.0f%%" % (100 * c["TEXT_REPAIR"] / len(d)), "LAB_ONLY %.0f%%" % (100 * c["LAB_ONLY"] / len(d)))
