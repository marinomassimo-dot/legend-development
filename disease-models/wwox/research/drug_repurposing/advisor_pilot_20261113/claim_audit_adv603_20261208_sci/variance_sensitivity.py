#!/usr/bin/env python3
"""ADV-603: sensitivity of the "animals per cell" interaction figure to which Fig 7 (PMID 32000863) arm supplies the
wild-type variance. Unit: mouse pups per cell of a 2 genotype x 2 treatment design. Species: mouse.
Reads (read only): fig7_quant_ethosuximide_lithium_sci_20261115/output/sd_bracket_fig7.tsv.
Same formula as ADV-600's interaction_n_check.py: n = ceil((z/ln 0.7)^2 * 2 * (s_ko^2 + s_wt^2)), z = 2.802
(two-sided alpha 0.05, power 0.80), s = sigma_log of the per-animal stage-time summary under a lognormal approximation.
Limitation printed with the result: sigma_log is derived from SEM x sqrt(N) and an ASSUMED within-animal correlation
(rho 0.6 to 1.0); rho is not measured in the figure.
Usage: python3 -I variance_sensitivity.py <sd_bracket_fig7.tsv>
"""
import csv
import math
import sys

Z = 2.802
D = math.log(0.7)
rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))


def sig(panel, geno, arm, rho):
    v = [float(r["sigma_log_lognormal"]) for r in rows
         if r["panel"] == panel and r["genotype"] == geno and r["arm"] == arm and float(r["rho"]) == rho]
    return min(v), max(v)


def n_int(s_ko, s_wt):
    return math.ceil((Z / D) ** 2 * 2 * (s_ko ** 2 + s_wt ** 2))


print("arm\tbins_read_of_60\tN\tmean_S\tsigma_log_rho0.6\tsigma_log_rho1.0")
for panel, geno, arm in [("7b", "+/+", "PTZ"), ("7b", "+/+", "PTZ+ETS"), ("7b", "+/-", "PTZ"), ("7b", "+/-", "PTZ+ETS"),
                         ("7d", "+/+", "PTZ"), ("7d", "+/-", "PTZ"), ("7b", "-/-", "PTZ"), ("7d", "-/-", "PTZ")]:
    r = [x for x in rows if x["panel"] == panel and x["genotype"] == geno and x["arm"] == arm and float(x["rho"]) == 0.6][0]
    print(f'{panel} {geno} {arm}\t{r["bins"]}\t{r["N"]}\t{float(r["mean_S"]):.3f}\t{sig(panel, geno, arm, 0.6)[0]:.2f}\t{sig(panel, geno, arm, 1.0)[1]:.2f}')

ko_lo = min(sig("7b", "-/-", "PTZ", 0.6)[0], sig("7d", "-/-", "PTZ", 0.6)[0])
ko_hi = max(sig("7b", "-/-", "PTZ", 1.0)[1], sig("7d", "-/-", "PTZ", 1.0)[1])
ko_b = (sig("7b", "-/-", "PTZ", 0.6)[0], sig("7b", "-/-", "PTZ", 1.0)[1])
print("\ncase\tinteraction_n_per_cell (rho 0.6 .. rho 1.0)")
cases = [
    ("knockout 7b+7d; wild type PTZ-alone 7d (lithium experiment; ADV-061 held)", (ko_lo, ko_hi), ("7d", "+/+", "PTZ")),
    ("knockout 7b only; wild type PTZ-alone 7b (37 of 60 minutes read; ADV-600)", ko_b, ("7b", "+/+", "PTZ")),
    ("knockout 7b only; wild type PTZ+ETS arm 7b (60 of 60 minutes read; drug n.s. in wild type by the authors)", ko_b, ("7b", "+/+", "PTZ+ETS")),
    ("knockout 7b only; heterozygote PTZ-alone 7b (27 of 60 minutes read)", ko_b, ("7b", "+/-", "PTZ")),
    ("knockout 7b only; heterozygote PTZ+ETS 7b (60 of 60 minutes read)", ko_b, ("7b", "+/-", "PTZ+ETS")),
    ("knockout 7b only; wild type PTZ-alone 7d", ko_b, ("7d", "+/+", "PTZ")),
]
for label, (klo, khi), (p, g, a) in cases:
    wlo, whi = sig(p, g, a, 0.6)[0], sig(p, g, a, 1.0)[1]
    print(f"{label}\t{n_int(klo, wlo)} .. {n_int(khi, whi)}")
