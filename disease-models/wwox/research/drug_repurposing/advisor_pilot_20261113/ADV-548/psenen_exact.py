"""ADV-548: conditional exact two-sided test (binomial, doubled smaller tail) on the PSENEN gene-UMI counts of metformin/wwox_ampk_nuclear_coverage.tsv
(one pool per genotype, GSE158684). Reads only the repository's own derived table; not a re-derivation from GEO. This quantifies counting noise only:
it ignores pool-level (animal-level) variation, which cannot be estimated from one pool per arm.
usage: psenen_exact.py <wwox_ampk_nuclear_coverage.tsv>"""
import csv
import sys
from math import comb


def p2(k1, n1, k2, n2):
    k = k1 + k2
    p = n1 / (n1 + n2)

    def pm(i):
        return comb(k, i) * p ** i * (1 - p) ** (k - i)
    lo = sum(pm(i) for i in range(0, k1 + 1))
    hi = sum(pm(i) for i in range(k1, k + 1))
    return min(1.0, 2 * min(lo, hi))


rows = {(r["pool"], r["class"]): r for r in csv.DictReader(open(sys.argv[1]), delimiter="\t") if r["gene"] == "PSENEN"}
for c in ["exc", "inh", "OPC"]:
    a, b = rows[("ctrl", c)], rows[("ko", c)]
    print(c, "ctrl gene_UMI", a["gene_UMI"], "of", a["all_UMI"], "| ko gene_UMI", b["gene_UMI"], "of", b["all_UMI"], "| CPM", a["CPM"], "->", b["CPM"],
          "| exact p = %.3g" % p2(int(a["gene_UMI"]), int(a["all_UMI"]), int(b["gene_UMI"]), int(b["all_UMI"])))
