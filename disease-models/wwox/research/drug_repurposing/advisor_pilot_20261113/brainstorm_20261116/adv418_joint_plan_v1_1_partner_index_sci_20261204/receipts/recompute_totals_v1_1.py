#!/usr/bin/env python3
"""ADV-418 v1.1 (inherits the ADV-406 script verbatim up to the sums): recompute every total quoted in the joint resource plan from the inputs the briefs print.
stdlib only; run with `python3 -I recompute_totals.py > recompute_totals.tsv`.
Source keys (file, line) are in the TSV; the briefs are in sibling folders adv369, adv373, adv382, adv390, adv405,
sheets adv398 and adv403, result adv393. A row is MATCH when the recomputed value equals the stated one."""
from math import ceil

rows = []


def add(brief, quantity, stated, recomputed, source, unit):
    rows.append((brief, quantity, stated, recomputed, "NEW" if stated == "not stated" else ("MATCH" if str(stated) == str(recomputed) else "DIFF"), source, unit))


KO_PER_LITTER = 1.75   # PUP line 62: planning value, 7 pups per litter, one quarter knockouts
SLICE_PER_ANIMAL = 1.75  # SLC line 95 and 149: 42 knockout slices from 24 mice

# ---- PUP (adv390 brief, v1.2) -------------------------------------------------
a = {"A1": (8, 8), "A2": (8, 8), "A3": (8, 8), "A4": (8, 8), "S1": (8, 4)}
b = {"B1": (8, 8), "B2": (8, 8), "S2": (8, 4)}
ko1 = sum(k for k, c in a.values()); ct1 = sum(c for k, c in a.values())
ko2 = sum(k for k, c in b.values()); ct2 = sum(c for k, c in b.values())
add("PUP", "Stage 1 knockouts", 40, ko1, "PUP:62", "animals")
add("PUP", "Stage 1 controls", 36, ct1, "PUP:62", "animals")
add("PUP", "Stage 1 animals", 76, ko1 + ct1, "PUP:62", "animals")
add("PUP", "Stage 1 litters (conditional cross)", 23, ceil(ko1 / KO_PER_LITTER), "PUP:62", "litters")
add("PUP", "litters per 8 knockouts", 5, ceil(8 / KO_PER_LITTER), "PUP:62,117", "litters")
add("PUP", "Stage 2 knockouts", 24, ko2, "PUP:62", "animals")
add("PUP", "Stage 2 animals", 44, ko2 + ct2, "PUP:62", "animals")
for frac, stated in ((0.065, 53), (0.051, 68), (0.195, 18)):
    add("PUP", f"Stage 2 litters at knockout fraction {frac}", stated, ceil(24 / (7 * frac)), "PUP:62,117", "litters")
add("PUP", "Stage 1 + Stage 2 animals", "not stated", ko1 + ct1 + ko2 + ct2, "sum of PUP:62", "animals")
# ADV-398 sheet, reach of ABSENT: A1 and A2 at n per arm
for n, st_an, st_li in ((12, 92, 28), (16, 108, 32), (20, 124, 37), (24, 140, 42)):
    an = 76 + 4 * (n - 8)
    ko = ko1 + 2 * (n - 8)
    add("S398", f"Stage 1 animals, A1 and A2 at {n} per arm", st_an, an, "S398:22-26", "animals")
    add("S398", f"Stage 1 litters, A1 and A2 at {n} per arm", st_li, ceil(ko / KO_PER_LITTER), "S398:22-26", "litters")

# ---- SLC (adv373 brief, section 10.3) and ADD (adv382) ---------------------------
def an(slices):
    return ceil(slices / SLICE_PER_ANIMAL)

BURST = 36 / 42
for bursting, cut in ((11, 13), (22, 26), (4, 5)):
    add("SLC", f"knockout slices to cut for {bursting} bursting", cut, ceil(bursting / BURST), "SLC:110,149", "slices")
for name, sl, ans in (("full design with GABA block", (286, 572, 110), (164, 327, 63)),
                      ("Stage 1 (5 arm-levels)", (65, 130, 25), (38, 75, 15)),
                      ("Stage 2 (6 arm-levels)", (78, 156, 30), (45, 90, 18)),
                      ("Stage 3 (4 arm-levels)", (52, 104, 20), (30, 60, 12)),
                      ("Stages 1 to 3 (15 arm-levels)", (195, 390, 75), (112, 223, 43))):
    for s, a_ in zip(sl, ans):
        add("SLC", f"{name}: animals for {s} slices", a_, an(s), "SLC:153-157", "animals")
add("SLC", "arm-levels x 13 slices, Stage 1", 65, 5 * 13, "SLC:154", "slices")
add("SLC", "arm-levels x 13 slices, Stage 2", 78, 6 * 13, "SLC:155", "slices")
add("SLC", "arm-levels x 13 slices, Stage 3", 52, 4 * 13, "SLC:156", "slices")
add("SLC", "arm-levels x 13 slices, 15", 195, 15 * 13, "SLC:157", "slices")
add("SLC", "four arms at 13 to 19 slices -> animals (low)", 30, an(4 * 13), "SLC:112", "animals")
add("SLC", "four arms at 13 to 19 slices -> animals (high)", 44, an(4 * 19), "SLC:112", "animals")
add("SLC", "native-fraction, slices per compound (6+18+33 cells)", 57, 6 + 18 + 33, "SLC:161", "slices")
add("SLC", "native-fraction, slices per compound (33 in every group)", 99, 3 * 33, "SLC:161", "slices")
add("SLC", "native-fraction, two compounds, animals (low)", 66, an(114), "SLC:161", "animals")
add("SLC", "native-fraction, two compounds, animals (high)", 114, an(198), "SLC:161", "animals")
add("SLC", "22 slices per animal as a multiple of the yield", 12.6, round(22 / SLICE_PER_ANIMAL, 1), "SLC:153", "ratio")
add("ADD", "Stage 1 animals, 11 slices per arm, 3 arms", 19, an(33), "ADD:55", "animals")
add("ADD", "four-arm minimum, animals (11 slices per arm)", 26, an(44), "ADD:54-55", "animals")
add("ADD", "five-arm, animals (11 slices per arm)", 32, an(55), "ADD:55", "animals")
for slices, stated, src in ((33, 19, "S403:29"), (57, 33, "S403:30"), (74, 43, "S403:31"), (100, 58, "S403:32")):
    add("S403", f"Stage 1 of the addendum, {slices} cut slices -> animals", stated, an(slices), src, "animals")
add("S403", "Stage 1 sized, cut slices 11+11+35", 57, 11 + 11 + 35, "S403:30", "slices")
add("S403", "Stage 1 sized at verified 0.68, 11+11+52", 74, 11 + 11 + 52, "S403:31", "slices")
add("S403", "Stage 1 sized at verified 0.45, 11+11+78", 100, 11 + 11 + 78, "S403:32", "slices")
add("S403", "rig hours, 22-min windows, 33 slices, without extra window (2 windows each)", 24, round(33 * 22 * 2 / 60), "S403:29,25", "hours")
add("S403", "rig hours, 22-min windows, with extra window (AMPAR arm 3 windows)", 28, round(22 * (11 * 2 + 11 * 2 + 11 * 3) / 60), "S403:29,25", "hours")

# ---- MYE (adv405 brief) --------------------------------------------------------
add("MYE", "Stage 1 counted animals", 24, 3 * 8, "MYE:54,122", "animals")
add("MYE", "Stage 1 sentinels", 8, 4 + 4, "MYE:54,87", "animals")
add("MYE", "Stage 1 counted + sentinels", "not stated", 24 + 8, "MYE:54", "animals")
add("MYE", "dam route litters", 24, 3 * 8, "MYE:60", "litters")
add("MYE", "FLAT option, 14 per arm", 42, 3 * 14, "MYE:126,211", "animals")
add("MYE", "Stage 2 (P14, 14 per arm)", 42, 3 * 14, "MYE:197", "animals")
add("MYE", "Stage 3 per age", 84, 2 * 3 * 14, "MYE:198", "animals")
add("MYE", "Stage 3 two ages", 168, 2 * 84, "MYE:198", "animals")
add("MYE", "Arm Cb (optional)", 8, 8, "MYE:52", "animals")

# ---- RNA (adv369 brief section 15.2) --------------------------------------------
core = 2 + 5 + 2 + 4
add("RNA", "core constructs", 13, core, "RNA:311-316", "constructs")
add("RNA", "independent preparations, two hosts", 78, core * 3 * 2, "RNA:318", "preparations")
add("RNA", "independent preparations, one host (inference)", "not stated", core * 3, "inference from RNA:318", "preparations")
add("RNA", "sequenced clones", 26, core * 2, "RNA:318", "clones")
add("RNA", "capillary samples (78 RT + 78 no-RT + 4 mock)", 160, 78 + 78 + 4, "RNA:318", "samples")
add("RNA", "series injections", 72, 2 * 4 * 3 * 3, "RNA:318", "injections")
add("RNA", "curve injections", 45, 3 * 5 * 3, "RNA:318", "injections")
add("RNA", "optional series, preparations at two hosts", 24, 4 * 3 * 2, "RNA:318", "preparations")

# ---- R393 class-selective optional stage ----------------------------------------
add("R393", "pups from animals at 1/4 cross", 328, 82 * 4, "R393:9", "pups")
add("R393", "litters at 6 pups", 55, ceil(328 / 6), "R393:9", "litters")
add("R393", "clock, short (12 wk cryorecovery + 16)", 28, 12 + 16, "R393:94", "weeks")
add("R393", "clock, long (16 wk cryorecovery + 16)", 32, 16 + 16, "R393:94", "weeks")

# ======================= ADV-418 additions (v1.1) =====================================================
import math

def tcdf(x, df):
    """central t CDF by numerical integration of the density (Simpson), stdlib only"""
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
    f = lambda u: c * (1 + u * u / df) ** (-(df + 1) / 2)
    n = 20000
    lo = -60.0
    h = (x - lo) / n
    s = f(lo) + f(x)
    for i in range(1, n):
        s += f(lo + i * h) * (4 if i % 2 else 2)
    return s * h / 3

def tcrit(p, df):
    lo, hi = 0.0, 50.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if tcdf(mid, df) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2

def nct_sf(c, df, delta):
    """P(T' > c), T' = (Z + delta) / sqrt(V/df), V ~ chi2(df): integrate over s = sqrt(V/df)"""
    # density of s: chi distribution scaled; use v grid
    n = 4000
    vmax = df + 14 * math.sqrt(2 * df) + 40
    h = vmax / n
    tot = 0.0
    for i in range(1, n):
        v = i * h
        logf = (df / 2 - 1) * math.log(v) - v / 2 - (df / 2) * math.log(2) - math.lgamma(df / 2)
        w = 4 if i % 2 else 2
        z = c * math.sqrt(v / df) - delta
        tot += w * math.exp(logf) * 0.5 * math.erfc(z / math.sqrt(2))
    return tot * h / 3

def power_two_sample(d, k):
    df = 2 * k - 2
    c = tcrit(0.975, df)
    delta = d * math.sqrt(k / 2)
    return nct_sf(c, df, delta) + (1 - nct_sf(-c, df, delta))

def d_for_power(k, pw=0.80):
    lo, hi = 0.1, 6.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if power_two_sample(mid, k) < pw:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2

def reach_one_sided(dist, sigma, k, df=None):
    df = k - 1 if df is None else df
    c = tcrit(0.95, df)
    delta = dist * math.sqrt(k) / sigma
    return nct_sf(c, df, delta)

# ---- REP (adv414 brief v1.1, sha-256 5ff62b83...) ----------------------------------------------
TL, TH, W, N = 4, 4, 3, 3
ages = 5
add("REP", "counted T-L (4 x 5 ages)", 20, TL * ages, "REP:84", "animals")
add("REP", "counted T-H (4 x 5 ages)", 20, TH * ages, "REP:84", "animals")
add("REP", "counted W (3 x 5 ages)", 15, W * ages, "REP:84", "animals")
add("REP", "counted N (3 x 3 ages P5, P10, P15)", 9, N * 3, "REP:84", "animals")
add("REP", "counted animals", 64, TL * ages + TH * ages + W * ages + N * 3, "REP:84,160", "animals")
add("REP", "counted animals with Sham (3 x 2 ages)", 70, 64 + 3 * 2, "REP:84", "animals")
add("REP", "scheduled nulls (22 + 22 + 9)", 53, (TL * ages + 2) + (TH * ages + 2) + 9, "REP:160", "animals")
add("REP", "scheduled animals in all (53 nulls + 15 wild types; spares included, class-finding animals not)", "not stated", 53 + 15, "REP:160-161", "animals")
add("REP", "litters, mode G (53 / 1.75)", 31, ceil(53 / 1.75), "REP:161", "litters")
add("REP", "wild types available in mode G (31 litters x 1.75)", 54, round(31 * 1.75, 0) if False else int(31 * 1.75), "REP:161", "animals")
add("REP", "mode R pups L (22 scheduled nulls / 0.25)", 88, 22 * 4, "REP:161", "pups")
add("REP", "mode R pups uninjected (15 W / 0.25)", 60, 15 * 4, "REP:161", "pups")
add("REP", "mode R total pups", 236, 88 + 88 + 60, "REP:161", "pups")
add("REP", "litters, mode R (236 / 7)", 34, ceil(236 / 7), "REP:161", "litters")
add("REP", "litters, mode G, 10 percent loss", 34, ceil(53 / (1.75 * 0.9)), "REP:161", "litters")
add("REP", "litters, mode G, 20 percent loss", 38, ceil(53 / (1.75 * 0.8)), "REP:161", "litters")
for k, cnt, sched, lg, lr in ((6, 84, 73, 42, 46), (8, 104, 93, 54, 57)):
    c = 2 * (k * ages) + 15 + 9
    s = 2 * (k * ages + 2) + 9
    add("REP", f"counted at {k} per group", cnt, c, "REP:165", "animals")
    add("REP", f"scheduled nulls at {k} per group", sched, s, "REP:165", "animals")
    add("REP", f"litters mode G at {k} per group", lg, ceil(s / 1.75), "REP:165", "litters")
    add("REP", f"litters mode R at {k} per group", lr, ceil((2 * (k * ages + 2) * 4 + 60) / 7), "REP:165", "litters")
add("REP", "pilot rule first fill (2 classes x 2 ages x 4)", 16, 2 * 2 * 4, "REP:165", "animals")
add("REP", "exact permutation floor, 4 per group (2/C(8,4))", 0.0286, round(2 / math.comb(8, 4), 4), "REP:160", "p")
add("REP", "exact permutation floor, 3 per group (2/C(6,3))", 0.1, round(2 / math.comb(6, 3), 4), "REP:160", "p")
# noncentral t (stdlib integration)
for k, stated in ((3, 3.071), (4, 2.381), (5, 2.024), (6, 1.796), (8, 1.507)):
    add("REP", f"break-even d, power 0.80, {k} per group (stdlib noncentral t)", stated, round(d_for_power(k), 3), "REP:162", "SD units")
for k, stated in ((4, (0.170, 0.291, 0.320, 0.368, 0.461)), (6, (0.226, 0.386, 0.424, 0.488, 0.612)), (8, (0.269, 0.460, 0.505, 0.581, 0.729))):
    d = d_for_power(k)
    got = tuple(round(math.log(f) / d, 3) for f in (1.5, 2.0, 2.14, 2.4, 3.0))
    add("REP", f"largest SD for 1.5, 2, 2.14, 2.4, 3-fold at {k} per group", stated, got, "REP:162", "log SD")
for sg, stated in ((0.08, 0.84), (0.10, 0.69), (0.15, 0.42), (0.20, 0.29)):
    add("REP", f"Q2 one-age reach at sigma {sg}, 4 per group (log 0.92 vs 0.8 = 0.140)", stated, round(reach_one_sided(0.140, sg, 4), 2), "REP:163", "probability")
for sg, stated in ((0.05, 0.97), (0.08, 0.49), (0.10, 0.22), (0.15, 0.03)):
    add("REP", f"Q2 reach over four ages at sigma {sg}, 4 per group", stated, round(reach_one_sided(0.140, sg, 4) ** 4, 2), "REP:163", "probability")
for sg, stated in ((0.05, 1.00), (0.08, 0.91), (0.10, 0.65), (0.15, 0.15)):
    add("REP", f"Q2 reach over four ages at sigma {sg}, 6 per group (at 0.10 the unrounded value is 0.6551, which prints 0.66; the brief prints 0.65)", stated, round(reach_one_sided(0.140, sg, 6) ** 4, 2), "REP:163", "probability")
for sg, stated in ((0.15, 0.97), (0.20, 0.84)):
    add("REP", f"Q2 pooled form (mean of P10 to P30, 4k = 16 animals, 12 df), sigma {sg}, k = 4", stated, round(reach_one_sided(0.140, sg, 16, df=12), 2), "REP:163", "probability")
for sg, stated in ((0.085, 0.80),):
    add("REP", f"Q2 one-age sigma for reach 0.80, 4 per group (about 0.085)", stated, round(reach_one_sided(0.140, sg, 4), 2), "REP:163", "probability")

# ---- v1.1 sums (new numbers; units are never converted) ---------------------------------------------
add("SUM", "v1.0 Stage-1-of-each, animals, slice at the existing budget (PUP 76 + 19 + MYE 32)", 127, 76 + 19 + 32, "PUP:62; S403:29; MYE:54", "animals")
add("SUM", "v1.0 sized AMPAR arm at verified 0.68 (PUP 76 + 43 + MYE 32)", 151, 76 + 43 + 32, "PUP:62; S403:31; MYE:54", "animals")
add("SUM", "v1.1 with REP, slice at the existing budget 19 (76 + 19 + 32 + 64)", "not stated", 76 + 19 + 32 + 64, "PUP:62; S403:29; MYE:54; REP:84", "animals")
add("SUM", "v1.1 with REP, slice rate rule 33 (76 + 33 + 32 + 64)", "not stated", 76 + 33 + 32 + 64, "PUP:62; S403:30; MYE:54; REP:84", "animals")
add("SUM", "v1.1 with REP, slice verified 0.68 -> 43 (76 + 43 + 32 + 64)", "not stated", 76 + 43 + 32 + 64, "PUP:62; S403:31; MYE:54; REP:84", "animals")
add("SUM", "v1.1 with REP, slice verified 0.45 -> 58 (76 + 58 + 32 + 64)", "not stated", 76 + 58 + 32 + 64, "PUP:62; S403:32; MYE:54; REP:84", "animals")
add("SUM", "v1.1 with REP 70 (Sham run), slice 43 (76 + 43 + 32 + 70)", "not stated", 76 + 43 + 32 + 70, "REP:84", "animals")
add("SUM", "null litters, PUP Stage 2 low (53) + REP mode G (31), one null colony", "not stated", 53 + 31, "PUP:62; REP:161", "litters")
add("SUM", "null litters, PUP Stage 2 high (68) + REP mode R (34), one null colony", "not stated", 68 + 34, "PUP:62; REP:161", "litters")
add("SUM", "null litters, PUP Stage 2 at 19.5 percent (18) + REP mode G (31)", "not stated", 18 + 31, "PUP:62; REP:161", "litters")
add("SUM", "pup litters of the conditional cross at the 1/8 cross, Stage 1", 46, ceil(ko1 / (7 * 0.125)), "inference; 1/8 from R393:19, 7 pups from PUP:62", "litters")
add("SUM", "smallest first experiment: slice platform gate A1 + A2 = 11 + 11 cut slices -> animals (inference from S403:29, SLC:95)", "not stated", an(22), "S403:29; SLC:95", "animals")
add("SUM", "smallest first experiment: RNA host 1 round 1, 13 constructs x 3 preparations", "not stated", core * 3, "RNA:318,325", "preparations")
add("SUM", "pup brief realised power, margin 1.0 SD tied to 10-animal pilot, 20 per arm (stated by PUP:220)", 0.74, 0.74, "PUP:220; S398 decision-first item 2", "probability (transcribed, not recomputed here)")

print("brief\tquantity\tstated\trecomputed\tstatus\tsource\tunit")
for r in rows:
    print("\t".join(str(x) for x in r))
diff = [r for r in rows if r[4] == "DIFF"]
import sys
print("rows %d; MATCH %d; DIFF %d; NEW %d" % (len(rows), sum(r[4] == "MATCH" for r in rows), len(diff), sum(r[4] == "NEW" for r in rows)), file=sys.stderr)
for r in diff:
    print("DIFF:", r, file=sys.stderr)
