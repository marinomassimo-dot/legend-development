"""ADV-488 recomputations (values printed in the sources; no dose figures).

Run: python3 -I recompute.py
Sources:
- Cheng 2020 (PMID 32000863) Fig. 7c printed values, mouse brain, one lane per genotype and region (P20 per legend).
- Banumurthy 2026 (DOI 10.1038/s41593-026-02414-w) Source Data Extended Data Fig. 1, sheet "Extended Data Figure 1",
  rows 6-10 (PF block) and rows 11-15 (CF block).
"""
import itertools
import math

# Fig. 7c: (pSer9 WT, pSer9 KO), (total WT, total KO) as printed, one decimal
FIG7C = {
    "cerebellum": ((2.7, 1.3), (2.2, 2.4)),
    "hippocampus": ((3.6, 2.0), (2.3, 2.6)),
    "cortex": ((3.9, 2.5), (2.2, 2.6)),
}
for region, ((pw, pk), (tw, tk)) in FIG7C.items():
    ratio = (pk / tk) / (pw / tw)
    vals = []
    for a, b, c, e in itertools.product([-0.05, 0.05], repeat=4):
        vals.append(((pk + a) / (tk + b)) / ((pw + c) / (tw + e)))
    print(f"Fig7c {region}: KO/WT of pSer9/total = {ratio:.4f}; rounding range {min(vals):.3f} to {max(vals):.3f}")

# Extended Data Fig. 1 (PF versus CF, kynurenic acid inhibition), baseline and drug amplitudes in pA (absolute values)
PF = [(206.816, 104.159), (195.042, 92.2246), (452.242, 237.618), (579.739, 214.657), (321.438, 178.192)]
CF = [(321.965, 98.4215), (450.974, 116.274), (237.528, 82.2839), (210.792, 77.0), (296.494, 54.5562)]
pf = [100 * (1 - b / a) for a, b in PF]
cf = [100 * (1 - b / a) for a, b in CF]
print("PF inhibition %", [round(x, 1) for x in pf])
print("CF inhibition %", [round(x, 1) for x in cf])


def mean_se(x):
    n = len(x)
    m = sum(x) / n
    s = math.sqrt(sum((v - m) ** 2 for v in x) / (n - 1))
    return m, s / math.sqrt(n)


(m1, s1), (m2, s2) = mean_se(pf), mean_se(cf)
t = (m2 - m1) / math.sqrt(s1 ** 2 + s2 ** 2)
print(f"PF {m1:.2f} +/- {s1:.2f}; CF {m2:.2f} +/- {s2:.2f}; Welch-type t = {t:.2f}")
# pooled-variance unpaired t, df = 8 (the test the legend names); two-sided p by numeric integration of the t density
sp = math.sqrt(((s1 * math.sqrt(5)) ** 2 + (s2 * math.sqrt(5)) ** 2) / 2)
tp = (m2 - m1) / (sp * math.sqrt(2 / 5))
df = 8
c = math.gamma((df + 1) / 2) / (math.sqrt(df * math.pi) * math.gamma(df / 2))
n = 200000
h = tp / n
area = sum(c * (1 + ((i + 0.5) * h) ** 2 / df) ** (-(df + 1) / 2) * h for i in range(n))
print(f"pooled unpaired t = {tp:.3f}, df 8, two-sided p = {1 - 2 * area:.4f} (sheet prints 0.0028)")

# Perampanel card, evidence block: neuronal-deletion hippocampus insert fraction
print("insert fraction contrast, percentage points:", round(55.06281668969012 - 38.04149445789121, 3))
