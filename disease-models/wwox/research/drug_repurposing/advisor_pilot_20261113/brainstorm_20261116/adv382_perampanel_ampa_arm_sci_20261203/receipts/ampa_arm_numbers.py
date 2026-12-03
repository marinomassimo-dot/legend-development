"""ADV-382: numbers for the AMPAR-block arm of the P13-P17 slice panel.
Stdlib only; run with  python3 -I ampa_arm_numbers.py
Every input is a printed number (label beside it) or an assumption marked ASSUMED; nothing is fitted.
No drug amount appears anywhere: block is expressed as a measured fraction.
"""
from math import comb, sqrt, exp, ceil, floor
from statistics import NormalDist

N = NormalDist()
ZA = N.inv_cdf(0.975)
ZB = N.inv_cdf(0.80)

# ---------- printed inputs ----------
SKO_BURST, SKO_TOTAL, SKO_MICE = 36, 42, 24     # Breton 2021 Results 2.1; unit slice; mouse
SLICES_PER_ANIMAL = SKO_TOTAL / SKO_MICE        # 1.75
P_BURST = SKO_BURST / SKO_TOTAL                 # 0.857
RESTING = {"S-WT": -79.25, "S-HT": -75.51, "S-KO": -73.62}   # Breton Table 1 via ADV-360 (mV; pyramidal)
DIGBY_SEM, DIGBY_N = 3.9, 5                      # Digby 2017 Fig 5B: block 80.5 +/- 3.9 percent (SEM), n = 5 cells, mouse entorhinal layer III
DAPV_EB = (0.07, 0.10); DAPV_N = 6               # ADV-368 input e as carried by ADV-373 (type of bar not stated)
MG_MM = 1.3                                      # Breton ACSF magnesium (incubation medium; recording Mg not stated)


def binom_cdf(k, n, p):
    if k < 0:
        return 0.0
    return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(0, min(k, n) + 1))


# ---------- A. Mg unblock arithmetic (class-knowledge model, NOT a held datum) ----------
def unblock(v, mg=MG_MM):
    # Jahr and Stevens 1990 form: B = 1/(1 + [Mg]/3.57 exp(-0.062 V)); V in mV
    return 1.0 / (1.0 + mg / 3.57 * exp(-0.062 * v))

print("## A. NMDAR Mg-unblock fraction, Jahr-Stevens form, 1.3 mM Mg (model arithmetic; assumptions: single Mg, no glycine/subunit dependence)")
base = unblock(RESTING["S-KO"])
for lab, v in list(RESTING.items()) + [("-60 mV", -60.0), ("-50 mV", -50.0), ("-40 mV", -40.0), ("-30 mV", -30.0)]:
    u = unblock(v)
    print(f"{lab:7s} V {v:7.2f} mV | open fraction {u:.4f} | fold over S-KO rest {u / base:5.2f} | fold over S-WT rest {u / unblock(RESTING['S-WT']):5.2f}")
print(f"S-KO over S-WT resting shift: fold {unblock(RESTING['S-KO']) / unblock(RESTING['S-WT']):.2f} (ADV-360 got 1.40)")
print("Same at 1.0 and 2.0 mM Mg (recording Mg is not stated in the paper):")
for mg in (1.0, 2.0):
    print(f"Mg {mg}: S-KO over S-WT rest {unblock(RESTING['S-KO'], mg) / unblock(RESTING['S-WT'], mg):.2f}; -50 mV over S-KO rest {unblock(-50, mg) / unblock(RESTING['S-KO'], mg):.2f}; -40 mV over S-KO rest {unblock(-40, mg) / unblock(RESTING['S-KO'], mg):.2f}")

# ---------- B. cells needed to state the achieved block ----------
sd_block = DIGBY_SEM * sqrt(DIGBY_N)
print(f"\n## B. Cells to state the achieved fast-EPSC block fraction (SD from Digby SEM {DIGBY_SEM} x sqrt({DIGBY_N}) = {sd_block:.2f} percentage points; SD of a different tool at its own tested amount: a proxy, not the spread of this arm)")
# t quantiles via small table (two-sided 95 percent)
T95 = {2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145,
       15: 2.131, 16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093, 20: 2.086, 25: 2.064, 30: 2.045}
def tq(df):
    ks = sorted(T95)
    if df <= 14:
        return T95[df] if df in T95 else T95[min(k for k in ks if k >= df)]
    z = ZA   # Cornish-Fisher expansion of the Student t quantile for df > 14
    return z + (z**3 + z) / (4 * df) + (5 * z**5 + 16 * z**3 + 3 * z) / (96 * df**2)
for half in (3.0, 5.0, 10.0):
    n = 2
    while tq(n - 1) * sd_block / sqrt(n) > half:
        n += 1
    print(f"half-width +/- {half:.0f} points: {n} cells (t-based; normal approximation {ceil((ZA * sd_block / half) ** 2)})")

# ---------- C. bursting slices per arm to end or keep E1 (persistence test) ----------
print("\n## C. Bursting slices per arm for the persistence test at verified high block (exact binomial; slices treated as independent)")
print("Rule: E1 (AMPAR-gated; true silent share q1) is rejected when the silent count k <= floor(0.40 n); E2 (persistence; true silent share q2 incl. noise) is retained.")
print("Smallest n from which, for every n up to n+9: P(k <= floor(0.40 n) | q1) <= 0.05 (wrong end of E1) and P(k <= floor(0.40 n) | q2) >= 0.80 (power to end E1 when E2 is true).")
def n_end_e1(q1, q2, cutfrac=0.40, alpha=0.05, power=0.80, nmax=200):
    def ok(n):
        c = floor(cutfrac * n + 1e-12)
        return binom_cdf(c, n, q1) <= alpha and binom_cdf(c, n, q2) >= power
    for n in range(1, nmax):
        if all(ok(m) for m in range(n, n + 10)):
            return n
    return None
print("q2 (silent share if E2 true) | q1=0.60 | q1=0.70 | q1=0.80")
tabC = {}
for q2 in (0.0, 0.10, 0.20):
    tabC[q2] = [n_end_e1(q1, q2) for q1 in (0.60, 0.70, 0.80)]
    print(f"{q2:.2f} | " + " | ".join(str(x) for x in tabC[q2]))
print("Mirror: smallest n to reject E2 (observed silent count > floor(0.40 n)) with error <= 0.05 under q2 and power >= 0.80 under q1:")
def n_end_e2(q1, q2, cutfrac=0.40, alpha=0.05, power=0.80, nmax=200):
    def ok(n):
        c = floor(cutfrac * n + 1e-12)
        return (1 - binom_cdf(c, n, q2)) <= alpha and (1 - binom_cdf(c, n, q1)) >= power
    for n in range(1, nmax):
        if all(ok(m) for m in range(n, n + 10)):
            return n
    return None
print("q2 | q1=0.60 | q1=0.70 | q1=0.80")
for q2 in (0.0, 0.10, 0.20):
    print(f"{q2:.2f} | " + " | ".join(str(n_end_e2(q1, q2)) for q1 in (0.60, 0.70, 0.80)))
REF_N = tabC[0.10][1]
print(f"reference cell (q2 0.10, q1 0.70): {REF_N} bursting slices per arm")

# ---------- D. animals ----------
print("\n## D. Animals for the staged design (each drug arm its own slice; slow-dissociation agents are not washed out within a slice: ASSUMED for the AMPAR class until M-A7 is measured)")
def animals(arms, nb):
    cut = ceil(nb / P_BURST)                 # knockout slices to cut per arm
    tot = cut * arms
    return cut, tot, ceil(tot / SLICES_PER_ANIMAL), cut   # animals at printed yield; animals if one slice per arm per animal
print("scenario | arms | bursting slices per arm | S-KO slices per arm | total S-KO slices | animals at printed 1.75 per animal | animals if every animal gives one slice per arm")
scen = [
    ("Stage 1: vehicle, complete NMDAR block, AMPAR block at verified high level", 3),
    ("ADV-373 minimum (NAM, GluN2A inhibitor, partial competitive block, vehicle)", 4),
    ("ADV-373 minimum plus one AMPAR arm", 5),
    ("Stage 2 matched curve: vehicle + competitive block at 3 levels + AMPAR block at 3 levels", 7),
    ("Stage 2 plus the GABA-block replicate of the AMPAR arm at the highest and one intermediate level", 9),
]
for nm, arms in scen:
    for nb in (REF_N, ceil(REF_N * 1.375)):   # 1.375 = 1 + 0.75 x 0.5 (design effect at an ICC of 0.5, ASSUMED, as in ADV-373)
        cut, tot, an, an1 = animals(arms, nb)
        print(f"{nm} | {arms} | {nb} | {cut} | {tot} | {an} | {an1}")

# ---------- E. late-recurrence charge row, inherited ----------
print("\n## E. Late-recurrence charge at matched effect (inherited from ADV-373 section D; no variance exists for an AMPAR arm)")
def n_two_sample(sd, delta):
    return 2 * ((ZA + ZB) * sd / delta) ** 2 + ZA ** 2 / 4
for lab, sdl in (("bar read as SEM", [b * sqrt(DAPV_N) for b in DAPV_EB]), ("bar read as SD", list(DAPV_EB))):
    for d in (0.15,):
        out = [ceil(n_two_sample(s, d)) for s in sdl]
        print(f"{lab} | difference {d:.2f} | slices per arm {out[0]} to {out[1]}")
print(f"\nprinted yield {SKO_TOTAL}/{SKO_MICE} = {SLICES_PER_ANIMAL:.2f} slices per animal; bursting share {P_BURST:.3f}")
