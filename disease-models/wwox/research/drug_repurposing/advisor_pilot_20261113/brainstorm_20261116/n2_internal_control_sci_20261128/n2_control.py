"""Arithmetic only, on values already held in the repository (no image, no download).

N2 per-slice markers: ADV-314 readback (adv314_repudi_cap_components_sci_20261128/arith_adv314.py).
N1 means 2.43 and 3.17 ms: same readback. N1 per-slice values are not stored, so SD(N1) is swept.
Slopes: HE ADV-307 per_slice.tsv (Rictor deposit; not a Wwox line).
"""
import csv
import pathlib
from math import log, sqrt
from statistics import mean, median, stdev

HERE = pathlib.Path(__file__).resolve().parent
N2 = {"ctrl": [12.91, 8.19, 4.79, 3.65, 4.29, 5.5, 6.75, 7.4], "ko": [16.2, 14.57, 5.57, 3.51, 6.13, 6.6, 6.75, 7.1]}
N1 = {"ctrl": 2.43, "ko": 3.17}
Z = (1.96 + 0.8416) ** 2

d_mean = (mean(N2["ko"]) - N1["ko"]) - (mean(N2["ctrl"]) - N1["ctrl"])
d_median_n2 = (median(N2["ko"]) - N1["ko"]) - (median(N2["ctrl"]) - N1["ctrl"])
shift = N1["ko"] - N1["ctrl"]
hyp = {"offset": 0.0, "prop_all": shift * (mean(N2["ctrl"]) / N1["ctrl"] - 1), "prop_N1_only": -shift}
print(f"D from means {d_mean:+.2f} ms; D with N2 medians (N1 means) {d_median_n2:+.2f} ms")
print("predicted D: " + ", ".join(f"{k} {v:+.2f}" for k, v in hyp.items()))
s2 = {g: stdev(v) for g, v in N2.items()}
print(f"SD of N2 per slice: control {s2['ctrl']:.2f}, S-KO {s2['ko']:.2f} ms")

pairs = [("offset", "prop_all"), ("offset", "prop_N1_only"), ("prop_all", "prop_N1_only")]
for s1 in (0.3, 0.5, 1.0):
    # Var(N2-N1) lies between (s2-s1)^2 and (s2+s1)^2 whatever the within-slice correlation.
    for label, sign in (("best-case pairing", -1), ("unrelated", 0), ("worst case", 1)):
        var = {g: (s2[g] ** 2 + s1 ** 2) if sign == 0 else (s2[g] + sign * s1) ** 2 for g in s2}
        half = 2.145 * sqrt(var["ctrl"] / 8 + var["ko"] / 8)
        pooled = (var["ctrl"] + var["ko"]) / 2
        need = {f"{a}/{b}": 2 * Z * pooled / (hyp[a] - hyp[b]) ** 2 for a, b in pairs}
        inside = [k for k, v in hyp.items() if abs(v - d_mean) <= half]
        print(f"SD(N1) {s1}: {label:18s} interval {d_mean - half:+.2f}..{d_mean + half:+.2f}; "
              f"hypotheses inside: {len(inside)} of 3; slices per group "
              + ", ".join(f"{k} {v:.0f}" for k, v in need.items()))

rows = list(csv.DictReader(open(HERE.parents[2] / "rictor_slope_adv307_he_20261128" / "per_slice.tsv"), delimiter="\t"))
slopes = {}
for r in rows:
    slopes.setdefault(r["genotype"], []).append(float(r["slope_ms_per_mm"]))
sd = {g: stdev(v) for g, v in slopes.items()}
base = mean(slopes["Control"])
print("Rictor per-slice slope SD, ms/mm: " + ", ".join(f"{g} {v:.2f}" for g, v in sd.items()) + f"; control mean {base:.2f}")
ratio = N1["ko"] / N1["ctrl"]  # fractional slowing if the whole N1 latency shift were propagation
delta = base * (ratio - 1)
for label, var in (("control SD only", sd["Control"] ** 2), ("pooled SD", mean([v ** 2 for v in sd.values()]))):
    print(f"distance series, {label}: slope difference {delta:.2f} ms/mm (ln {log(ratio):.3f}) needs "
          f"{2 * Z * var / delta ** 2:.1f} slices per group (normal approximation)")
