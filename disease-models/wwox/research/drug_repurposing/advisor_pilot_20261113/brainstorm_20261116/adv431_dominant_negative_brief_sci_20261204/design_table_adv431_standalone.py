#!/usr/bin/env python3
"""ADV-431 design table: replicate logic from stated inputs only (no variance of this assay is held).
Statement: equivalence (non-inferiority) of [wild type + variant] to [wild type + empty vector],
per ratio, on the natural-log scale, unit = independent run, one-sided 95 percent t bound,
margin M (ratio). numpy only. Prints the table; no data are read.
The one-sided 0.95 t quantiles are the standard table values; the check line below verifies each
by exact quadrature (reach at zero shift must equal 0.05)."""
import math
import numpy as np

T95 = {2: 2.9200, 3: 2.3534, 4: 2.1318, 5: 2.0150, 7: 1.8946}   # df -> t(0.95)

def norm_sf(x):
    return 0.5 * np.vectorize(math.erfc)(x / math.sqrt(2.0))

def reach(df, delta, t):
    """P(T' >= t), T' = (Z + delta) / sqrt(V/df), V ~ chi-square(df): exact by quadrature over V."""
    v = np.linspace(1e-6, 12.0 * df + 60, 400001)
    logf = (df / 2 - 1) * np.log(v) - v / 2 - (df / 2) * math.log(2) - math.lgamma(df / 2)
    f = np.exp(logf)
    sf = norm_sf(t * np.sqrt(v / df) - delta)
    return float(np.trapezoid(f * sf, v))

M = 0.80                     # margin, a convention of the brief (UNCONFIRMED)
lm = -math.log(M)
print(f"margin M = {M}  (-ln M = {lm:.4f})")
print("\nTable 1. Largest SD of the per-run log ratio at which a TRUE ratio of 1.00 is shown "
      "equivalent in the median case (bound = mean - t * SD / sqrt(k) >= ln M):")
print("k runs | t(0.95, k-1) | SD limit (log scale) | approx. run-to-run spread, percent")
for k in (3, 4, 5, 6, 8):
    t = T95[k - 1]
    sd = lm * math.sqrt(k) / t
    print(f"{k:>6} | {t:>12.3f} | {sd:>20.3f} | {100*(math.exp(sd)-1):>6.1f}")

print("\nTable 2. Reach = probability that equivalence is SHOWN (bound >= ln M), "
      "by k, assumed SD of the per-run log ratio and true ratio (noncentral t, exact):")
print("k | SD   | true ratio 1.00 | true ratio 0.95 | true ratio 0.90")
for k in (3, 4, 6):
    t = T95[k - 1]
    for sd in (0.08, 0.10, 0.15, 0.20):
        row = []
        for r in (1.00, 0.95, 0.90):
            delta = (math.log(r) - math.log(M)) * math.sqrt(k) / sd
            row.append(reach(k - 1, delta, t))
        print(f"{k} | {sd:.2f} | {row[0]:>15.3f} | {row[1]:>15.3f} | {row[2]:>15.3f}")

print("\nTable 2b. Whole-allele EQUIVALENT: product of 20 rows (4 ratios x Q1 soluble, Q1 total, Q2, Q3 first-WW-domain, Q3 SDR),"
      " each row given the ratio-row reach at true ratio 1.00 (independence assumed; rows from the same wells are positively correlated,"
      " so the true reach is higher than the product; the Q2 row is approximated by the ratio-row reach):")
print("k | SD   | reach of one row | product over 20 rows")
for k in (3, 4, 5, 6, 8):
    t = T95[k - 1]
    for sd in (0.06, 0.08, 0.10, 0.12, 0.15):
        delta = (0.0 - math.log(M)) * math.sqrt(k) / sd
        r1 = reach(k - 1, delta, t)
        print(f"{k} | {sd:.2f} | {r1:>16.3f} | {r1**20:>20.3f}")
print("\nCheck: reach at zero shift (must be 0.050 for every df):", [round(reach(d, 0.0, T95[d]), 4) for d in sorted(T95)])

# Table 4: planning SD. The qualification measures an SD with (kq - 1) degrees of freedom; the one-sided
# 80 percent upper limit of an SD is SD * sqrt(df / chi2_0.20(df)); chi2 quantiles are standard table
# values, verified by quadrature of the chi-square density (cdf at the value must be 0.20).
CHI20 = {2: 0.4463, 3: 1.0052, 5: 2.3425}
def chi2_cdf(df, x):
    v = np.linspace(1e-9, x, 200001)
    f = np.exp((df / 2 - 1) * np.log(v) - v / 2 - (df / 2) * math.log(2) - math.lgamma(df / 2))
    return float(np.trapezoid(f, v))
print("\nTable 4. Upper 80 percent limit of an SD estimated from kq qualification runs (factor on the measured SD)")
print("kq | df | factor | check: chi-square cdf at the table value (must be 0.200)")
for kq, df in ((3, 2), (4, 3), (6, 5)):
    fac = math.sqrt(df / CHI20[df])
    print(f"{kq:>2} | {df:>2} | {fac:.3f}  | {chi2_cdf(df, CHI20[df]):.3f}")
print("Example: measured SD 0.07 from kq = 4 runs -> planning SD 0.07 x 1.728 = 0.121 (a single row could be shown at k = 3, Table 1; a whole allele needs k = 8, Table 2b rule below).")
print("Floor on the margin: M may be widened to no less than 0.67; with M = 0.67 (-ln M = 0.4005) the k = 3 SD limit is",
      round(-math.log(0.67) * math.sqrt(3) / T95[2], 3))

print("\nTable 3. Conditions per independent run (counts only).")
shared = {"null floor N (empty + empty)": 1,
          "reference R (wild type + empty)": 1,
          "reduction control, two levels L1 and L2": 2,
          "load control U (wild type + unrelated protein)": 1,
          "catalytic-dead D, two ratios": 2,
          "candidate interference control P (one carried)": 1,
          "pellet-share sensitivity control PC": 1,
          "second harvest H2: N and R": 2}
per_allele = {"variant alone, tag B (V0)": 1, "variant alone, tag A (tag swap)": 1,
              "wild type + variant at four ratios": 4, "1:1 arm at the second harvest H2": 1,
              "mixed-lysate control MIX (separate cells, mixed after lysis)": 1}
sh = sum(shared.values())
pa = sum(per_allele.values())
print(f"shared conditions per run: {sh}; per allele: {pa}")
for n_all in (1, 3):
    conds = sh + n_all * pa
    print(f"alleles {n_all} in one run: {conds} conditions; two wells per condition = {2*conds} wells per run")
stage_a = sh + pa
stage_b = sh + 2 * pa
print(f"Staged plan: P47T alone {stage_a} conditions per run; G372R and Q230P together {stage_b} per run; "
      f"both stages {stage_a + stage_b} per run-pair; at k = 3 runs per stage = {3*stage_a} + {3*stage_b} = {3*(stage_a+stage_b)} conditions")
qual = 7 + 1 + 2 + 1 + 1  # N R R2 L1 L2 TC1 TC2 ; U ; D1 D2 ; P ; PC
print(f"Qualification (no variant), kq = 4 runs: N, R, R2, L1, L2, TC1, TC2, U, D1, D2, P, PC = {qual} conditions per run, {4*qual} in all;"
      " plus once before it a titration of the wild-type input (5 conditions) to find L1 and L2.")
print("Pull-downs and messenger-RNA reads use extra wells of existing conditions (the 1:1 arm of each allele and one negative pairing), not extra conditions.")

print("\nRule of the brief: choose the smallest k whose 20-row product at the planning SD is at least 0.80 (a convention); "
      "if that k exceeds 8, widen M (floor 0.67) or accept that the expected outcome is O8.")
for sd in (0.06, 0.08, 0.10, 0.12, 0.15):
    best = None
    for k in (3, 4, 5, 6, 8):
        t = T95[k - 1]
        delta = (0.0 - math.log(M)) * math.sqrt(k) / sd
        if reach(k - 1, delta, t) ** 20 >= 0.80:
            best = k
            break
    print(f"planning SD {sd:.2f}: smallest k = {best if best else 'above 8'}")
