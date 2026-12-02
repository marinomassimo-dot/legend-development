"""ADV-373: counts, recording time and sample sizes for the P13-P17 slice panel.
Stdlib only; run with  python3 -I slice_panel_counts_and_samples.py
Every input is a printed number (label beside it); nothing is fitted.
"""
from math import comb, sqrt, log, ceil
from statistics import NormalDist

N = NormalDist()
ZA = N.inv_cdf(0.975)   # two-sided alpha 0.05
ZB = N.inv_cdf(0.80)    # power 0.80

# ---------------- printed inputs ----------------
RATES = {"2.29 per min (Breton main text, Results 2.1)": 2.29,
         "0.84 per min (Breton Supplementary Table S1, row baseline)": 0.84}
SKO_BURST, SKO_TOTAL, SKO_MICE = 36, 42, 24          # Results 2.1, slices; mice
SLICES_PER_ANIMAL_PRINTED = SKO_TOTAL / SKO_MICE      # 1.75
P_BURST = SKO_BURST / SKO_TOTAL                       # 0.857
DONG = {"PV": (3.0, 7), "SST": (6.3, 6)}              # SEM (percentage points), n slices; Dong 2026 Fig 5g
# Mierau 2004 (WO-11 note): 14 pts difference, bootstrap 0 to 34, n 10 treated / 15 control cells
MIERAU_CI = (0.0, 34.0); MIERAU_N = (10, 15)
# d-APV delayed evoked response (ADV-368 input e): remaining 0.41 (graph read), error bar 0.07 to 0.10, type not stated, n = 6 slices
DAPV_EB = (0.07, 0.10); DAPV_N = 6


def binom_cdf(k, n, p):
    return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(0, k + 1))


def binom_sf_ge(k, n, p):  # P(X >= k)
    return 1 - binom_cdf(k - 1, n, p) if k > 0 else 1.0


# ---------------- A. counts in one slice: conditional sign test ----------------
def two_sided_reject_region(n, alpha=0.05):
    """Largest k with 2*P(X<=k | n, .5) <= alpha (reject when events in drug window <= k)."""
    k = -1
    while True:
        if 2 * binom_cdf(k + 1, n, 0.5) <= alpha:
            k += 1
        else:
            return k


def power_counts(n, r):
    """Total events n (baseline + drug window, equal windows), true reduction r; power of the exact two-sided test."""
    p = (1 - r) / (2 - r)         # share of events in the drug window
    k = two_sided_reject_region(n)
    if k < 0:
        return 0.0
    return binom_cdf(k, n, p)


def n_for_power(r, target=0.80, nmax=4000):
    # power is not monotone for small n (discreteness): take the first n from which every n up to n+20 meets the target
    ok = None
    for n in range(4, nmax):
        if power_counts(n, r) >= target:
            if all(power_counts(m, r) >= target for m in range(n, n + 20)):
                return n
    return None


print("## A. Events and recording time per slice (exact conditional binomial, two-sided alpha 0.05, power 0.80, equal windows)")
print("reduction | total events | baseline events | min at 2.29/min | min at 0.84/min | design x2 (events clustered, SPREAD NOT PRINTED) baseline events | min at 2.29 | min at 0.84")
rowsA = []
for r in (0.25, 0.50, 0.75, 0.90):
    n = n_for_power(r)
    base = n / (2 - r)
    t1 = base / 2.29; t2 = base / 0.84
    rowsA.append((r, n, base, t1, t2))
    print(f"{int(r*100):>3}% | {n} | {base:.1f} | {t1:.1f} | {t2:.1f} | {2*base:.0f} | {2*t1:.1f} | {2*t2:.1f}")
print("Note: the baseline window and the drug window are each this long; washout and recovery windows are extra.")
print("Expected events in 10 min: baseline 22.9 (2.29) and 8.4 (0.84).")

# ---------------- B. per-slice readout (ADV-368 step 3 rejection rules) ----------------
print("\n## B. Baseline-bursting slices per arm for the per-slice readout (silent against slowed); exact binomial, slices treated as independent")
print("Rule 1 (graded mapping G rejected): observed silent fraction >= 0.30 among baseline-bursting slices (ADV-368 step 3).")
print("Null noise rate q0 = share of slices that fall silent for reasons other than the drug (NOT printed: sensitivity 0.05 and 0.10).")
print("Smallest n with P(obs >= 30% | q0) <= 0.05 and P(obs >= 30% | true silent q) >= 0.80:")
print("q0 | q=0.40 | q=0.50 | q=0.60")
def smallest_n_rule1(q, q0, thr=0.30, power=0.8, alpha=0.05, nmax=300):
    # first n from which the conditions hold for the next 10 n as well (discreteness)
    def ok(n):
        k = ceil(thr * n - 1e-12)
        return binom_sf_ge(k, n, q0) <= alpha and binom_sf_ge(k, n, q) >= power
    for n in range(1, nmax):
        if all(ok(m) for m in range(n, n + 10)):
            return n
    return None
rowsB1 = {}
for q0 in (0.05, 0.10):
    rowsB1[q0] = [smallest_n_rule1(q, q0) for q in (0.40, 0.50, 0.60)]
    print(f"{q0:.2f} | " + " | ".join(str(x) for x in rowsB1[q0]))
print("Rule 2 (threshold mapping T rejected): observed silent fraction <= 0.10 (and median rate ratio <= 0.65, rate arm not computed here).")
print("Smallest n with P(obs <= 10% | q_T = 0.30) <= 0.05 and P(obs <= 10% | noise q0) >= 0.80:")
def smallest_n_rule2(q0, q_T=0.30, thr=0.10, power=0.8, alpha=0.05, nmax=300):
    def ok(n):
        k = int(thr * n + 1e-12)
        return binom_cdf(k, n, q_T) <= alpha and binom_cdf(k, n, q0) >= power
    for n in range(1, nmax):
        if all(ok(m) for m in range(n, n + 10)):
            return n
    return None
for q0 in (0.0, 0.05):
    print(f"q0 {q0:.2f} | n = {smallest_n_rule2(q0)}")
print("Clustering of slices within animal (ICC NOT printed; slices per animal 1.75 printed): design effect 1 + 0.75 x ICC")
nb_ref = rowsB1[0.10][1]
print(f"reference n (q0 0.10, q 0.50) = {nb_ref} bursting slices per arm")
for icc in (0.0, 0.2, 0.5):
    nb = ceil(nb_ref * (1 + 0.75 * icc))
    sl = ceil(nb / P_BURST)
    print(f"ICC {icc}: bursting slices {nb}, S-KO slices to cut {sl}, animals at 1.75 slices per animal {ceil(sl/SLICES_PER_ANIMAL_PRINTED)} (per arm)")
print("Arms table (each arm its own slices; slow-dissociation agents are not washed out):")
print("arms | bursting slices per arm | S-KO slices per arm | total S-KO slices | animals at the printed 1.75 slices per animal | animals if each animal supplies one slice per arm")
for arms in (3, 4, 6):
    for nb in (nb_ref, ceil(nb_ref * 1.375)):
        sl = ceil(nb / P_BURST)
        tot = sl * arms
        print(f"{arms} | {nb} | {sl} | {tot} | {ceil(tot/SLICES_PER_ANIMAL_PRINTED)} | {sl}")

# ---------------- C. native fraction (cells) ----------------
def n_two_sample(sd, delta):
    return 2 * ((ZA + ZB) * sd / delta) ** 2 + ZA ** 2 / 4   # Guenther t-correction

sdPV = DONG["PV"][0] * sqrt(DONG["PV"][1])
sdSST = DONG["SST"][0] * sqrt(DONG["SST"][1])
se_diff = (MIERAU_CI[1] - MIERAU_CI[0]) / (2 * ZA)             # SE of a difference of group means from the bootstrap interval
sdMierau = se_diff / sqrt(1 / MIERAU_N[0] + 1 / MIERAU_N[1])
print("\n## C. Native-fraction contrast, cells per type (two-sample, two-sided 0.05, power 0.80, normal approximation with a t correction)")
print(f"SD from Dong Fig 5g, mean +/- SEM: PV {sdPV:.2f}, SST {sdSST:.2f} percentage points (SD = SEM x sqrt n)")
print(f"SD recovered from the Mierau bootstrap 0 to 34 as a difference of means with n 10 and 15: SE of difference {se_diff:.2f}, within-group SD {sdMierau:.1f} (crude; an asymmetric bootstrap interval)")
print("delta (points) | SD 7.9 (PV-like) | SD 15.4 (SST-like) | SD 21.2 (Mierau-derived)")
rowsC = {}
for d in (10, 15, 20):
    r = [n_two_sample(s, d) for s in (sdPV, sdSST, sdMierau)]
    rowsC[d] = r
    print(f"{d} | {ceil(r[0])} | {ceil(r[1])} | {ceil(r[2])}")
print("\nAnimals per genotype for the cells per type above (delta 15), m = cells per type per animal (NOT printed anywhere), ICC NOT printed -> sensitivity only; design effect 1+(m-1)*ICC")
print("SD source | cells per type (ICC 0) | m | animals at ICC 0 | ICC 0.2 | ICC 0.5")
for name, s in (("PV-like 7.9", sdPV), ("SST-like 15.4", sdSST), ("Mierau-derived 21.2", sdMierau)):
    nc = ceil(n_two_sample(s, 15))
    for m in (2, 3):
        out = []
        for icc in (0.0, 0.2, 0.5):
            de = 1 + (m - 1) * icc
            out.append(ceil(nc * de / m))
        print(f"{name} | {nc} | {m} | {out[0]} | {out[1]} | {out[2]}")

# ---------------- D. late-recurrence charge at matched total charge ----------------
print("\n## D. Late-recurrence charge, slices per arm (one slice per animal per arm not assumed)")
print("Only printed spread: d-APV remaining delayed response 0.41, error bar 0.07 to 0.10, TYPE NOT STATED, n = 6 slices (ADV-368 input e, graph read).")
print("If the bar is an SEM: SD = bar x sqrt(6); if it is an SD: SD = bar.")
for lab, sdlist in (("bar read as SEM", [b * sqrt(DAPV_N) for b in DAPV_EB]), ("bar read as SD", list(DAPV_EB))):
    for d in (0.10, 0.15, 0.20):
        out = [ceil(n_two_sample(s, d)) for s in sdlist]
        print(f"{lab} | SD {sdlist[0]:.3f} to {sdlist[1]:.3f} | difference in remaining fraction {d:.2f} | slices per arm {out[0]} to {out[1]}")

print("\n## E. Animal-level floor")
print(f"printed S-KO yield {SKO_TOTAL} slices / {SKO_MICE} mice = {SLICES_PER_ANIMAL_PRINTED:.2f} per animal; bursting share {P_BURST:.3f}; d-APV arm 5 slices / 3 animals = {5/3:.2f}; evoked d-APV 6 slices / 3 animals = 2.0")
