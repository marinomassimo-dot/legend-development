#!/usr/bin/env python3
"""Recompute the interaction sample size from the held Fig 7 variance bracket (PMID 32000863).

Input: fig7_quant_ethosuximide_lithium_sci_20261115/output/sd_bracket_fig7.tsv (read only).
Question: which panel supplies the wild-type variance behind "180 to 320 animals per cell",
and what changes if the ethosuximide experiment's own wild-type arm (Fig 7b) is used instead.
Unit: animals (mouse pups) per cell of a 2 genotype x 2 treatment design.
"""
import csv
import math
import sys

Z = 2.802            # two-sided alpha 0.05, power 0.80
D = math.log(0.7)    # ratio 0.7, the effect size assumed by the held bracket

rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))


def sig(panel, genotype, rho):
    """sigma_log of the PTZ-alone arm, across the hidden-bar rules."""
    v = [float(r["sigma_log_lognormal"]) for r in rows
         if r["panel"] == panel and r["genotype"] == genotype and r["arm"] == "PTZ" and float(r["rho"]) == rho]
    return min(v), max(v)


def n_interaction(s_ko, s_wt):
    return math.ceil((Z / D) ** 2 * 2 * (s_ko ** 2 + s_wt ** 2))


def mean_s(panel, genotype, arm):
    r = [r for r in rows if r["panel"] == panel and r["genotype"] == genotype and r["arm"] == arm][0]
    return float(r["mean_S"]), int(r["N"]), int(r["bins"])


print("arm means (stage, minutes with a usable reading):")
for panel in ("7b", "7d"):
    for g in ("+/+", "+/-", "-/-"):
        for arm in sorted({r["arm"] for r in rows if r["panel"] == panel and r["genotype"] == g}):
            m, n, b = mean_s(panel, g, arm)
            print(f"  {panel} {g} {arm}: mean_S {m:.3f}  N {n}  bins {b}")

cases = [("as held: KO 7b+7d, WT from 7d (lithium experiment)", ("7b", "7d"), "7d"),
         ("KO 7b only, WT from 7d", ("7b",), "7d"),
         ("ethosuximide experiment only: KO 7b, WT 7b (37 of 60 minutes usable)", ("7b",), "7b")]
for label, ko_panels, wt_panel in cases:
    lo_ko = min(sig(p, "-/-", 0.6)[0] for p in ko_panels)
    hi_ko = max(sig(p, "-/-", 1.0)[1] for p in ko_panels)
    lo_wt = sig(wt_panel, "+/+", 0.6)[0]
    hi_wt = sig(wt_panel, "+/+", 1.0)[1]
    print(f"{label}\n  sigma KO {lo_ko:.2f}-{hi_ko:.2f}, WT {lo_wt:.2f}-{hi_wt:.2f}; "
          f"interaction n per cell {n_interaction(lo_ko, lo_wt)}-{n_interaction(hi_ko, hi_wt)}")
