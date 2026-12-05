"""ADV-490: two-sided Fisher exact test (standard library only) on the counts PRINTED in
Moseley et al. 2025 (PMID 41487117). Each row: (label, KO events, KO n, WT events, WT n).
Counts are animals (mouse, intrahippocampal kainate). Two-sided p = sum of the probabilities of all
tables with the same margins that are no more likely than the observed one."""
from math import comb

ROWS = [
    ("Fig 1A: convulsive SE, tau-/- 17/44 vs WT 42/49", 17, 44, 42, 49),
    ("Fig 2A: SRS after SE, tau-/- 10/17 vs WT 38/42", 10, 17, 38, 42),
    ("Fig 2B: SRS without SE, tau-/- 8/29 vs WT 2/7", 8, 29, 2, 7),
]


def fisher_two_sided(a, n1, c, n2):
    k = a + c
    total = comb(n1 + n2, k)
    prob = lambda x: comb(n1, x) * comb(n2, k - x) / total
    observed = prob(a)
    lo, hi = max(0, k - n2), min(n1, k)
    return sum(prob(x) for x in range(lo, hi + 1) if prob(x) <= observed * (1 + 1e-9))


for label, a, n1, c, n2 in ROWS:
    p = fisher_two_sided(a, n1, c, n2)
    print(f"{label}: KO {100*a/n1:.2f}% WT {100*c/n2:.2f}% diff {100*a/n1-100*c/n2:+.2f} points, two-sided Fisher p={p:.3g}")
print("denominator check: Fig 2A N + Fig 2B N for tau-/- =", 17 + 29, "vs Fig 1A N =", 44, "; WT:", 42 + 7, "vs", 49)
