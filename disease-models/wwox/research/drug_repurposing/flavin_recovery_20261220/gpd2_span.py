"""Exploratory span sensitivity. Coding transcript annotations do not establish protein."""
from collections import defaultdict
import csv
import gzip
from pathlib import Path
import sys
import numpy as np
from handling import wwox  # sets the shared public reader paths
from transfer import checked

TARGETS = ['GPD2', 'GPD1', 'IMMP2L', 'SLC16A7', 'SLC23A2', 'SLC2A3', 'CKMT1', 'CKB', 'CYC1']


def annotation(root):
    symbols = defaultdict(set)
    rows = {}
    span = defaultdict(int)
    with gzip.open(checked(1, root / 'reference_ensembl_r92'), 'rt') as f:
        for line in f:
            if not line.startswith('>') or ' transcript_biotype:protein_coding ' not in line:
                continue
            fields = line.split(' description:')[0].split()
            props = dict(x.split(':', 1) for x in fields[3:] if ':' in x)
            if 'gene_symbol' not in props or not fields[2].startswith('chromosome:GRCm38:'):
                continue
            sym = props['gene_symbol'].upper()
            symbols[sym].add(props['gene'])
            lo, hi = map(int, fields[2].split(':')[-3:-1])
            length = hi - lo + 1
            rows[fields[0][1:]] = (sym, length)
            span[sym] = max(span[sym], length)
    return {tx: pair for tx, pair in rows.items() if len(symbols[pair[0]]) == 1}, span


def run(root):
    tx, span = annotation(root)
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow('model gene max_span_bp n_coding baseline_tpm delta omit_min omit_max long_span_delta nearby_n median_nearby nearby_le_delta nearest100_median nearest100_le_delta'.split())
    for i, series, groups in [(3, 'GSE158682', [('cortex', 'CRTX_S_Ctrl_', 'CRTX_S_KO_')]),
                              (4, 'GSE158681', [('hippocampus', 'S_Ctrl_', 'S_KO_'),
                                                ('nestin', 'N_Ctrl_', 'N_KO_'), ('null', 'WT_', 'KO_')])]:
        total, longest, number = defaultdict(float), defaultdict(float), defaultdict(int)
        with gzip.open(checked(i, root / 'geo' / series), 'rt') as f:
            reader = csv.reader(f, delimiter='\t')
            header = next(reader)[3:]
            for row in reader:
                if row[0] in tx:
                    gene, length = tx[row[0]]
                    values = np.asarray(row[3:], float)
                    total[gene] += values
                    number[gene] += 1
                    if length >= .9 * span[gene]:
                        longest[gene] += values
        for model, first, second in groups:
            a, b = [[i for i, name in enumerate(header) if name.startswith(prefix)] for prefix in (first, second)]
            assert min(len(a), len(b)) >= 2
            def change(values, drop=None):
                z = np.log2(1 + values)
                return z[[j for j in b if j != drop]].mean() - z[[j for j in a if j != drop]].mean()

            genes = sorted(g for g in total if g not in TARGETS and total[g][a].mean() >= 1)
            position = np.log2([[span[g], 1 + total[g][a].mean()] for g in genes])
            shift = np.array([change(total[g]) for g in genes])
            for g in TARGETS:
                assert number[g] and g in longest
                base = total[g][a].mean()
                z = change(total[g])
                omit = [change(total[g], j) for j in a+b]
                dist = (position - np.log2([span[g], 1 + base])) / [.5, .5]
                tight = shift[(abs(dist) <= 1).all(axis=1)]
                broad = shift[np.argsort((dist**2).sum(axis=1), kind='stable')[:100]]
                writer.writerow([model, g, span[g], number[g], round(base, 4), round(z, 4),
                                 round(min(omit), 4), round(max(omit), 4), round(change(longest[g]), 4),
                                 len(tight), round(np.median(tight), 4) if len(tight) else 'NA',
                                 int((tight <= z).sum()), round(np.median(broad), 4), int((broad <= z).sum())])


if __name__ == '__main__':
    run(Path(sys.argv[1]))
