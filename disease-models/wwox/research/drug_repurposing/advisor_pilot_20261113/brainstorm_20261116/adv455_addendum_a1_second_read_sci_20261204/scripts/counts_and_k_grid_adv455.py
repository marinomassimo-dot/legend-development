#!/usr/bin/env python3
"""ADV-455 part 3b (own script, written before arm_counts_adv451.py was opened): per-product conditions, the +48/+80,
138->186, 230->310, +12/+20, 81/135 figures, and the smallest-k table for 16, 20 and 28 rows with the grid 3..8
including 7. Inputs are only the structure stated in A1 section A6 and brief v1.1 sections 6 and 8.
Reach of one row (true ratio 1.00): P(one-sided 95 pct t lower bound of the geometric mean >= M), exact, by quadrature
of the non-central t (no scipy).   python3 -I counts_and_k_grid_adv455.py"""
import math

M = 0.80


def chi2_pdf(v, df):
    return math.exp((df / 2 - 1) * math.log(v) - v / 2 - (df / 2) * math.log(2) - math.lgamma(df / 2))


def sf_nct(t, df, delta, n=4000):
    """P(T >= t), T = (Z + delta)/sqrt(V/df), Z~N(0,1), V~chi2(df). Composite Simpson over v."""
    hi = df + 14 * math.sqrt(2 * df) + 40
    h = hi / n
    tot = 0.0
    for i in range(n + 1):
        v = max(i * h, 1e-12)
        w = 1 if i in (0, n) else (4 if i % 2 else 2)
        z = t * math.sqrt(v / df) - delta
        tot += w * chi2_pdf(v, df) * 0.5 * math.erfc(z / math.sqrt(2))
    return tot * h / 3


def tcrit(df):
    lo, hi = 0.0, 20.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if sf_nct(mid, df, 0.0) > 0.05:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def reach(k, sd, m=M):
    df = k - 1
    return sf_nct(tcrit(df), df, -math.log(m) * math.sqrt(k) / sd)


print("t crit (one-sided 0.95):", {k: round(tcrit(k - 1), 4) for k in range(3, 9)})
print("\nCheck against brief v1.1 Table 2 (one-row reach, true ratio 1.00): printed 0.902 / 0.782 / 0.950 / 0.928")
for k, sd in ((3, 0.08), (3, 0.10), (4, 0.10), (6, 0.15)):
    print(f"  k={k} SD={sd}: {reach(k, sd):.3f}")
print("Table 1 limits (median case, SD at which lower bound = M): printed k=3 0.132, 4 0.190, 5 0.234, 6 0.271, 8 0.333")
print("  ", {k: round(-math.log(M) * math.sqrt(k) / tcrit(k - 1), 3) for k in (3, 4, 5, 6, 8)},
      " M=0.67,k=3:", round(-math.log(0.67) * math.sqrt(3) / tcrit(2), 3))

SDS = [0.06, 0.08, 0.10, 0.12, 0.15]
GRID_WITH7 = [3, 4, 5, 6, 7, 8]
GRID_NO7 = [3, 4, 5, 6, 8]
R = {(k, sd): reach(k, sd) for k in range(3, 9) for sd in SDS}


def smallest_k(n, sd, grid):
    for k in grid:
        if R[(k, sd)] ** n >= 0.80:
            return k
    return None


print("\nProduct of n rows at k, per SD (n = 16, 20, 28):")
for n in (16, 20, 28):
    print(f" n={n}")
    for sd in SDS:
        print("   SD %.2f: " % sd + "  ".join(f"k{k}={R[(k, sd)] ** n:.3f}" for k in range(3, 9)))

print("\nSmallest k (>= 0.80), grid 3..8 including 7  |  grid without 7 (3,4,5,6,8):")
print("SD    | n=16 w7  no7 | n=20 w7  no7 | n=28 w7  no7")
changed = []
for sd in SDS:
    row = []
    for n in (16, 20, 28):
        a, b = smallest_k(n, sd, GRID_WITH7), smallest_k(n, sd, GRID_NO7)
        row.append((a, b))
        if a != b:
            changed.append((n, sd, a, b))
    print("%.2f  | " % sd + " | ".join(f"{str(a):>5} {str(b):>5}" for a, b in row))
print("rows whose smallest k changes when 7 is added to the grid:", changed)
print("\nValues quoted in A1 (reach of the product at the smallest k): n=16: SD0.08 k4 -> %.3f (A1 0.88), SD0.10 k5 -> %.3f (A1 0.86), SD0.12 k6 -> %.3f (A1 0.80)"
      % (R[(4, 0.08)] ** 16, R[(5, 0.10)] ** 16, R[(6, 0.12)] ** 16))
print("Brief 1.1 Table 2b quotes (20 rows): SD.06 k3 0.70; SD.08 k4 0.85; SD.10 k5 0.83, k4 0.36; SD.12 k8 0.98, k6 0.76; SD.15 k8 0.71 ->")
print("   computed: " + "; ".join(f"SD{sd} k{k} {R[(k, sd)] ** 20:.2f}" for sd, k in ((0.06, 3), (0.08, 4), (0.10, 5), (0.10, 4), (0.12, 8), (0.12, 6), (0.15, 8))))
print("   SD .12 k7 (20 rows) = %.3f" % (R[(7, 0.12)] ** 20))
print("A1 sentence: 'needs one more run than the brief's column at spreads 0.08, 0.10 and 0.12' (28 rows vs 20 rows):")
for sd in (0.06, 0.08, 0.10, 0.12, 0.15):
    print(f"   SD {sd}: 28 rows k={smallest_k(28, sd, GRID_WITH7)}, 20 rows k={smallest_k(20, sd, GRID_WITH7)}")
print("A1 sentence 'at SD 0.10 one such statement is reached with probability about 0.78' (k=3): %.3f" % R[(3, 0.10)])
print("A1 sentence 'AT WILD-TYPE LEVEL needs SD below about 0.13 at k=3': limit %.3f" % (-math.log(M) * math.sqrt(3) / tcrit(2)))

# ---- condition counts, from the stated structure only
shared = {"N": 1, "R": 1, "L1+L2": 2, "U": 1, "D1+D2": 2, "P": 1, "PC": 1, "N+R at 2nd harvest": 2}
S = sum(shared.values())
per_allele = 8      # V0, V0-swap, 4 ratios, 1:1 at second harvest, MIX
print("\nshared per run:", S, shared)
stage1, stage2 = S + per_allele, S + 2 * per_allele
print("stage 1 per run:", stage1, " stage 2 per run:", stage2)
for k in (3, 5):
    base = k * (stage1 + stage2)
    print(f"k={k}: brief after qualification {base}")
    stepA = 2 * 2 * k
    stepB_one = 6 * k
    full = 2 * per_allele * k
    own = (S + 2 * per_allele) * k
    print(f"   Step A both: +{stepA} -> {base + stepA};  Step B one product: +{stepB_one};  full arm in stage 2: +{full} -> {base + full};  own stage: +{own} -> {base + own}")
    qual = 12 * 4
    print(f"   qualification {qual}; in all: brief {base + qual}, with full arm {base + full + qual}; independent runs: 4+2k={4 + 2 * k}, own stage 4+3k={4 + 3 * k}")
print("Step A + Step B both products =", 4 * 3 + 12 * 3, "at k=3 (should equal the full arm 48)")
print("rows: product 4x4 =", 16, "; brief per allele 4x5 =", 20, "; Q4 3 controls x 4 statements =", 12, "; 16+12 =", 28)
print("Q4 if counted per ratio (D and U at 1:1 and 3:1) = 3 x 4 x 2 =", 3 * 4 * 2, "; product rows + that =", 16 + 24)
