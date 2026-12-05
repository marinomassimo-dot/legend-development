"""ADV-552: counting-noise exact (conditional binomial) test on the pooled-nuclei UMI counts behind the acetylcysteine card sentence on SLC1A2 in the astrocyte-enriched subset.
usage: slc1a2_exact.py <nuclei.tsv>   Counting noise only: one pooled sample per genotype, no animal-level variance can be estimated."""
import sys, csv
from math import lgamma, log, exp


def binomtest_p(k, n, p):
    # exact two-sided: sum of all outcome probabilities not larger than the observed one (log space, no scipy)
    lp = lambda i: lgamma(n + 1) - lgamma(i + 1) - lgamma(n - i + 1) + i * log(p) + (n - i) * log(1 - p)
    obs = lp(k)
    return min(1.0, sum(exp(lp(i)) for i in range(n + 1) if lp(i) <= obs + 1e-9))
rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
for sub in ("astro", "exc"):
    for g in ("Slc1a2", "Slc7a11", "Slc1a1"):
        c = {r["pool"]: r for r in rows if r["subset"] == sub and r["gene"] == g}
        if "ctrl" not in c or "ko" not in c:
            print(sub, g, "missing", list(c))
            continue
        n1, n2 = int(c["ctrl"]["gene_UMI"]), int(c["ko"]["gene_UMI"])
        t1, t2 = int(c["ctrl"]["total_UMI"]), int(c["ko"]["total_UMI"])
        p = binomtest_p(n2, n1 + n2, t2 / (t1 + t2))
        print(sub, g, "ctrl UMI %d of %d (nuclei %s), ko UMI %d of %d (nuclei %s), CPM ratio ko/ctrl %.3f, counting-noise exact p %.2e" % (
            n1, t1, c["ctrl"]["n_nuclei"], n2, t2, c["ko"]["n_nuclei"], (n2 / t2) / (n1 / t1), p))
