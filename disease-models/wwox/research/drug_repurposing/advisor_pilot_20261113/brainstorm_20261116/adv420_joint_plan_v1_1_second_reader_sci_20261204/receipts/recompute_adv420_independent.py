#!/usr/bin/env python3
"""ADV-420 independent recompute (SCI second reader). Written and run BEFORE the ADV-418 script.
Inputs are the planning values printed in the five briefs (cited per line below); nothing is read from the ADV-418 folder.
Hypothesis level; animals, litters, slices and preparations only; no amount of any compound."""
import math
import numpy as np

ceil = math.ceil
rows = []


def add(label, value, source):
    rows.append((label, value, source))


# ---- RNA brief (cells, no animals): section 15.2
rna_constructs = 2 + 5 + 2 + 4
add("RNA core constructs", rna_constructs, "RNA 15.2 table")
add("RNA preparations, 2 hosts x 3", rna_constructs * 3 * 2, "RNA 15.2")
add("RNA preparations, 1 host", rna_constructs * 3, "RNA 15.2 (39 per host)")
add("RNA clones, 2 per construct", rna_constructs * 2, "RNA 15.2")
add("RNA optional +4 constructs x 3 x 2 hosts", 4 * 3 * 2, "RNA 15.2")
add("RNA series injections 2 sets x 4 levels x 3 repeats x 3 runs", 2 * 4 * 3 * 3, "RNA 15.2")
add("RNA curve injections 3 constructs x 5 levels x 3", 3 * 5 * 3, "RNA 15.2")

# ---- Slice brief + addendum + ADV-403 (animal = slice / 1.75; 0.857 bursting)
Y = 1.75
def animals(slices):
    return ceil(slices / Y - 1e-12)
def cut(b):  # bursting -> knockout slices to cut
    return ceil(b / (36 / 42) - 1e-12)
add("slice: cut slices for 9 bursting", cut(9), "ADD 6 (11)")
add("slice: cut slices for 11 bursting (brief 10.3 reference)", cut(11), "SLC 10.3 (13)")
s1_ref = 3 * cut(9)
add("slice addendum Stage 1, 9 bursting/arm: slices", s1_ref, "ADD 6; S403 sec 2 (33)")
add("slice addendum Stage 1: animals", animals(s1_ref), "S403 sec 2 (19)")
for tag, a3 in (("A3 sized R3 rho 0 (24 slices)", 24), ("A3 sized R3 rho 0.5 (35)", 35), ("A3 at v 0.68 (52)", 52), ("A3 at v 0.45 (78)", 78)):
    sl = 2 * cut(9) + a3
    add(f"slice Stage 1 with {tag}: slices", sl, "S403 sec 2")
    add(f"slice Stage 1 with {tag}: animals", animals(sl), "S403 sec 2")
for n_arm_levels, name in ((5, "SLC 10.3 Stage 1"), (6, "Stage 2"), (4, "Stage 3"), (15, "Stages 1-3"), (22, "full design")):
    sl = n_arm_levels * cut(11)
    add(f"slice {name}: slices at 11 bursting", sl, "SLC 10.3")
    add(f"slice {name}: animals", animals(sl), "SLC 10.3")

# ---- Pup brief Stage 1 and 2
pup_ko_s1 = 8 * 5          # A1..A4 + S1
pup_ctl_s1 = 8 * 4 + 4     # A1..A4 controls + S1 4
add("pup Stage 1 knockouts", pup_ko_s1, "PUP 4")
add("pup Stage 1 controls", pup_ctl_s1, "PUP 4")
add("pup Stage 1 animals", pup_ko_s1 + pup_ctl_s1, "PUP 4 (76)")
add("pup Stage 1 litters at 1.75 KO/litter (1/4 cross)", ceil(pup_ko_s1 / 1.75 - 1e-12), "PUP 4 (23)")
add("pup Stage 1 litters at 0.875 KO/litter (1/8 cross)", ceil(pup_ko_s1 / 0.875 - 1e-12), "inference from PUP 4, R393 cross")
add("pup A4 animals (inside the 76)", 16, "PUP 4")
for k in (12, 16, 20, 24):
    ko = 2 * k + 8 + 8 + 8
    ctl = 2 * k + 8 + 8 + 4
    add(f"pup A1,A2 at {k}/arm: animals", ko + ctl, "S398 sec 1")
    add(f"pup A1,A2 at {k}/arm: litters", ceil(ko / 1.75 - 1e-12), "S398 sec 1")
pup_ko_s2 = 24
pup_ctl_s2 = 8 + 8 + 4
add("pup Stage 2 animals", pup_ko_s2 + pup_ctl_s2, "PUP 4 (44)")
for pct in (0.065, 0.051, 0.195):
    add(f"pup Stage 2 litters at KO frequency {pct}", ceil(pup_ko_s2 / (7 * pct) - 1e-9), "PUP 7 item 4")
add("pup Stage 2 litters at 1/4 (planning value)", ceil(pup_ko_s2 / 1.75 - 1e-12), "inference (not in any brief)")
add("pup Stage 1 + Stage 2 animals", pup_ko_s1 + pup_ctl_s1 + pup_ko_s2 + pup_ctl_s2, "Table A (120)")

# ---- Myelin Stage 1
add("myelin counted animals 3 arms x 8", 24, "MYE 4")
add("myelin counted + sentinels", 24 + 8, "MYE 4")
add("myelin litters (one pup per arm per litter)", 8, "MYE 4")
add("myelin FLAT option 14/arm animals", 3 * 14, "MYE 8 / Table C D2")

# ---- Replacement time course
tl = 4 * 3 + 5 * 2
tn = tl                         # T-L and T-H counted 20, scheduled 22
w = 3 * 5
n_ref = 3 * 3
counted = 20 + 20 + w + n_ref
add("REP counted", counted, "REP 4 (64)")
sched_nulls = 22 + 22 + n_ref
add("REP scheduled nulls", sched_nulls, "REP 8 (53)")
add("REP scheduled animals (nulls + W)", sched_nulls + w, "REP 8")
add("REP litters mode G at 1.75 nulls/litter", ceil(sched_nulls / 1.75 - 1e-12), "REP 8 item 2 (31)")
pups_L = 22 * 4; pups_H = 22 * 4; pups_unin = (w) * 4
add("REP mode R pups total", pups_L + pups_H + pups_unin, "REP 8 (236)")
add("REP mode R litters", ceil((pups_L + pups_H + pups_unin) / 7), "REP 8 (34)")
add("REP litters mode G at 10 pct loss", ceil(sched_nulls / (1.75 * 0.9) - 1e-9), "REP 8 (34)")
add("REP litters mode G at 20 pct loss", ceil(sched_nulls / (1.75 * 0.8) - 1e-9), "REP 8 (38)")
add("REP wild types available at 31 litters", math.floor(31 * 7 / 4), "REP 8 (54)")
add("REP with Sham", counted + 6, "REP 4 (70)")
for k in (6, 8):
    t = 2 * (k * 5)                    # T-L + T-H counted at k per group (5 ages)
    c = t + w + n_ref
    spare_nulls = t + 2 * 2 + n_ref   # two groups with one spare each (P20,P30) in each class
    add(f"REP at {k}/group counted", c, "REP 8 item 6 (84 / 104)")
    add(f"REP at {k}/group scheduled nulls", spare_nulls, "REP 8 item 6 (73 / 93)")
    add(f"REP at {k}/group litters mode G", ceil(spare_nulls / 1.75 - 1e-12), "REP 8 item 6 (42 / 54)")

# ---- Programme Stage 1 sum
base = {"RNA": 0, "myelin": 32, "pup": 76, "rep": 64}
for tag, sl in (("19", 19), ("33", 33), ("43", 43), ("58", 58)):
    add(f"programme Stage 1 sum, slice {tag}", sl + base["myelin"] + base["pup"] + base["rep"], "my sum of the per-brief rows above")
add("programme Stage 1 sum, slice 43 + Sham", 43 + 32 + 76 + 70, "my sum")
add("programme sum without REP, slice 19 / 43", (19 + 32 + 76, 43 + 32 + 76), "my sum")

# ---- Slice litters (not in the sheet): conditional colony at 1.75 KO per litter (PUP 4) or 0.875 (1/8)
for a in (19, 33, 43, 58):
    add(f"slice litters for {a} KO animals, 1/4 cross", ceil(a / 1.75 - 1e-12), "inference from PUP 4 planning value")
    add(f"slice litters for {a} KO animals, 1/8 cross", ceil(a / 0.875 - 1e-12), "inference")

# ---- SC13: null litters under one consistent null frequency
for f, nm in ((0.25, "1/4 at P0-P1 (REP)"), (0.065, "6.5 pct (PUP)"), (0.051, "5.1 pct (PUP)"), (0.195, "19.5 pct (PUP, other line)")):
    pup = ceil(24 / (7 * f) - 1e-9)
    rep = ceil(53 / (7 * f) - 1e-9)
    add(f"SC13 one frequency {nm}: pup litters / replacement litters (mode G) / sum", (pup, rep, pup + rep), "my recompute, both briefs priced at the same frequency")
add("SC13 as printed in the sheet", (53 + 31, 68 + 34, 18 + 31), "sheet A.1 / Table C D21")

# ---- Equivalence reach, margin tied to the pilot SD (PUP 16 / S398): Monte Carlo, my own code
rng = np.random.default_rng(420)
tcrit = {14: 1.7613, 22: 1.7171, 30: 1.6973, 38: 1.6860, 46: 1.6787}   # t(0.95, df)
def reach(n, reps=200000):
    x = rng.standard_normal((reps, n)); y = rng.standard_normal((reps, n))
    # pilot = first 5 per arm, blinded pooled SD of 10 animals with genotype ignored (9 df)
    pil = np.concatenate([x[:, :5], y[:, :5]], axis=1)
    margin = pil.std(axis=1, ddof=1)
    d = x.mean(axis=1) - y.mean(axis=1)
    sp = np.sqrt((x.var(axis=1, ddof=1) + y.var(axis=1, ddof=1)) / 2)
    se = sp * math.sqrt(2 / n)
    return float(np.mean((np.abs(d) + tcrit[2 * n - 2] * se) < margin))
def reach_known(n, reps=200000):
    x = rng.standard_normal((reps, n)); y = rng.standard_normal((reps, n))
    d = x.mean(axis=1) - y.mean(axis=1)
    sp = np.sqrt((x.var(axis=1, ddof=1) + y.var(axis=1, ddof=1)) / 2)
    se = sp * math.sqrt(2 / n)
    return float(np.mean((np.abs(d) + tcrit[2 * n - 2] * se) < 1.0))
def reach_indep(n, reps=200000):
    # ADV-398 model: the pilot SD (9 df) is independent of the final sample
    x = rng.standard_normal((reps, n)); y = rng.standard_normal((reps, n))
    margin = np.sqrt(rng.chisquare(9, reps) / 9)
    d = x.mean(axis=1) - y.mean(axis=1)
    sp = np.sqrt((x.var(axis=1, ddof=1) + y.var(axis=1, ddof=1)) / 2)
    se = sp * math.sqrt(2 / n)
    return float(np.mean((np.abs(d) + tcrit[2 * n - 2] * se) < margin))
for n in (8, 12, 16, 20, 24):
    add(f"equivalence reach n={n}: (a) pilot animals inside the final sample / (b) pilot SD independent (ADV-398 model) / (c) known margin 1.0 SD", (round(reach(n), 3), round(reach_indep(n), 3), round(reach_known(n), 3)), "own Monte Carlo 200000 draws, seed 420; compare PUP 220 (0.25 0.47 0.63 0.74 0.82) and S398 G1 (0.235 0.534 0.737 0.856 0.923)")

if __name__ == "__main__":
    for r in rows:
        print("\t".join(str(c) for c in r))
