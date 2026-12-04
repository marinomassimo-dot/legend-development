#!/usr/bin/env python3
"""ADV-443 cells 2 and 3 (hypothesis level, research use only; mouse genetics and slice counts; no drug, amount or individual).
Part A: explicit gamete enumeration of the crosses of the pup brief (Mendelian, unlinked, no selection).
        Wwox alleles: F = floxed, W = wild type.  Cre: C = Cre-positive (hemizygous transgene), 0 = Cre-negative.
Part B: arithmetic of the slice Stage 1 definitions from the printed inputs 36/42 bursting and 42/24 slices per animal.
Run:  python3 -I cross_and_stage1_adv443.py [output_file]
"""
import math, sys
from fractions import Fraction as Fr
from itertools import product


def gametes(genotype):
    """genotype = (allele1, allele2, cre) ; Cre is one transgene copy (C) or none (0); a hemizygous parent passes it to half."""
    a1, a2, cre = genotype
    out = []
    for a in (a1, a2):
        for c in ((1, 0) if cre == "C" else (0, 0)):
            out.append((a, c))
    return out  # four equally likely gametes


def cross(p1, p2):
    res = {}
    for g1, g2 in product(gametes(p1), gametes(p2)):
        wal = "".join(sorted([g1[0], g2[0]]))
        cre_copies = g1[1] + g2[1]
        cre = "Cre/Cre" if cre_copies == 2 else ("Cre+" if cre_copies == 1 else "Cre-")
        res[(wal, cre)] = res.get((wal, cre), 0) + Fr(1, 16)
    return res


LAB = {"FF": "floxed/floxed", "FW": "floxed/wild-type", "WW": "wild-type/wild-type"}
PUPS = 7          # pups per litter, the brief's planning value
NEED = 8          # knockouts per tissue arm


def describe(name, p1, p2, out):
    res = cross(p1, p2)
    out.append(f"\n{name}: parent 1 {p1[0]}{p1[1]} Cre {'+' if p1[2]=='C' else '-'}, parent 2 {p2[0]}{p2[1]} Cre {'+' if p2[2]=='C' else '-'}")
    ko = sum(v for (w, c), v in res.items() if w == "FF" and c != "Cre-")
    wtcre = sum(v for (w, c), v in res.items() if w == "WW" and c != "Cre-")
    for (w, c), v in sorted(res.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        tag = ""
        if w == "FF" and c != "Cre-":
            tag = "  <- KNOCKOUT"
        out.append(f"  {c:8s} {LAB[w]:22s} {str(v):>6s} = {float(v):.4f}{tag}")
    per_litter = float(ko) * PUPS
    litters = math.ceil(NEED / per_litter)
    out.append(f"  knockout share {ko} = {float(ko):.4f}; knockouts per litter of {PUPS}: {per_litter:.4f}; litters for {NEED} knockouts: {NEED}/{per_litter:.4f} = {NEED/per_litter:.2f} -> {litters}")
    out.append(f"  Cre-positive wild-type/wild-type (S-WT of Breton 2021) share: {wtcre} = {float(wtcre):.4f}")
    cre_neg_ff = res.get(("FF", "Cre-"), 0)
    out.append(f"  Cre-negative floxed/floxed share: {cre_neg_ff}; Cre-positive floxed/wild-type (any Cre copy number): {sum(v for (w,c),v in res.items() if w=='FW' and c!='Cre-')}")


def ceil_div(a, b):
    return math.ceil(a / b - 1e-12)


if __name__ == "__main__":
    out = []
    P = out.append
    P("# ADV-443 cell 2: control classes by cross (Mendelian enumeration over 16 gamete pairs)")
    describe("X1 = brief section 3 cross", ("F", "W", "C"), ("F", "F", "0"), out)
    describe("X1b = Cre carried by the floxed/floxed parent", ("F", "F", "C"), ("F", "W", "0"), out)
    describe("X2 = both parents floxed/wild-type, one Cre-positive", ("F", "W", "C"), ("F", "W", "0"), out)
    describe("X3 = both parents floxed/wild-type, both Cre-positive (transgene copy number then mixed)", ("F", "W", "C"), ("F", "W", "C"), out)

    P("\n# ADV-443 cell 3: slice Stage 1 arithmetic (inputs: 36 of 42 knockout slices burst = 6/7; 42 slices from 24 animals = 1.75 per animal)")
    BURST = Fr(36, 42)
    YIELD = Fr(42, 24)

    def cut(b):       # knockout slices to cut for b bursting slices (no intermediate rounding)
        return math.ceil(Fr(b) / BURST - Fr(1, 10**9))

    def animals(s):
        return math.ceil(Fr(s) / YIELD - Fr(1, 10**9))

    P("\n## Definition 1: brief section 10.3 table row 'Stage 1' (time control, complete block, competitive antagonist at B = 0.25, 0.5, 0.75; 5 arm-levels)")
    for b in (11, 22, 4):
        P(f"  {b} bursting per arm-level -> {cut(b)} cut per arm-level -> {5*cut(b)} slices -> {animals(5*cut(b))} animals   (brief prints 65/130/25 slices; 38/75/15 animals)")
    P("\n## Definition 2: brief section 10.3 last table row (same five arm-levels; 11 or 22 bursting at the middle level, 4 at the other four)")
    for mid in (11, 22):
        s = cut(mid) + 4 * cut(4)
        P(f"  middle {mid}: {cut(mid)} + 4 x {cut(4)} = {s} slices -> {animals(s)} animals   (brief prints 33/46 slices; 19/27 animals)")
    P("\n## Definition 3: brief section 10.3 series-slice sentence (one slice carries baseline, three levels and complete block; plus time-control slices)")
    s = cut(11) + cut(11)
    P(f"  {cut(11)} series + {cut(11)} time control = {s} slices -> {animals(s)} animals   (brief prints 26 and 15)")
    P("\n## Definition 4: addendum Stage 1 (vehicle, complete NMDAR block, AMPAR arm), also the Stage 1 of ADV-403 and of joint plan v1.2.1")
    s = 3 * cut(9)
    P(f"  existing budget, 9 bursting per arm: 3 x {cut(9)} = {s} slices -> {animals(s)} animals   (addendum prints 11 per arm and 19 animals)")
    s = 3 * cut(13)
    P(f"  clustered reference, 13 bursting per arm: 3 x {cut(13)} = {s} slices -> {animals(s)} animals   (addendum prints 28 animals clustered)")
    P("  ADV-403 sizing of the AMPAR arm (A3) only; time control (A1) and complete block (A2) stay at 9 bursting = 11 cut:")
    for label, bursting_a3 in (("30 bursting (R3 at correlation 0.5), all verified", Fr(30)),
                               ("20 bursting (R3 at correlation 0), all verified", Fr(20)),
                               ("30 bursting, verified share 0.68", Fr(30) / Fr(68, 100)),
                               ("30 bursting, verified share 0.45", Fr(30) / Fr(45, 100))):
        a3 = cut(bursting_a3)
        tot = cut(9) * 2 + a3
        P(f"    {label}: 11 + 11 + {a3} = {tot} slices -> {animals(tot)} animals")
    P("\n  57 = 11 + 11 + 35, 35 = 30 / (6/7); coincidence noted: 3 x 19 = 57 as well, but no sizing rule gives 19 slices per arm (19 is an animal count).")
    txt = "\n".join(out)
    print(txt)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as fh:
            fh.write(txt + "\n")
