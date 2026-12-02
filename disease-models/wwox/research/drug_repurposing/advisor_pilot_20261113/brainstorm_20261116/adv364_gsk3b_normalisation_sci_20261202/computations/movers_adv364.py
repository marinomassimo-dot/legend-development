#!/usr/bin/env python3
"""ADV-364: (1) re-derive the report's 'largest movers' (composite-only rank vs printed final rank) from its printed table;
(2) list which ranks change when the Wnt penalty term is removed from the printed formula."""
rows = [  # name, composite, P(in band), beta-cat fold, printed rank
 ("AAV9", 4.40, 0.900, 1.00, 1), ("CBD", 3.95, 0.644, 1.04, 2), ("Tideglusib", 3.55, 0.745, 1.31, 3), ("L803-mt", 2.77, 0.773, 1.22, 4),
 ("Li+adjunct", 3.01, 0.496, 1.48, 5), ("Lithium", 2.99, 0.496, 1.48, 6), ("TDZD-8", 2.14, 0.745, 1.31, 7), ("Indirubin/BIO-ac", 2.66, 0.524, 1.75, 8),
 ("AR-A014418", 2.45, 0.524, 1.75, 9), ("TCS2002", 2.44, 0.524, 1.75, 10), ("Dual HDAC6", 2.20, 0.524, 1.75, 11), ("6-BIO", 2.17, 0.524, 1.75, 12),
 ("SB-216763", 2.02, 0.524, 1.75, 13), ("Valproate", 3.04, 0.163, 1.02, 14), ("Metformin", 2.46, 0.163, 1.02, 15), ("Elraglusib", 2.30, 0.325, 2.25, 16),
 ("LY2090314", 1.69, 0.179, 3.65, 17), ("CHIR99021", 1.66, 0.179, 3.65, 18)]
def ranks(vals):
    order = sorted(range(len(vals)), key=lambda i: -vals[i]); r = [0] * len(vals)
    for k, i in enumerate(order): r[i] = k + 1
    return r
comp = ranks([r[1] for r in rows])
nopen = ranks([0.6 * r[1] + 2 * r[2] for r in rows])
print("name composite_rank printed_rank move | rank_without_wnt_penalty")
for (n, c, p, b, f), cr, npn in zip(rows, comp, nopen):
    print(f"{n:18s} {cr:2d} {f:2d} {cr - f:+d} | {npn:2d}{'  <-- differs' if npn != f else ''}")
