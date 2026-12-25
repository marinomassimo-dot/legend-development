"""Small additional panel for the chloride alternative. RNA only."""
import argparse
import csv
import json
from pathlib import Path
import downstream
from fetch import get
import resolution

EXTRA = ['Slc12a5','Slc12a2','Atp1a3']
CONTEXT = ['Vdac1','Tomm20','Ndufs1']
GENES = EXTRA+['Ckb','Ckmt1','Slc6a8']


def report(cache):
    for group,tag,g,w,m,f,l,raw,fold,safe,ref,low,high in resolution.rows(
            cache,extra_genes=EXTRA+CONTEXT,manifest='chloride.sha256'):
        if tag=='subclass' and g in GENES:
            yield [group,g.upper(),fold,safe,ref,low,high,raw]
    downstream.SECTIONS['chloride']=' '.join(g.upper() for g in EXTRA)+ ' CKMT1'
    for model,g,sym,fold,center,ref,nref,ctrl,loss in downstream.collect():
        if g in [s.upper() for s in GENES]:
            yield [model,g,fold,'NA',ref,'NA','NA',loss]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs',type=Path)
    parser.add_argument('out',type=Path,nargs='?',help='Omit to fetch and print the manifest only.')
    args = parser.parse_args()
    if args.out:
        with (args.out/'chloride.tsv').open('w',newline='') as stream:
            w = csv.writer(stream,delimiter='\t',lineterminator='\n')
            w.writerow('context gene relative vs_safe mitochondrial_ref omit_litter_min omit_litter_max loss_umi'.split())
            for row in report(args.inputs):
                w.writerow([round(float(x),6) if isinstance(x,float) else x for x in row])
    else:
        lookup = json.loads((args.inputs/'index.json').read_text())
        for g in EXTRA+CONTEXT:
            get(args.inputs,g+'.bin','exprMatrix.bin',lookup[g])
