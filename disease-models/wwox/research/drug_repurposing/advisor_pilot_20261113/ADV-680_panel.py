#!/usr/bin/env python3
"""ADV-680: the acetylation / back-conversion / synthesis genes of the spermidine strand's fixed panel, from held WWOX-loss expression only. Read-only.
 (1) copies the SAT1, PAOX, SMOX, SMS rows from the strand's own contrasts.tsv (three bulk comparisons; omission range = single-library omissions)
 (2) applies the same genes to GSE126075 (hNSC and neurons, shWWOX vs scrambled; ONE measurement per arm, no replicate, so no omission test is possible), delta = log2(1+TPM) silenced minus control.
Usage: python3 -I ADV-680_panel.py <contrasts.tsv> <GSE126075_TPMexpression_all_genes_all_samples_merged.txt.gz>"""
import sys, csv, gzip, math
GENES = ['SAT1', 'PAOX', 'SMOX', 'SMS']
print('held strand contrasts (log2 delta, KO minus control; omission range over single-library omissions)')
for r in csv.DictReader(open(sys.argv[1]), delimiter='\t'):
    if r['gene'] in GENES:
        print(f"  {r['model']:18}{r['accession']:10}{r['gene']:6} control n={r['ctrl_n']} KO n={r['ko_n']}  mean {float(r['ctrl_mean']):.2f} -> {float(r['ko_mean']):.2f}  delta {float(r['log2_delta']):+.2f}  omission {float(r['omit_min']):+.2f} to {float(r['omit_max']):+.2f}")
rows = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1:] for l in gzip.open(sys.argv[2], 'rt')}
print(f'GSE126075 table: {len(rows) - 1} genes; columns {rows["Gene"]}')
f = lambda x: math.log2(1 + float(x))
for g in GENES + ['WWOX', 'ATP13A2']:
    if g not in rows: print(f'  {g:8} absent from the table'); continue
    v = rows[g]; print(f'  {g:8} hNSC {f(v[2]) - f(v[0]):+.2f} (TPM {float(v[0]):.2f} -> {float(v[2]):.2f})  neurons {f(v[3]) - f(v[1]):+.2f} (TPM {float(v[1]):.2f} -> {float(v[3]):.2f})')
