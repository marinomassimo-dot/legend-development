#!/usr/bin/env python3
"""R3 (smallest k per rows and spread), R10 (junction codon of the exon 7 deletion) and R9 (Tyr287 position), own script.
usage: python3 -I recompute_r3_r9_r10.py <NM_016373.4.gb>
Model of A1: one row reached if the one-sided 95 percent t lower bound of the mean log ratio over k runs is at least ln M, M = 0.80,
true ratio 1.00, per-run SD s of the log ratio; rows independent (product of one-row reach)."""
import math
import re
import sys


def lgam(x):
    return math.lgamma(x)


def t_pdf(x, df):
    return math.exp(lgam((df + 1) / 2) - lgam(df / 2)) / math.sqrt(df * math.pi) * (1 + x * x / df) ** (-(df + 1) / 2)


def t_cdf(x, df):                      # Simpson on [0, |x|]
    n = 4000
    h = abs(x) / n
    s = t_pdf(0, df) + t_pdf(abs(x), df)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * t_pdf(i * h, df)
    half = s * h / 3
    return 0.5 + half if x >= 0 else 0.5 - half


def t_crit(df, p=0.95):
    lo, hi = 0.0, 20.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if t_cdf(mid, df) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def phi_upper(z):
    return 0.5 * math.erfc(z / math.sqrt(2))


def one_row(k, sd, M=0.80):
    df = k - 1
    t = t_crit(df)
    a = math.sqrt(k) * math.log(M) / sd           # P(Z >= a + t*sqrt(W/df)), W ~ chi2(df)
    # integrate over W with Simpson on a transformed grid
    def f(w):
        if w <= 0:
            return 0.0
        logpdf = (df / 2 - 1) * math.log(w) - w / 2 - (df / 2) * math.log(2) - lgam(df / 2)
        return math.exp(logpdf) * phi_upper(a + t * math.sqrt(w / df))
    top = 60.0
    n = 12000
    h = top / n
    s = f(1e-12) + f(top)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(i * h)
    return s * h / 3


print("t critical one-sided 95 percent:", {df: round(t_crit(df), 4) for df in range(2, 8)})
print("check one-row reach vs the brief's printed 0.902 (k=3, sd .08), 0.782 (k=3, sd .10), 0.950 (k=4, sd .10): ",
      round(one_row(3, .08) ** 1, 3), round(one_row(3, .10), 3), round(one_row(4, .10), 3))
SDS = [0.06, 0.08, 0.10, 0.12, 0.15]
smallest = {}
for n in (16, 20, 28):
    row = []
    for sd in SDS:
        got = None
        for k in range(3, 9):
            if one_row(k, sd) ** n >= 0.80:
                got = k
                break
        row.append(got)
        if sd == 0.12 and n == 16:
            print("16 rows, sd 0.12, k=6 reach:", round(one_row(6, .12) ** 16, 4))
    smallest[n] = row
    print(f"rows {n}: smallest k at sd {SDS} -> {row}")
print("R3 sentence: 28 rows vs 20 rows at 0.08 / 0.10 / 0.12:",
      [(sd, smallest[28][SDS.index(sd)], smallest[20][SDS.index(sd)]) for sd in (0.08, 0.10, 0.12)])
print("A1 table (16 rows) 4/4/5/6/above 8 :", smallest[16], "; 28 rows 4/5/6/7/above 8 :", smallest[28], "; 20 rows 4/4/5/7/above 8 :", smallest[20])

# ---- sequence part -----------------------------------------------------------------------------------------------------
gb = open(sys.argv[1]).read()
seq = re.sub(r"[^acgt]", "", gb.split("ORIGIN")[1].split("//")[0]).upper()
B = "TCAG"
AA = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
CODON = {x + y + z: AA[16 * i + 4 * j + k] for i, x in enumerate(B) for j, y in enumerate(B) for k, z in enumerate(B)}
def tr(s):
    o = ""
    for i in range(0, len(s) - 2, 3):
        a = CODON[s[i:i + 3]]
        o += a
        if a == "*":
            break
    return o
cs = [m.start() for m in re.finditer("ATG", seq) if len(tr(seq[m.start():])) == 415][0]
cds = seq[cs:]
prot = tr(cds)[:-1]
def c(i):                      # c. position (1-based) -> base
    return cds[i - 1]
print("CDS start (transcript, 1-based):", cs + 1, "protein length", len(prot))
print("codon 202 (c.604-606):", cds[603:606], CODON[cds[603:606]], "; protein residue 202:", prot[201])
junction = cds[603:605] + c(792)
print("junction codon c.604,c.605 + c.792:", junction, CODON[junction])
d1 = cds[:605] + cds[791:]      # c.606_791del
d2 = cds[:606] + cds[792:]      # c.607_792del
p1, p2 = tr(d1), tr(d2)
print("c.606_791del and c.607_792del give the same protein:", p1 == p2, "; length", len(p1) - 1)
wt = prot
print("product equals wild type without residues 203-264:", p1[:-1] == wt[:202] + wt[264:])
print("residue 203:", wt[202], "residue 264:", wt[263])
print("Tyr287 codon c.859-861:", cds[858:861], CODON[cds[858:861]], "; residue 287:", wt[286], "; exon 8 is c.792-1056:", 792 <= 859 and 861 <= 1056)
