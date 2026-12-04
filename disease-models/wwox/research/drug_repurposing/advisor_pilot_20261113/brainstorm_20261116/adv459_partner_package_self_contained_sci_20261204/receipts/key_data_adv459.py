"""ADV-459: data for the appended keys (hand-written glosses; every number is checked against its source by the build).

CODES: (code, kind, who, brief, gloss). `who` is the party that answers: funder, brief owners or laboratory.
Glosses are shortened paraphrases of the `decision` column of Table C of the joint sheet v1.4 (row of the same code);
the build asserts that every number in a gloss appears in that row of Table C (any column).
"""

ROLES = (
    "**Who answers.** Three parties are named in the codes: the **funder** (decides what is paid for and ordered), the "
    "**brief owners** (wrote the briefs) and the **laboratory** (you). Only the laboratory's items are yours to answer; "
    "the others are listed so that the page can be read as a whole."
)

# code, kind (D = decision, I = information request), who, brief, gloss
CODES = [
    ("D1", "I", "funder", "myelin", "order sheet of the myelin brief: identity of the test compound, identity or class of the comparator, genetic background of the pups, a contact"),
    ("D2", "D", "funder", "myelin", "how far a flat result in myelin Stage 1 should reach: accept \"not shown\" at 8 per arm (24 counted animals, 8 litters), 14 per arm (42 animals), or widen the margin from 20 to 26 percent"),
    ("D3", "D", "funder", "pup", "how far to buy \"ABSENT\" (a flat result read as no difference) in arms A1 and A2: 8, 12, 16, 20 or 24 per arm (F1)"),
    ("D4", "D", "funder", "pup", "the margin of equivalence in the pup cohort (F2)"),
    ("D5", "D", "funder, with the laboratory", "pup", "arm A4: a decision arm or exploratory (F3)"),
    ("D6", "D", "funder", "pup", "which rows of the pup block table are bought (F4)"),
    ("D7", "D", "funder", "pup", "whether the null Stage 2 of the pup cohort runs"),
    ("D8", "D", "funder", "slice", "the cap on slice-panel work and its unit"),
    ("D9", "D", "funder or laboratory (deferred)", "slice", "whether a verified AMPAR block floor below 0.9 is acceptable; decidable only after the block-curve pilot"),
    ("D10", "D", "funder", "slice", "whether the AMPAR arm ranks above the subunit arms under the cap (D8)"),
    ("D11", "D", "laboratory (cost to the funder)", "slice and pup", "source of the floxed mouse line for the slice and pup briefs"),
    ("D12", "D", "brief owners (deferred; optional, blocks nothing)", "outside the six briefs", "whether to add the class-selective arm as an optional last stage"),
    ("D13", "D", "funder, with the laboratory", "RNA", "scope of the RNA plate"),
    ("D14", "D", "brief owners", "slice and pup", "the cross of the shared neuron-targeted colony (question 8)"),
    ("D15", "D", "funder (deferred: read only after Stage 1)", "myelin", "whether myelin Stages 2 and 3 are bought and who orders Stage 3 (mutant line, ages, EEG from P7)"),
    ("D16", "D", "brief owners", "pup", "the order of compound choices: the pup brief's A4 compound after myelin Stage 1 is read"),
    ("D17", "I", "funder", "replacement", "order sheet of the replacement brief: vector design, the ratio of the two classes, the Wwox line and background, a contact"),
    ("D18", "D", "funder, with the laboratory", "replacement", "class L and the class-finding step: the laboratory's criterion for a class that shortens survival (first deaths before about P30) and the number of class-finding animals (outside the 64)"),
    ("D19", "D", "funder", "replacement", "primary form of the near-parity statement Q2: per age or pooled over P10 to P30, fixed before data"),
    ("D20", "D", "funder", "replacement", "extension of the replacement groups from 4 to 6 or 8 per group after the pilot SD"),
    ("D21", "D", "funder, with the laboratory", "replacement and pup", "one null line, background and null frequency for the replacement brief and the pup null Stage 2, if both run (question 1)"),
    ("D22", "D", "funder, with the replacement brief's owner", "replacement", "whether the optional late arm (class H injected after the laboratory's own first documented sign, harvested 5 and 10 days later) is carried in the brief that goes to a laboratory"),
    ("D23", "D", "funder (the laboratory proposes, the funder acknowledges in writing)", "interference", "the equivalence margin M of the sixth brief"),
    ("D24", "D", "funder", "interference", "runs per variant stage in the sixth brief: accept the floor of 3, or buy the k that the qualification's planning SD requires"),
    ("D25", "I", "funder", "interference", "order sheet of the sixth brief: coding sequences by species and identifier, the host with what is known of its supplier and edit, tag type"),
    ("L1", "I", "laboratory", "slice", "q0 and the silent cut above it; the rate rules R1 to R3"),
    ("L2a", "D", "laboratory", "slice", "last step against group plateau for B in the arms that cannot be washed (window length and stabilisation time)"),
    ("L2b", "D", "laboratory", "slice", "slices per animal per arm"),
    ("L3", "I", "laboratory", "slice", "native-fraction cut-offs and pilot SD"),
    ("L4", "I", "laboratory", "pup", "A4 route (pup or dam), compound class and start day, untreated event rate"),
    ("L5", "I", "laboratory", "pup", "video definitions, EEG feasibility, CC1 floor, deletion threshold, time-to-freeze, line facts not in open sources (background, Cre allele name, event definitions)"),
    ("L6", "I", "laboratory", "myelin", "activity index and tolerance, engagement preparation and floor, route and unit (pup or dam: 8 against 24 litters), exposure window, EdU pulse age, cortical field, calibration animals, second comparator"),
    ("L7", "D", "laboratory", "RNA", "second host (SH-SY5Y preferred, Neuro-2a allowed), acceptance of pair V2 or fallback V1, capillary platform, vector sequence file read, cloning route"),
    ("L8", "I", "laboratory", "slice and myelin", "own slice yield per animal; litters beyond 8 and litter attrition (myelin)"),
    ("L9", "D", "laboratory", "replacement", "null floor and scoring threshold at P20 and P30 (untreated nulls die before those ages): a check that antibody background is age-stable, or a different floor, stated before the first animal (question 3)"),
    ("L10a", "D", "laboratory", "replacement", "mode G (genotype known before injection) or mode R"),
    ("L10b", "D", "laboratory", "replacement", "the optional Sham arm"),
    ("L11", "I", "laboratory", "replacement", "vector manufacture, titration of both classes in one run and the ratio achieved, injection set-up and humane endpoints"),
    ("L12", "I", "laboratory", "replacement (late arm)", "only if D22 carries the late arm: gate G0 (the sign criterion and the earliest day it was documented in at least 3 untreated nulls; untreated-null survival from at least 6 nulls; the injection age) and the routes R1 to R4 (questions 4 and 5)"),
    ("L13", "I", "laboratory", "interference", "the null host (supplier and edit of the candidate lines) and the functional readout per domain, the first WW domain and the catalytic domain (questions 6 and 7)"),
]

# the eight questions printed on the page: PQn = question n
PQ = [
    ("PQ1", 1, "D21"), ("PQ2", 2, "D8"), ("PQ3", 3, "L9"), ("PQ4", 4, "L12"),
    ("PQ5", 5, "L12"), ("PQ6", 6, "L13"), ("PQ7", 7, "L13"), ("PQ8", 8, "D14"),
]

PUP_F = ["F1", "F2", "F3", "F4"]
