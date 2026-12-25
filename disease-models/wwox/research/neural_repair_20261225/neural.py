"""Summarize derived public AF22 counts. See README for source credit and matching."""
import csv
from collections import defaultdict
from pathlib import Path
import statistics

import argparse
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('output_dir', type=Path, help='Directory for aggregate TSV files')
args = parser.parse_args()
args.output_dir.mkdir(exist_ok=True, parents=True)

groups = defaultdict(dict)
with Path(__file__).with_name('neural_counts.tsv').open() as f:
    for stage, lib, gene, left, locus, right in list(csv.reader(f, delimiter='\t'))[1:]:
        groups[stage,lib][gene] = 2*int(locus)/(int(left)+int(right))
with (args.output_dir/'flanks.tsv').open('w') as f:
    t = csv.writer(f, delimiter='\t', lineterminator='\n')
    t.writerow('stage library wwox median_controls at_least_wwox total_controls'.split())
    for key, counts in groups.items():
        w = counts.pop('WWOX')
        ref = list(counts.values())
        t.writerow([*key, round(w,5), round(statistics.median(ref),5), sum(x>=w for x in ref), len(ref)])
