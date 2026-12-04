#!/usr/bin/env python3
"""ADV-440 receipt 2: arithmetic that the two briefs state in more than one place, and the basis of the reach-limit series.

Own check by the reading window; NOT recomputed by a second reader. Numpy only (no scipy): the t quantile is found by
numerical integration of the t density. Seeded; the Monte Carlo error at 400000 draws is about +/- 0.001.

Part 1: integer arithmetic of animals, litters and slices (every figure is a rounded-up quotient).
Part 2: equivalence reach (two one-sided t tests, true difference zero, margin in SD units) under two bases:
  KNOWN   the margin is a fixed multiple of the true SD (the exact value at 8 per arm is the 0.235 of the pup brief, Section 16);
  PILOT   the margin is the same multiple of the SD of a 10-animal pilot (9 degrees of freedom), independent of the study sample.
"""
import math
import numpy as np


def up(x):
    return int(math.ceil(x - 1e-9))


def part1():
    print("PART 1 arithmetic")
    print(" pup Stage 1 animals: A1-A4 8+8 each, S1 8+4 ->", 4 * 8 + 8, "KO,", 4 * 8 + 4, "controls,", 4 * 16 + 12, "animals")
    print(" pup Stage 2 animals: B1,B2 8+8, S2 8+4 ->", 3 * 8, "KO,", 2 * 8 + 4, "controls,", 2 * 16 + 12, "animals")
    print(" pup litters at 1.75 KO per litter: 40 KO ->", round(40 / 1.75, 1), "; 8 KO ->", round(8 / 1.75, 1), "; 16 KO ->", round(16 / 1.75, 1), "(Section 14 says 9.1, so 10)")
    for p in (0.065, 0.051, 0.195):
        print(" null litters at %.1f%% (7 pups): 8 KO -> %d ; 24 KO -> %d ; litters with any null pup %.0f%%" % (100 * p, up(8 / (7 * p)), up(24 / (7 * p)), 100 * (1 - (1 - p) ** 7)))
    print(" 24 KO at 1.75 per litter (conditional cross) ->", up(24 / 1.75))
    di_wt, di_ko = 170 / 53, 77 / 87
    print(" DI WT %.2f KO %.2f log ratio %.3f ; break-even SD 1.288/1.51 = %.3f ; half effect %.3f" % (di_wt, di_ko, math.log(di_ko / di_wt), 1.288 / 1.51, 0.644 / 1.51))
    y = 36 / 42
    print("PART 1b slices (burst fraction %.3f, yield 1.75 KO slices per animal)" % y)
    for b in (4, 9, 11, 13, 16, 20, 22):
        cut = up(b / y)
        print("  %2d bursting slices -> %2d to cut -> %d animals" % (b, cut, up(cut / 1.75)))
    for label, slices in (("addendum Stage 1, 3 arms x 11", 33), ("3 arms x 13 (brief reference clustered at 11 x 1.375 -> 16 bursting; 13 to cut)", 39),
                          ("3 arms x 16", 48), ("3 arms x 19", 57), ("slice brief Section 10.3 last row, 11 at middle level", 33),
                          ("same, 22 at middle level", 46), ("Section 12 'with the sizing'", 57), ("Section 12 verified share 0.68", 74),
                          ("4 arms x 11", 44), ("5 arms x 11", 55), ("4 arms x 16", 64), ("5 arms x 16", 80),
                          ("4 arms x 13", 52), ("4 arms x 19", 76), ("Section 10.3 Stage 1 at 11 / 22 / 4", 65), ("... at 22", 130), ("... at 4", 25)):
        print("  %-80s %3d slices -> %2d animals" % (label, slices, up(slices / 1.75)))
    print("  Section 12: 20 bursting slices -> %d to cut -> %d animals (text: 24 and 14)" % (up(20 / y), up(up(20 / y) / 1.75)))
    print("  Section 12: 74 / 57 = %.3f ; 57 + 17%% rig time is not a slice count" % (74 / 57))


def t_quantile(df, q=0.95):
    x = np.linspace(-60, 60, 600001)
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
    pdf = c * (1 + x * x / df) ** (-(df + 1) / 2)
    cdf = np.cumsum(pdf) * (x[1] - x[0])
    return float(x[np.searchsorted(cdf, q)])


def reach(n, delta, basis, rng, draws=400000):
    df = 2 * n - 2
    tc = t_quantile(df)
    dhat = rng.normal(0.0, math.sqrt(2.0 / n), draws)
    s = np.sqrt(rng.chisquare(df, draws) / df)
    if basis == "KNOWN":
        d = delta
    else:
        d = delta * np.sqrt(rng.chisquare(9, draws) / 9)
    return float(np.mean(np.abs(dhat) < d - tc * s * math.sqrt(2.0 / n)))


def part2():
    rng = np.random.default_rng(440)
    print("PART 2 equivalence reach at true difference zero")
    print(" per arm   KNOWN@1.0SD   PILOT@1.0SD   (pup brief: Section 8 older series 0.23 0.54 0.74 0.86 at 8,12,16,20; Section 16 0.25 0.47 0.63 0.74 0.82 at 8,12,16,20,24; exact known-SD 0.235 at 8)")
    for n in (8, 12, 16, 20, 24):
        print("  %3d       %.3f         %.3f" % (n, reach(n, 1.0, "KNOWN", rng), reach(n, 1.0, "PILOT", rng)))
    print(" smallest n per arm with reach >= 0.80, KNOWN basis (Section 16 states 32, 18 and 9 at margins 0.75, 1.0, 1.5 SD, basis not stated):")
    for delta in (0.75, 1.0, 1.5):
        for basis in ("KNOWN", "PILOT"):
            hit = None
            for n in range(4, 61):
                if reach(n, delta, basis, rng, 120000) >= 0.80:
                    hit = n
                    break
            print("  margin %.2f SD  %-5s  first n = %s" % (delta, basis, hit))


if __name__ == "__main__":
    part1()
    part2()
