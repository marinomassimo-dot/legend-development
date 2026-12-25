"""python3 junctions.py path/to/cyto OUTPUT_DIR. UCSC hg38 sequence from adjacent FRA16D study."""
import csv
import hashlib
import json
from pathlib import Path

import argparse
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('cyto', type=Path, help='UCSC sequence response JSON')
parser.add_argument('output_dir', type=Path, help='Directory for aggregate TSV files')
args = parser.parse_args()
args.output_dir.mkdir(exist_ok=True, parents=True)

ref = json.loads(args.cyto.read_text())
origin = ref['start']
dna = ref['dna'].upper()
assert (ref['genome'], ref['chrom'], origin, ref['end']) == ('hg38', 'chr16', 78099653, 79212667)
assert len(dna) == ref['end']-origin and set(dna) <= set('ACGT')
print('Uppercase DNA SHA256', hashlib.sha256(dna.encode()).hexdigest())

def run(a, b):
    # Number of equivalent one-base shifts, including both directions.
    left = right = 0
    while a-left > origin and dna[a-origin-left-1] == dna[b-origin-left-1]:
        left += 1
    while b+right < ref['end'] and dna[a-origin+right] == dna[b-origin+right]:
        right += 1
    return left, right

with (args.output_dir/'junctions.tsv').open('w') as f:
    tab = csv.writer(f, delimiter='\t', lineterminator='\n')
    tab.writerow('event start end left right ambiguous_bp motif shifts_ge shifts_total outcomes_ge outcomes_total'.split())
    for name, a, b in [('del177',78331189,78508393), ('del219',78291860,78511176),
                       ('intronic13_context',78337741,78351001)]:
        l,r = run(a,b)
        motif = dna[a-origin-l:a-origin+r]
        if name == 'del177':
            assert (l,r,motif) == (0,4,'ATTC')
        totals = ['NA']*4
        if not name.startswith('intronic'):
            width = b-a
            low,high = max(78164289,78432752-width), min(78386859,79211607-width)
            assert low <= a <= high
            n=t=k=m=0
            for pos in range(low,high+1):
                u,v = run(pos,pos+width)
                ge = u+v >= l+r
                n += ge
                t += 1
                # Count a block of equivalent representations only once on support.
                if pos == low or not u:
                    m += 1
                    k += ge
            totals = [n,t,k,m]
        tab.writerow([name,a,b,l,r,l+r,motif or '-',*totals])
