"""Recompute 51-base span sensitivity relative to the same neuronal reference as early.py."""
from pathlib import Path
import argparse
import csv
import numpy as np
from pv_transfer import save
from reads import sha, D, reference


def main(cache,folder):
    genes={}
    refs=['SYN1','SNAP25','SYT1','MAP2']
    pins={n:h for h,n in (line.split() for line in (D/'read_cache.sha256').read_text().splitlines())}
    for r in reference(cache):
        f=cache/(r['run_accession']+'.coverage.tsv')
        if sha(f)!=pins[f.name]:
            raise ValueError(f.name)
        with f.open()as s:
            for row in csv.DictReader(s,delimiter='\t'):
                genes.setdefault(row['gene'],[]).append(int(row['span51']))
    rows=[]
    for gene,values in genes.items():
        ref=np.array([genes[g] for g in refs],float)
        assert np.all(ref>0)
        norm=np.vstack([np.exp(np.mean(np.log(ref),axis=0)),ref])
        y=np.array(values)[None,:]/norm
        def divide(a,b):
            return a/b if b else 'NA'
        byref=[divide(z[2:].mean(),z[:2].mean())for z in y]
        drop=[divide(np.delete(y[0,2:],j-2).mean() if j>1 else y[0,2:].mean(),
                     y[0,:2].mean() if j>1 else y[0,1-j])for j in range(6)]
        interval=[min(drop),max(drop)] if 'NA' not in drop else ['NA','NA']
        rows.append([gene,*byref,*interval])
    save(folder/'viewref.tsv','gene geometric_reference SYN1 SNAP25 SYT1 MAP2 omit_min omit_max',rows)


if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('cache',type=Path)
    args.add_argument('output',type=Path)
    a=args.parse_args()
    main(a.cache,a.output)
