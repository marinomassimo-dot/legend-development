"""ADV-399 own check: cells needed to state an achieved block g (addendum section 6). Stdlib only.
Input: 80.5 +/- 3.9 percent, SEM, n = 5 cells (Digby 2017, PMID 27838344, Fig. 5B; mouse entorhinal layer III). SD = SEM x sqrt(5).
Half-width h in percentage points; n solves T(df = n-1) * SD / sqrt(n) <= h (t-based) or (1.96 * SD / h)^2 (normal).
Run: python3 -I g_cells_check.py
"""
import math

sd = 3.9 * math.sqrt(5)
# two-sided 97.5 percent t quantiles by df
T = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228,
     11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131, 16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093, 20: 2.086}
print("SD = %.2f points" % sd)
for h in (5, 10):
    normal = math.ceil((1.96 * sd / h) ** 2)
    n_t = next(n for n in range(2, 21) if T[n - 1] * sd / math.sqrt(n) <= h)
    print("half-width +/- %d: normal approximation %d cells; t-based %d cells" % (h, normal, n_t))
