#!/usr/bin/env python3
"""ADV-448 recompute of every total that touches the three settled cells.

Written from the briefs' rules BEFORE the ADV-441 / ADV-443 scripts were opened.
Hypothesis level; numpy only (no scipy).  Pure planning arithmetic: animals,
litters, slices.  No dose, amount or exposure figure.

Parts
  1  pup reach per arm (chance of showing equivalence, true difference zero)
       nested (pilot = first 5 pairs inside the n per arm, blinded SD),
       nested with the within-genotype SD (explanation E2),
       extra pilot (10 further animals), known SD
     and the smallest n per arm for 0.80 at margins 0.75 / 1.0 / 1.5 SD.
  2  pup crosses: exact enumeration of the 16 gamete pairs, litters
  3  pup Stage 1 animals and litters by size per arm x cross (D3 pricing: A1, A2 scale)
  4  slice Stage 1, AMPAR definition, correlation 0.5 and 0
  5  programme sums with the pup size per arm; shared-colony litters
Run:  python3 -I recompute_adv448.py > recompute_adv448_output.txt
"""
import math
import itertools
from fractions import Fraction
import numpy as np

SEED = 20261204448

# ---------------------------------------------------------------- t quantile
def _betacf(a, b, x):
    MAXIT, EPS, FPMIN = 400, 3e-16, 1e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    if abs(d) < FPMIN:
        d = FPMIN
    d = 1.0 / d
    h = d
    for m in range(1, MAXIT + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        d = FPMIN if abs(d) < FPMIN else d
        c = 1.0 + aa / c
        c = FPMIN if abs(c) < FPMIN else c
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        d = FPMIN if abs(d) < FPMIN else d
        c = 1.0 + aa / c
        c = FPMIN if abs(c) < FPMIN else c
        d = 1.0 / d
        de = d * c
        h *= de
        if abs(de - 1.0) < EPS:
            break
    return h


def _betai(a, b, x):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
                  + a * math.log(x) + b * math.log(1 - x))
    if x < (a + 1) / (a + b + 2):
        return bt * _betacf(a, b, x) / a
    return 1 - bt * _betacf(b, a, 1 - x) / b


def t_cdf(t, df):
    x = df / (df + t * t)
    p = 0.5 * _betai(df / 2.0, 0.5, x)
    return 1 - p if t > 0 else p


def t_ppf(p, df):
    lo, hi = 0.0, 50.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if t_cdf(mid, df) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# ------------------------------------------------------------------ part 1
def reach(n, kmargin, basis, reps, rng, chunk=200_000):
    """Chance that the 90 percent CI of (mean1-mean2) lies inside +-margin.
    basis: KNOWN | EXTRA | NESTED_BLIND | NESTED_WITHIN"""
    tc = t_ppf(0.95, 2 * n - 2)
    hits = 0
    done = 0
    while done < reps:
        m = min(chunk, reps - done)
        a = rng.standard_normal((m, n))
        b = rng.standard_normal((m, n))
        d = a.mean(1) - b.mean(1)
        sp = np.sqrt((a.var(1, ddof=1) + b.var(1, ddof=1)) / 2.0)
        se = sp * math.sqrt(2.0 / n)
        if basis == "KNOWN":
            M = kmargin * np.ones(m)
        elif basis == "EXTRA":
            M = kmargin * np.sqrt(rng.chisquare(9, m) / 9.0)
        elif basis == "NESTED_BLIND":
            pil = np.concatenate([a[:, :5], b[:, :5]], axis=1)
            M = kmargin * pil.std(1, ddof=1)
        elif basis == "NESTED_WITHIN":
            va = a[:, :5].var(1, ddof=1)
            vb = b[:, :5].var(1, ddof=1)
            M = kmargin * np.sqrt((va + vb) / 2.0)
        else:
            raise ValueError(basis)
        hits += int(np.sum(np.abs(d) + tc * se < M))
        done += m
    return hits / reps


def part1(out):
    rng = np.random.default_rng(SEED)
    out.append("PART 1  pup reach (two one-sided t tests at 0.05 each = 90 percent CI inside the margin; true difference 0; SD of the animal scale = 1)")
    out.append("  reps 2,000,000 per cell (known SD also by the same simulation; MC error <= 0.0004)")
    out.append("n_per_arm\tKNOWN\tEXTRA_PILOT\tNESTED_blindedSD\tNESTED_withinSD")
    ser = {}
    for n in (8, 12, 16, 20, 24):
        row = [reach(n, 1.0, b, 2_000_000, rng) for b in ("KNOWN", "EXTRA", "NESTED_BLIND", "NESTED_WITHIN")]
        ser[n] = row
        out.append(f"{n}\t" + "\t".join(f"{v:.3f}" for v in row))
    out.append("")
    out.append("  smallest n per arm with simulated reach >= 0.80, true difference 0 (coarse 300k scan, then 3,000,000 at the crossing)")
    out.append("margin_SD\tbasis\tn_for_0.80\treach_at_n\treach_at_n-1")
    res = {}
    for basis in ("NESTED_BLIND", "EXTRA", "KNOWN"):
        for mg in (0.75, 1.0, 1.5):
            first = None
            for n in range(6, 60):
                if reach(n, mg, basis, 300_000, rng) >= 0.79:
                    first = n
                    break
            cands = range(max(6, first - 2), first + 3)
            fin = None
            prev = None
            for n in cands:
                r = reach(n, mg, basis, 3_000_000, rng)
                if r >= 0.80 and fin is None:
                    fin = (n, r, prev)
                prev = r
            res[(basis, mg)] = fin
            out.append(f"{mg}\t{basis}\t{fin[0]}\t{fin[1]:.4f}\t{fin[2]:.4f}")
    return ser, res


# ------------------------------------------------------------------ part 2
def cross_enum(parent1, parent2):
    """parents: (flox alleles tuple of 2 in {'F','+'}, cre copies 0/1 hemizygous gametes: ('C','0') or ('0','0'))
    Returns dict class -> Fraction over the 16 gamete pairs."""
    def gametes(p):
        flox, cre = p
        return [(f, c) for f in flox for c in cre]
    cnt = {}
    for g1, g2 in itertools.product(gametes(parent1), gametes(parent2)):
        nF = (g1[0] == "F") + (g2[0] == "F")
        cre = (g1[1] == "C") or (g2[1] == "C")
        geno = {2: "flox/flox", 1: "flox/+", 0: "+/+"}[nF]
        key = ("Cre+" if cre else "Cre-", geno)
        cnt[key] = cnt.get(key, 0) + 1
    return {k: Fraction(v, 16) for k, v in sorted(cnt.items())}


def ceil_div(a, b):
    return -(-a // b) if isinstance(a, int) and isinstance(b, int) else math.ceil(Fraction(a) / Fraction(b))


def litters(n_ko, share, pups=7):
    return math.ceil(Fraction(n_ko) / (Fraction(pups) * share))


CROSSES = {
    "X1 Cre+ flox/+ x flox/flox (Section 3)": ((("F", "+"), ("C", "0")), (("F", "F"), ("0", "0"))),
    "X1b Cre on the flox/flox parent instead": ((("F", "+"), ("0", "0")), (("F", "F"), ("C", "0"))),
    "X2 flox/+ x flox/+, one parent Cre+": ((("F", "+"), ("C", "0")), (("F", "+"), ("0", "0"))),
    "X3 flox/+ x flox/+, both parents Cre+ (hemizygous)": ((("F", "+"), ("C", "0")), (("F", "+"), ("C", "0"))),
}


def part2(out):
    out.append("PART 2  pup crosses, exact enumeration of the 16 gamete pairs (Mendelian, unlinked, no selection)")
    shares = {}
    for name, (p1, p2) in CROSSES.items():
        cl = cross_enum(p1, p2)
        ko = cl.get(("Cre+", "flox/flox"), Fraction(0))
        shares[name] = ko
        cp_wt = cl.get(("Cre+", "+/+"), Fraction(0))
        cn_wt = cl.get(("Cre-", "+/+"), Fraction(0))
        out.append(f"  {name}")
        out.append("    classes: " + "; ".join(f"{k[0]} {k[1]} {v}" for k, v in cl.items()))
        out.append(f"    knockout share {ko}; Cre+ wild-type share {cp_wt}; Cre- wild-type share {cn_wt}; litters (7 pups) for 8 KO: {litters(8, ko)}; for Stage 1 40 KO: {litters(40, ko)}")
    return shares


# ------------------------------------------------------------------ part 3
def part3(out, shares):
    out.append("PART 3  pup Stage 1 by size per arm n (A1 and A2 scale, as D3 prices it; A3, A4, S1 stay 8 + 8, 8 + 8, 8 + 4)")
    out.append("  Stage 1 animals = 76 + 4 (n - 8); knockouts = 40 + 2 (n - 8); controls = 36 + 2 (n - 8); litters = ceil(knockouts / (7 x share))")
    X = {"X1": shares["X1 Cre+ flox/+ x flox/flox (Section 3)"],
         "X2": shares["X2 flox/+ x flox/+, one parent Cre+"],
         "X3": shares["X3 flox/+ x flox/+, both parents Cre+ (hemizygous)"]}
    out.append("n_per_arm\tanimals\tknockouts\tcontrols\tlitters_X1\tlitters_X2\tlitters_X3")
    tab = {}
    for n in (8, 10, 12, 16, 20, 22, 24, 40):
        ko = 40 + 2 * (n - 8)
        an = 76 + 4 * (n - 8)
        ct = 36 + 2 * (n - 8)
        L = {k: litters(ko, v) for k, v in X.items()}
        tab[n] = (an, ko, ct, L)
        out.append(f"{n}\t{an}\t{ko}\t{ct}\t{L['X1']}\t{L['X2']}\t{L['X3']}")
    out.append("  cross-check against the brief's D3 row (X1): 76/23, 92/28, 108/32, 124/37, 140/42 -> " +
               ", ".join(f"{tab[n][0]}/{tab[n][3]['X1']}" for n in (8, 12, 16, 20)) + f", 140/{litters(40+2*16, X['X1'])}")
    return X, tab


# ------------------------------------------------------------------ part 4
def part4(out):
    out.append("PART 4  slice Stage 1, AMPAR definition (time control + complete block + AMPAR arm)")
    f = Fraction(36, 42)
    spa = Fraction(7, 4)

    def cut(b, verified=Fraction(1)):
        return math.ceil(Fraction(b) / verified / f)
    rows = []
    t = cut(9)
    out.append(f"  time control and complete block: 9 bursting each -> {t} slices to cut each (9 / (6/7) = {float(Fraction(9)/f):.3f})")
    for label, burst, ver in (("correlation 0.5 (30 bursting; input of the ADV-403 sheet, not re-derived)", 30, Fraction(1)),
                              ("correlation 0   (20 bursting; input of the ADV-403 sheet, not re-derived)", 20, Fraction(1)),
                              ("verified share 0.68 (assumed), 30 bursting", 30, Fraction(68, 100)),
                              ("verified share 0.45 (assumed), 30 bursting", 30, Fraction(45, 100))):
        a = cut(burst, ver)
        tot = 2 * t + a
        an = math.ceil(Fraction(tot) / spa)
        rows.append((label, a, tot, an))
        out.append(f"  {label}: AMPAR arm {burst}/{float(ver):.2f}/(6/7) = {float(Fraction(burst)/ver/f):.3f} -> {a} to cut; total {t} + {t} + {a} = {tot} slices; / 1.75 = {float(Fraction(tot)/spa):.2f} -> {an} animals")
    # the other printed definition with the same numbers 33 / 19
    out.append(f"  the 33 / 19 of the existing-budget sizing: 3 x {t} = {3*t} slices; / 1.75 = {float(Fraction(3*t)/spa):.2f} -> {math.ceil(Fraction(3*t)/spa)} animals")
    out.append(f"  same Stage 1 under a plain design effect on the 20 bursting slices: 20 x (1 + (1.75 - 1) x 0.5) = {20*(1+0.75*0.5):.1f}; the sheet's 30 is a first-stable-size search, not that product")
    return rows


# ------------------------------------------------------------------ part 5
def part5(out, X, tab):
    out.append("PART 5  programme sums and shared-colony litters with the pup size per arm")
    base = {19: (194, 208), 33: (208, 222), 43: (218, 232), 58: (233, 247)}  # v1.3 values at pup n = 8 (counted-only with the arm, scheduled with the arm)
    out.append("  v1.3 columns (with the late arm) taken as the starting point: slice animals -> (counted-only, scheduled)")
    out.append("  columns at pup size n: v1.3 value + 4 (n - 8) in both measures (A1 and A2 knockouts and controls are counted animals; spares are not added to the pup row)")
    out.append("n_per_arm\t" + "\t".join(f"slice{s}_counted\tslice{s}_scheduled" for s in base))
    for n in (8, 12, 16, 20, 22, 24):
        d = 4 * (n - 8)
        out.append(f"{n}\t" + "\t".join(f"{base[s][0]+d}\t{base[s][1]+d}" for s in base))
    out.append("  shared neuron-targeted colony (SC5, D14): pup Stage 1 litters + slice litters (each rounded up once; share per cross)")
    out.append("cross\tpup_n\tpup_litters\tslice_litters_for_19/33/43/58\ttogether_range")
    for cname in ("X1", "X2", "X3"):
        sh = X[cname]
        sl = [litters(s, sh) for s in (19, 33, 43, 58)]
        for n in (8, 22):
            pl = tab[n][3][cname]
            tog = [pl + s for s in sl]
            out.append(f"{cname}\t{n}\t{pl}\t{sl[0]}/{sl[1]}/{sl[2]}/{sl[3]}\t{min(tog)} to {max(tog)}")


def main():
    out = ["ADV-448 recompute (own script, numpy only)", ""]
    ser, res = part1(out)
    out.append("")
    shares = part2(out)
    out.append("")
    X, tab = part3(out, shares)
    out.append("")
    part4(out)
    out.append("")
    part5(out, X, tab)
    print("\n".join(out))


if __name__ == "__main__":
    main()
