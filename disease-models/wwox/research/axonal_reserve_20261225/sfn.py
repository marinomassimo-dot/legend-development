"""Summarise nascent RNA and NRF2 tracks, retaining replicate and window sensitivity."""
import argparse
import csv
from math import exp, log
from pathlib import Path
from statistics import median

def geo(v):
    assert min(v)>0
    return exp(sum(map(log,v))/len(v))


def analyse(folder):
    for assay in ['rna','chip']:
        data={}
        with (folder/f'sfn_{assay}.tsv').open() as f:
            for r in csv.DictReader(f,delimiter='\t'):
                k=r['gene'],r['state'],int(r['window']),r['treatment'],int(r['rep'])
                assert k not in data
                data[k]=float(r['signal'])
        def comparison(g,c,w):
            u,v=[data[g,c,w,'DMSO',i] for i in [1,2]]
            x,y=[data[g,c,w,'SLF',i] for i in [1,2]]
            assert min(u,v,x,y)>=0
            values=[u,v,x,y]
            if min(values)<=0:
                return values+[None]*5
            z=[x/u,y/v,geo([x/u,y/v]),min(x,y)/max(u,v),max(x,y)/min(u,v)]
            return values+z
        with (folder/f'sfn_{assay}_folds.tsv').open('w',newline='') as f:
            writer=csv.writer(f,delimiter='\t',lineterminator='\n')
            writer.writerow('gene state window DMSO1 DMSO2 SLF1 SLF2 ratio1 ratio2 geometric cross_min cross_max relative_controls relative_G6pdx'.split())
            for g,c,w in sorted({k[:3] for k in data}):
                stats=comparison(g,c,w)
                base=stats[6]
                if all((t,c,w,'DMSO',1) in data for t in ['Ppia','Tbp','Rplp0']):
                    ctl=[comparison(t,c,w)[6] for t in ['Ppia','Tbp','Rplp0']]
                    ctrl=median(ctl) if all(ctl) else None
                else:
                    ctrl=None
                g6=comparison('G6pdx',c,w)[6]
                stats.extend([base/q if base and q else None for q in (ctrl,g6)])
                writer.writerow([g,c,w]+[round(y,6) if y is not None else 'NA' for y in stats])

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    analyse(p.parse_args().out)
