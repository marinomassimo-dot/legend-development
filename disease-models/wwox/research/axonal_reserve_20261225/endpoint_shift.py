"""Recompute descriptive contrasts from PMID 42517851 Tables 2 and 4."""
import csv
from pathlib import Path
import sys

# Cells are events, total for NAM + pyruvate then placebo. Ordered by damage.
panels = {
    'slope': [(109, 831, 17, 427), (19, 163, 4, 62), (16, 90, 1, 75)],
    'difference': [(10, 833, 2, 432), (0, 165, 0, 64), (7, 90, 0, 76)],
}


def contrast(rows):
    a, n, c, m = map(sum, zip(*rows))
    ad = sum(x*(j-y)/(i+j) for x, i, y, j in rows)
    bc = sum(y*(i-x)/(i+j) for x, i, y, j in rows)
    weights = [(i+j)/(n+m) for x, i, y, j in rows]
    diff = sum(w*(x/i-y/j) for w, (x, i, y, j) in zip(weights, rows))
    return [a, n, c, m, round(100*(a/n-c/m), 4), round(100*diff, 4), round(ad/bc, 5) if bc else "undefined"]


if __name__ == '__main__':
    dest = Path(sys.argv[1])
    with (dest/'endpoint_shift.tsv').open('w', newline='') as f:
        out = csv.writer(f, delimiter='\t', lineterminator='\n')
        out.writerow('method strata pair_hits pair_total control_hits control_total raw_pp standardised_pp MH_OR'.split())
        for name, rows in panels.items():
            for n, subset in [('all', rows), ('without_deep', rows[:2]), ('without_mild', rows[1:])]:
                result = contrast(subset)
                out.writerow([name, n, *result])
