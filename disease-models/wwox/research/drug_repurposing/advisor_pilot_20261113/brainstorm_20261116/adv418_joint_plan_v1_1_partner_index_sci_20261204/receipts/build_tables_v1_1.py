#!/usr/bin/env python3
"""ADV-418: build TABLE_A/B/C v1.1 from the ADV-406 tables (copied, three edits, new rows appended).
Usage: python3 -I build_tables_v1_1.py <brainstorm_dir>
Source keys as in ADV-406 (RNA, SLC, ADD, PUP, MYE, S398, S403, R393, R405) plus REP = the replacement brief v1.1
(adv414 ... COLLABORATOR_BRIEF_REPLACEMENT_EXPRESSION_TIME_COURSE.md, sha-256 5ff62b83...)."""
import csv
import sys
from pathlib import Path

base = Path(sys.argv[1])
V0 = base / "adv406_joint_resource_plan_decision_sheet_sci_20261203"
V1 = base / "adv418_joint_plan_v1_1_partner_index_sci_20261204"


def rd(n):
    return list(csv.reader(open(V0 / n), delimiter="\t"))


def wr(n, rows):
    with open(V1 / n, "w", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerows(rows)


def replace_once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


# ---------- Table A
A = rd("TABLE_A_RESOURCES.tsv")
for r in A[1:]:
    if r[0].startswith("Slice rank 2"):
        r[2] = replace_once(r[2], "Addendum Stage 1 (time control, complete block, AMPAR arm) 33 slices / 19 animals at 9 bursting per arm.",
                            "Addendum Stage 1 (time control, complete block, AMPAR arm) at the existing budget (the E1 silent rule only, S403:29,34) 33 slices / 19 animals at 9 bursting per arm; v1.1 correction: 19 is not the reference size once the AMPAR arm is sized by the rate rule (S403:30-32).")
    if r[0].startswith("RNA rank 1"):
        r[5] = r[5] + "; v1.1 (ADV-402, R402:7-8, RNA:145): six open routes did not reach the vector sequence, so the expected sizes 222 (pair V1) and 109 (pair V2) stay derived from rat Ins2 positions; one caution at the 3' end of the V2 reverse primer (the primer printed in two open papers differs from the reference at cDNA 279-280); no total changes, the first step stays 'read the vector sequence on arrival' (RNA:322)"
    if r[0].startswith("Pup rank 3"):
        r[2] = r[2] + "; v1.1 correction (S398, PUP:220): the margin is tied to the 10-animal pilot SD, so the realised chance of showing equivalence at a margin of 1.0 SD with zero true difference is 0.25, 0.47, 0.63, 0.74, 0.82 at 8, 12, 16, 20, 24 per arm (not 0.86 at 20); 24 per arm are needed for 0.80"
A.append([
    "Replacement time course (RP-040; no rank in the sources read)",
    "Wwox-null pups from heterozygote crosses (line and background from the order sheet, UNCONFIRMED), injected into the brain ventricles on both sides at P0-P1 with a neuron-directed AAV9 at two classes (L, and H about 2 times L, ratio only); uninjected wild-type and null references; every animal terminal; harvest P5, P10, P15, P20, P30; per animal and region (cortex, hippocampus, midbrain, brainstem, cerebellum) protein on a standard curve, share of neurons and per-cell level on the fixed hemisphere, vector copies; six antibody controls; exit ledger of every injected animal",
    "64 counted animals (T-L 20, T-H 20, W 15, N 9; 70 with the optional Sham arm), 53 scheduled nulls (68 scheduled animals with the 15 wild types), 31 litters if the genotype is known before injection (mode G) or 34 (mode R); 34 or 38 litters at 10 or 20 percent loss in mode G; pilot first fill 16 animals; extension to 6 per group 84 counted / 42 or 46 litters, to 8 per group 104 / 54 or 57 litters; class-finding animals are outside the 64 and uncounted; break-even SD for a two-fold change 0.291 at 4 per group (0.386 at 6); no variance of the preparation is held",
    "REP:60-84,160-165,213,232-243",
    "MATCH (every stated REP row but one: the six-per-group, four-age reach of Q2 at sigma 0.10 is 0.6551, which prints 0.66, the brief prints 0.65); sums NEW",
    "none stated; ready for preparation (antibodies, standard curve, null floor, breeding, class finding), not for the first counted animal (ADV-414 result)",
    "UNCONFIRMED (structure only); no live null strain is stated for the catalogue allele (R393:33); breeding capacity for 31 to 34 litters UNCONFIRMED (REP:161)",
])
wr("TABLE_A_RESOURCES_V1_1.tsv", A)

# ---------- Table B
B = rd("TABLE_B_SHARING.tsv")
for r in B[1:]:
    if r[0] == "SC4b":
        r[3] = r[3] + " (v1.1: extended to a third brief by SC15)"
H = B[0]
new = [
    ["SC12", "Replacement-brief wild-type animals (15 counted; 54 available in mode G, REP:161) as myelin Stage 1 healthy pups or its calibration pups", "wild-type pups already bred for another brief", "no arm at P8; litter composition", "REJECT",
     "REP:78-80 gives harvest ages P5, P10, P15, P20, P30 (none at P8); MYE:41,60 allocates the three arms within a wild-type litter of one background, one pup per arm per litter, whereas a heterozygote-cross litter holds about 1.75 wild types in 7 pups (REP:161)"],
    ["SC13", "One null colony serving the pup brief's null Stage 2 (P7, P17) and the replacement brief (different animals)", "one null-line supply, bridging and genotype pipeline",
     "both draw on the same limited null litters: 53 to 68 litters (PUP:62) plus 31 to 34 (REP:161) is 84 to 102 litters, a sum and not a saving; the replacement brief's reference line is on FVB (REP:62) and the catalogue allele behind the null is B6.129S6 (R393:33); the replacement brief's line and background are named only by its order sheet, which is not read",
     "KEEP, CONDITIONAL (D21)", "exists only if the null Stage 2 is bought (D7) and the two order sheets name one line and background; no animal is counted twice; inference, the line of the replacement brief is unverified"],
    ["SC14", "Pup Stage 2 untreated P17 null tissue (frozen archive: hippocampus, cerebellum) as the replacement brief's older null floor (P20 and P30 nulls do not live, REP:241)", "one older age for the check that antibody background is age-stable", "none for animals", "REJECT (link kept)",
     "PUP:78 puts the archive at priority 4 'for the laboratory's follow-up'; the open question is at P20 and P30 (REP:241) and the pup nulls are P7 and P17 (PUP:31); the harvest rules differ (PUP:97 against REP:96-101); Stage 2 itself is undecided (D7). Link: if D7 is bought a P17 null lysate would add one older age point"],
    ["SC15", "The same laboratory reuses antibody validation, section protocol, blind scorer team and counting software for NeuN and the glial markers (Olig2, GFAP, Iba1) across the replacement, pup and myelin briefs", "set-up effort, not animals",
     "none for animals; thresholds are not shared: the replacement brief freezes its threshold on untreated null sections of the same staining batch (REP:107), the pup and myelin briefs on animals of another litter (PUP:145; MYE:116)", "KEEP (no tissue)",
     "markers in common: NeuN (REP:107-111; PUP:76; MYE:15,101-109), Olig2, GFAP, Iba1 (REP:111; PUP:24); extends SC4b to a third brief"],
    ["SC16", "One validated anti-WWOX antibody panel (null negative, wild-type positive, second antibody of another epitope, REP:121-124,127) also serves the pup brief's per-animal deletion check (PUP:76-77,99) and SC6's slice remnant check", "one validation and one written epitope list instead of three",
     "the replacement brief's control A3 (equal detection of human and mouse protein, REP:123) is its own: the pup and slice briefs read mouse protein only; blot and section need separate validation", "KEEP (no tissue)",
     "PUP:99 needs the band or the double stain, REP:121-122 needs the same on null and wild-type tissue; the panel of tissues is shared, each format is validated on its own"],
    ["SC17", "Replacement-brief animals (long-lived class H) or sentinels as slice or pup animals", "animals already injected and bred", "a vector-injected whole-body null is not the neuron-targeted knockout of the slice brief nor an untreated animal of the pup brief", "REJECT",
     "REP:84 'every animal is terminal: one harvest, one age'; the sentinel design is 'not part of this request' (REP:230); SLC:60,88 and PUP:31 name the neuron-targeted Cre line with Cre-positive wild-type or non-knockout controls"],
    ["SC18", "The replacement brief's region-by-region protein method (standard curve of a pooled wild-type lysate, total-protein stain, null floor, REP:96-101) shared with the pup brief's protein aliquot (PUP:77,93)", "one blot method", "none", "REJECT",
     "PUP:77,97 take one cortex-and-white-matter block with phosphatase and protease inhibitors for phospho-ratios; REP:94-103 needs five regions on a linear standard curve per region; PUP:99 reads a total-WWOX lane for band absence, which needs no standard curve: nothing is saved"],
    ["SC19", "Replacement-brief untreated nulls (9, P5, P10, P15) and spare wild types as nulls or controls of the pup null Stage 2 (P7, P17)", "animals and litters of the scarce null genotype", "no age coincides; litters would hold injected and untreated pups", "REJECT",
     "REP:78-81 ages P5, P10, P15 (N) against PUP:31 P7, P17; PUP:47 pairs each control with the knockout of the same litter and PUP:103 requires identical handling and continuous video, whereas REP:84,88 injects at P0-P1 and weighs daily from P2; the counterexample sought (same line, age and handling) did not occur"],
    ["SC20", "The RNA brief's human-protein host cells as the replacement brief's human-versus-mouse detection control (REP:123)", "a human WWOX protein source",
     "the RNA brief reads splicing of minigenes; its protein follow-on is released only after NORMAL in both hosts (RNA:264), needs a WWOX-null host not verified (RNA:103) and carries the variant protein", "REJECT",
     "REP:123 needs recombinant human and mouse protein at equal measured amounts or identical epitopes; the RNA brief offers neither ungated (RNA:129,264)"],
]
for r in new:
    assert len(r) == len(H), r[0]
B += new
wr("TABLE_B_SHARING_V1_1.tsv", B)

# ---------- Table C
C = rd("TABLE_C_DECISIONS.tsv")
for r in C[1:]:
    if r[0] == "D4":
        r[3] = r[3] + "; v1.1 correction (S398; PUP:220): the n values are for a fixed margin; with the margin tied to the 10-animal pilot SD the realised power at a margin of 1.0 SD is 0.74 at 20 per arm and 24 per arm are needed for 0.80"
    if r[0] == "D8":
        r[3] = r[3] + "; v1.1: tier 1 is 19 animals only under the existing E1 rule, 33 with the rate rule, 43 at verified share 0.68 (S403:29-31,34)"
newC = [
    ["D17", "funder", "order sheet of the replacement brief: vector design (capsid class, promoter class, coding sequence by species and identifier, regulatory element status, source), the ratio of the two classes, the Wwox line and background, a contact", "four items, no amount; the line and background also decide SC13", "REP:15,213", "blocks the first counted replacement animal (preparation can start, REP:213)"],
    ["D18", "funder, with the laboratory", "class L and the class-finding step: the laboratory's criterion for a class that shortens survival (first deaths before about P30), the number of class-finding animals (outside the 64), and whether a laboratory that cannot find one proceeds (every statement then reads about its own preparation)", "unbudgeted animals, not counted in the 64", "REP:64,240", "blocks the first counted replacement animal"],
    ["D19", "funder", "primary form of the near-parity statement Q2: per age (reach 0.49 over four ages at sigma 0.08 and 4 per group; one age needs sigma at most 0.085) or pooled over P10 to P30 (gives up 'at every age'), fixed before data", "no animals by itself; decided with the pilot SD of the first 16 animals", "REP:163,242", "blocks the first counted replacement animal (open question 3)"],
    ["D20", "funder", "extension of the replacement groups from 4 to 6 or 8 per group after the pilot SD (84 counted, 42 or 46 litters; 104 counted, 54 or 57 litters)", "20 or 40 more counted animals; 11 to 23 more litters", "REP:165", "none for the pilot (first 16 animals); sizes beyond"],
    ["D21", "funder, with the laboratory", "one null line and background for the replacement brief and the pup null Stage 2, if both run (SC13): source, background, breeding capacity for 84 to 102 null litters", "84 to 102 litters in total (53 to 68 plus 31 to 34; 49 if the pup null is at 19.5 percent); the replacement brief's line is named only by its order sheet", "PUP:62; REP:62,161; R393:33", "blocks the first counted replacement animal if no null line is held; D7 decides whether the pup half exists"],
    ["L9", "laboratory", "null floor and scoring threshold at P20 and P30 (untreated nulls die before those ages): a check that antibody background is age-stable, or a different floor, stated before the first animal", "none", "REP:241", "blocks the first counted replacement animal (open question 2)"],
    ["L10", "laboratory", "mode G (genotype known before injection) or mode R; extra litters; the optional Sham arm (6 animals) and the P20 null group; split of cerebellar hemisphere and vermis; antibodies and their validation; blot format", "31 against 34 litters; 6 more animals with Sham", "REP:68-70,161,211", "mode G or R blocks the first injected pup"],
    ["L11", "laboratory", "vector manufacture, titration of both classes in one run and the ratio achieved, injection set-up and humane endpoints (laboratory choices; no amount enters any document)", "none", "REP:64,211", "blocks the first injected pup"],
]
for r in newC:
    assert len(r) == len(C[0]), r[0]
C += newC
wr("TABLE_C_DECISIONS_V1_1.tsv", C)
print(len(A) - 1, "A rows;", len(B) - 1, "B rows;", len(C) - 1, "C rows")
