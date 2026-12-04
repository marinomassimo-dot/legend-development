#!/usr/bin/env python3
"""ADV-463 own recount of the sixth row (variant interference test), brief v1.3 basis.

Written before the brief's script (delta_counts_adv452.py) was opened. Standard library only.
Replicate unit: the independent run (cell line, no animals). Not medical advice; no dose.

One-row reach, true ratio rho, planning SD sigma, k runs, margin M = 0.80:
  the one-sided 95 percent t bound of the mean log ratio must exceed ln M.
  reach = E_u[ Phi( (a_eff*sqrt(k))/sigma - t_{0.95,k-1} * u ) ],  u = sqrt(chi2_{k-1}/(k-1)),
  a_eff = ln(1/M) + ln(rho).
Whole-allele product = reach(rho = 1) ** rows.
"""
import math

M = 0.80
A = math.log(1 / M)


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def chi_pdf(x, nu):
    if x <= 0:
        return 0.0
    return math.exp((nu / 2 - 1) * math.log(x) - x / 2 - (nu / 2) * math.log(2) - math.lgamma(nu / 2))


def expect_over_u(func, nu, n=40000, upper=None):
    """E[func(u)] for u = sqrt(chi2_nu / nu), Simpson on x = chi2."""
    upper = upper or (nu + 40 * math.sqrt(2 * nu) + 60)
    h = upper / n
    s = 0.0
    for i in range(n + 1):
        x = i * h
        w = 1 if i in (0, n) else (4 if i % 2 else 2)
        if x == 0:
            fx = chi_pdf(1e-300, nu) * func(0.0) if nu > 2 else (0.5 * func(0.0) if nu == 2 else 0.0)
        else:
            fx = chi_pdf(x, nu) * func(math.sqrt(x / nu))
        s += w * fx
    return s * h / 3


def t95(df):
    lo, hi = 0.5, 10.0
    for _ in range(80):
        mid = (lo + hi) / 2
        c = expect_over_u(lambda u: phi(mid * u), df)
        if c < 0.95:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


_t = {}


def tq(k):
    if k not in _t:
        _t[k] = t95(k - 1)
    return _t[k]


def row_reach(k, sigma, rho=1.0):
    a = A + math.log(rho)
    t = tq(k)
    return expect_over_u(lambda u: phi(a * math.sqrt(k) / sigma - t * u), k - 1)


def product(k, sigma, rows):
    return row_reach(k, sigma) ** rows


def median_limit(k):
    """Largest SD at which the median-case SD (u = 1) still shows a true ratio of 1.00 EQUIVALENT (brief Table 1)."""
    return A * math.sqrt(k) / tq(k)


def main():
    print("t quantiles (own bisection, 0.95 one-sided):", {k: round(tq(k), 4) for k in range(3, 9)})
    print()
    print("CHECK 1 - brief Table 1 (median-case SD limit), printed 0.132 / 0.190 / 0.234 / 0.271 / 0.304 / 0.333:")
    print("  ", {k: round(median_limit(k), 3) for k in range(3, 9)})
    print("  with M = 0.67, k = 3, printed 0.238:", round(math.log(1 / 0.67) * math.sqrt(3) / tq(3), 3))
    print()
    print("CHECK 2 - brief Table 2 (one-row reach at true ratio 1.00 / 0.95 / 0.90):")
    for k, s, printed in ((3, 0.08, "0.902 / 0.758 / 0.515"), (3, 0.10, "0.782 / 0.612 / 0.393"),
                          (4, 0.10, "0.950 / 0.826 / 0.565"), (6, 0.15, "0.928 / 0.776 / 0.506")):
        got = " / ".join("%.3f" % row_reach(k, s, r) for r in (1.0, 0.95, 0.90))
        print(f"   k={k} SD={s}: own {got}   printed {printed}")
    print()
    print("CHECK 3 - brief Table 3 whole-allele product, true ratio 1.00 (printed cells in brackets):")
    printed = {(3, 0.06, 35): 0.54, (4, 0.08, 35): 0.75, (5, 0.10, 35): 0.72, (6, 0.12, 35): 0.62,
               (7, 0.12, 35): 0.87, (8, 0.15, 35): 0.55}
    worst = 0.0
    for (k, s, rows), p in printed.items():
        v = product(k, s, rows)
        worst = max(worst, abs(v - p))
        print(f"   rows={rows} k={k} SD={s}: own {v:.3f}  [printed {p:.2f}]  diff {abs(v-p):.3f}")
    print(f"   largest difference {worst:.3f}  (prediction 3: within 0.01) -> {'HELD' if worst <= 0.01 else 'NOT HELD'}")
    print()
    print("Table 4 examples (planning SD 0.121 and 0.086), printed: k=6 0.60, k=7 0.85; k=4 0.55, k=5 0.95:")
    print("   0.121:", {k: round(product(k, 0.121, 35), 3) for k in (6, 7)}, " 0.086:", {k: round(product(k, 0.086, 35), 3) for k in (4, 5)})
    print()
    print("SMALLEST k with product >= 0.80, grid 3 to 8 (35 / 28 / 21 rows); '>8' when none:")
    out = {}
    for s in (0.06, 0.08, 0.10, 0.12, 0.15):
        cells = []
        for rows in (35, 28, 21):
            kk = next((k for k in range(3, 9) if product(k, s, rows) >= 0.80), None)
            cells.append(str(kk) if kk else ">8")
        out[s] = cells
        print(f"   SD {s}: 35 rows {cells[0]}, 28 rows {cells[1]}, 21 rows {cells[2]}   (k=3 product 35 rows {product(3, s, 35):.2f}, 20-row basis {product(3, s, 20):.2f})")
    print("   brief printed: 0.06: 4/4/4; 0.08: 5/5/4; 0.10: 6/6/5; 0.12: 7/7/7; 0.15: >8/>8/>8")
    print()
    print("v1.1 basis (20 rows) smallest k, to show what the v1.4 sixth row carried:")
    for s in (0.06, 0.08, 0.10, 0.12, 0.15):
        kk = next((k for k in range(3, 9) if product(k, s, 20) >= 0.80), None)
        print(f"   SD {s}: 20 rows {kk if kk else '>8'}   product at k=3 {product(3, s, 20):.2f}")
    print()
    # ---- condition counts -------------------------------------------------------------
    print("CONDITION COUNTS (per run: stage 1 P47T 19; stage 2 G372R + Q230P 27; qualification 12 per run with one candidate")
    print("control, 13 or 14 with two or three, 4 runs; T4 block 8 per run in stage 2; A1 step A 4, step B 6, full 16, own stage 27 per run)")
    print("k | after qual | in all (qual 48 / 56) | runs | wells at 2 per cond (in all, qual 48 / 56) | +T4 | +A1 step A | +A1 full | +A1 own | +both(T4+full)")
    for k in range(3, 9):
        aft = (19 + 27) * k
        a48, a56 = aft + 48, aft + 56
        runs = 4 + 2 * k
        print(f"{k} | {aft} | {a48} / {a56} | {runs} | {2*a48} / {2*a56} | +{8*k} | +{4*k} | +{16*k} | +{27*k} | +{8*k+16*k}")
    print("A1 own stage: independent runs 4 + 3 stages x k:", {k: 4 + 3 * k for k in (3, 5)})
    print("A1 full arm in stage 2, after qualification, k=3 / k=5:", (46 * 3 + 48, 46 * 5 + 80))
    print("A1 full arm, in all with 48 of qualification, k=3 / k=5:", (46 * 3 + 48 + 48, 46 * 5 + 80 + 48))
    print("A1 own stage, after qualification, k=3 / k=5:", (46 * 3 + 81, 46 * 5 + 135))
    print("T4 block constructs +2; A1 +4; both +6.")
    print()
    # ---- operator page choices 4 and 5 (pup) re-derived -------------------------------
    print("OPERATOR PAGE v3.1 choice 4 and 5 arithmetic (pup Stage 1: 76 animals, 40 knockouts at n = 8; only A1 and A2 scale):")
    for n in (8, 22, 24):
        an = 76 + 4 * (n - 8)
        ko = 40 + 2 * (n - 8)
        lit = [math.ceil(ko / (7 * f)) for f in (1 / 4, 1 / 8, 3 / 16)]
        print(f"   n={n}: animals {an}, knockouts {ko}, litters X1/X2/X3 {lit}")


if __name__ == "__main__":
    main()
