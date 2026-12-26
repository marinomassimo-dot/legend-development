"""PRPP sensitivity under fixed NAMPT assay conditions. Not a WWOX flux model."""
from pathlib import Path
import csv
import sys


def rows():
    # PMID 18823127, Table 1, Km for PRPP in micromolar.
    for condition, km in [('coupled', 0.63), ('uncoupled_no_Pi', 7.2), ('uncoupled_Pi', 11.7)]:
        for initial in (0.063, 0.63, 1, 6.3, 10, 63, 100):
            for remaining in (0.25, 0.5, 0.75):
                final = initial * remaining
                before = initial / (km + initial)
                after = final / (km + final)
                assert 0 < after < before < 1 and remaining < after / before < 1
                yield [condition, km, initial, remaining, round(before, 6),
                       round(after, 6), round(after / before, 6)]


if __name__ == '__main__':
    with (Path(sys.argv[1]) / 'ribose_sensitivity.tsv').open('w', newline='') as f:
        out = csv.writer(f, delimiter='\t', lineterminator='\n')
        out.writerow('condition Km_uM scenario_uM PRPP_fraction initial_v_over_V final_v_over_V rate_fraction'.split())
        out.writerows(rows())
