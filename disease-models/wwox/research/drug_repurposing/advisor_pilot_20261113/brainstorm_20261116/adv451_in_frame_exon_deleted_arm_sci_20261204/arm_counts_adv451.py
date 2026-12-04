#!/usr/bin/env python3
"""ADV-451: residue arithmetic and count deltas for the in-frame exon-deleted arm of the interference brief v1.1.
Inputs are only numbers printed in held files (exon lengths of ADV-416 section 5 for NM_016373.4; brief v1.1 sections 4, 6, 8;
ADV-447 table T1 for the deleted segments). No data are read. numpy only; run with  python3 -I arm_counts_adv451.py
The reach function is the brief's own (exact quadrature of the noncentral t); it is first checked against the brief's printed
Table 2 and Table 2b cells, then run on a grid that INCLUDES k = 7 (ADV-449 defect D5)."""
import math
import numpy as np

# ---- A. exon and residue arithmetic -------------------------------------------------------------
EXON_NT = {1: 232, 2: 65, 3: 58, 4: 179, 5: 107, 6: 89, 7: 186, 8: 265, 9: 1060}   # ADV-416 section 5
print("A. Exon arithmetic (nt; ADV-416 section 5; exon 1 holds the start codon, exon 9 the stop codon and 3' UTR)")
for name, exons in (("exon 7", [7]), ("exons 6-8", [6, 7, 8]), ("exons 5-8", [5, 6, 7, 8]), ("exon 6", [6]), ("exon 8", [8])):
    n = sum(EXON_NT[e] for e in exons)
    print(f"  {name}: {n} nt; mod 3 = {n % 3}; in frame = {n % 3 == 0}; codons removed = {n // 3 if n % 3 == 0 else 'n/a (frameshift)'}")
FULL = 414                      # WWOX protein length (ADV-447 table T1: 180 of 414 residues)
SEG = {"exons 6-8": (173, 352), "exon 7": (203, 264)}   # p.His173_Met352del, p.Pro203_Arg264del (ADV-447 T1)
print("\n  Deleted segments (ADV-447 T1) and the products:")
for k, (a, b) in SEG.items():
    d = b - a + 1
    print(f"  {k}: residues {a}-{b} = {d} deleted; product = {FULL - d} residues; mass shift about {d * 0.110:.0f} kDa (110 Da per residue, rough)")
    print(f"     c. check: {k} nt removed = {3 * d}")
print("\n  Where the held residues of the brief sit relative to the deleted segments:")
RES = {"Q230 (Q230P allele)": 230, "N232 (D candidate)": 232, "S260 (D candidate)": 260, "Y293 (D candidate)": 293, "K297 (D candidate)": 297,
       "P47 (P47T allele; WW1)": 47, "G372 (G372R allele)": 372}
for r, pos in RES.items():
    ins = {k: (a <= pos <= b) for k, (a, b) in SEG.items()}
    print(f"  {r:26s} inside exons 6-8 segment: {ins['exons 6-8']!s:5}  inside exon 7 segment: {ins['exon 7']!s:5}")
print("  Retained N-terminal reagents (epitope census A1, A2, A6) against both segments (start of the earliest segment = 173):")
for nm, (a, b) in {"A1 HPA050992 aa 32-110": (32, 110), "A2 Aldaz-lab aa 16-93": (16, 93), "A6 exons 1-5 aa 1-172": (1, 172)}.items():
    print(f"  {nm}: wholly before 173 = {b < 173}")
print("  A5 exons 1-7 (aa 1 to about 280) overlaps both segments:", 280 >= 173 and 280 >= 203)
# position of the retained C-terminal stretch: exons 6-8 product keeps 353-414 (62 residues); exon 7 product keeps 265-414
print(f"  Retained C-terminal stretch: exons 6-8 product {414 - 352} residues (353-414); exon 7 product {414 - 264} residues (265-414)")

# ---- B. exact reach (as in design_table_adv431_standalone.py) ---------------------------------------
T95 = {2: 2.9200, 3: 2.3534, 4: 2.1318, 5: 2.0150, 6: 1.9432, 7: 1.8946}   # df -> t(0.95); df 6 added (k = 7)

def norm_sf(x):
    return 0.5 * np.vectorize(math.erfc)(x / math.sqrt(2.0))

def reach(df, delta, t):
    v = np.linspace(1e-6, 12.0 * df + 60, 400001)
    logf = (df / 2 - 1) * np.log(v) - v / 2 - (df / 2) * math.log(2) - math.lgamma(df / 2)
    f = np.exp(logf)
    sf = norm_sf(t * np.sqrt(v / df) - delta)
    return float(np.trapezoid(f * sf, v))

M = 0.80
lm = -math.log(M)
print("\nB. Check of the reach function against the brief's printed numbers")
print("  zero-shift reach per df (must be 0.050):", {d: round(reach(d, 0.0, T95[d]), 4) for d in sorted(T95)})
def one_row(k, sd, true_ratio=1.0):
    delta = (math.log(true_ratio) - math.log(M)) * math.sqrt(k) / sd
    return reach(k - 1, delta, T95[k - 1])
printed = {(3, 0.08): (0.902, 0.758, 0.515), (3, 0.10): (0.782, 0.612, 0.393), (4, 0.10): (0.950, 0.826, 0.565), (6, 0.15): (0.928, 0.776, 0.506)}
ok = True
for (k, sd), cells in printed.items():
    mine = tuple(round(one_row(k, sd, r), 3) for r in (1.0, 0.95, 0.90))
    ok &= (mine == cells)
    print(f"  Table 2 k={k} SD={sd}: mine {mine} printed {cells} {'MATCH' if mine == cells else 'DIFF'}")
for (k, sd), pr in {(3, 0.06): 0.70, (4, 0.08): 0.85, (5, 0.10): 0.83, (6, 0.12): 0.76, (8, 0.12): 0.98, (8, 0.15): 0.71}.items():
    mine = round(one_row(k, sd) ** 20, 2)
    ok &= (abs(mine - pr) < 0.006)
    print(f"  Table 2b (20 rows) k={k} SD={sd}: mine {mine} printed {pr}")
print("  ALL PRINTED CELLS REPRODUCED:", ok)
print("  ADV-449 D5 cell, k=7 SD=0.12, 20 rows:", round(one_row(7, 0.12) ** 20, 2), "(ADV-449 printed 0.92)")

# ---- C. smallest k per number of rows, grid 3..8 INCLUDING 7 ---------------------------------------
GRID = (3, 4, 5, 6, 7, 8)
def smallest_k(sd, rows):
    for k in GRID:
        if one_row(k, sd) ** rows >= 0.80:
            return k, round(one_row(k, sd) ** rows, 2)
    return None, round(one_row(8, sd) ** rows, 2)
ROWS_PER_PRODUCT = 4 * 4          # 4 ratios x (Q1a, Q1b, Q2, Q3 WW1 partner engagement per total tag A); no SDR readout (ADV-436)
ROWS_Q4_SHARED = 3 * 4            # D1, D2 and U x (Q1a, Q1b, Q2, Q3 WW1): shared wells, counted once for the whole programme
print(f"\nC. Smallest k (grid 3-8 with 7) with product of one-row reaches >= 0.80, true ratio 1.00, independence assumed")
print(f"   rows: brief v1.1 per allele 20 (two Q3 domains); this arm per product {ROWS_PER_PRODUCT} (WW1 readout only); "
      f"per product + the shared Q4 rows {ROWS_PER_PRODUCT + ROWS_Q4_SHARED}")
print("   planning SD | 20 rows (brief) | 16 rows (arm product) | 28 rows (arm product + shared Q4) | 35 rows (ADV-449 count)")
for sd in (0.06, 0.08, 0.10, 0.12, 0.15):
    cells = [smallest_k(sd, r) for r in (20, ROWS_PER_PRODUCT, ROWS_PER_PRODUCT + ROWS_Q4_SHARED, 35)]
    print(f"   {sd:.2f}        | " + " | ".join(f"k={c[0] if c[0] else '>8'} (product {c[1]})" for c in cells))
print("   Reading: the arm adds no row beyond its own 16; a stage's k is set by the same rule from the measured spread, so the arm does not raise k;")
print("   it raises the number of whole-product rows the programme must read, each product being judged alone (alleles and products are never pooled).")

# ---- D. conditions: deltas against brief v1.1 ----------------------------------------------------
print("\nD. Condition counts (brief v1.1 sections 4 and 8; ADV-449 reproduced them)")
shared = 11
per_allele = 8                      # V0, V0-swap, 4 ratios, 1:1 at H2, MIX
step_a = 2                          # V0 and V0-swap only: the product read
step_b = per_allele - step_a        # 4 ratios + H2 + MIX
n_products = 2
stage1 = shared + per_allele        # P47T alone: 19
stage2 = shared + 2 * per_allele    # G372R + Q230P: 27
print(f"  v1.1 stage 1 = {stage1} per run, stage 2 = {stage2} per run; qualification 12 x 4 = 48 (unchanged by the arm)")
print(f"  per product: {per_allele} conditions (step A {step_a}: V0, V0-swap; step B {step_b}: four ratios, 1:1 at H2, MIX)")
print("  Option 1 (fold into stage 2, both products, full): stage 2 per run =", shared + (2 + n_products) * per_allele,
      "; delta per run =", n_products * per_allele)
print("  Option 2 (own stage 3, both products): per run =", shared + n_products * per_allele, "(shared 11 repeated)")
print("  Option 3 (gated): step A for both products rides in stage 1 (+%d per run), step B added to stage 2 per product that passes V2 (+%d per run per product)"
      % (n_products * step_a, step_b))
print("\n  k  | v1.1 after qualification | Opt 1 delta | Opt 1 total | Opt 2 delta | Opt 2 total | Opt 3 step A delta | Opt 3 step B delta (1 product / 2) | Opt 3 max total")
for k in (3, 5):
    base = k * (stage1 + stage2)
    d1 = k * n_products * per_allele
    d2 = k * (shared + n_products * per_allele)
    dA = k * n_products * step_a
    dB1, dB2 = k * step_b, k * n_products * step_b
    print(f"  {k}  | {base:>24} | {d1:>11} | {base + d1:>11} | {d2:>11} | {base + d2:>11} | {dA:>18} | {dB1:>16} / {dB2:<14} | {base + dA + dB2}")
print("  Independent runs: unchanged by Option 1 and Option 3 (the arm joins existing stages); Option 2 adds k runs (3 -> 13 in all, 5 -> 19 with 4 qualification runs).")
print("  Constructs: brief 'about 16'; the arm adds 4 (two products, each with tag B and tag A); no other construct, no new host, no new qualification run.")
print("  Wells: at least two per condition (brief), so wells = 2 x conditions. Animals: 0.")
