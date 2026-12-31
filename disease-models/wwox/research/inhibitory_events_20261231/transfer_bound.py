"""Descriptive break-even under a two-term linear thought experiment."""
from slots import dump
from pathlib import Path
import sys,csv
def calculate(data):
    group={}
    for r in data:
        if r['cls']=='Astro' and r['gene']in ['SLC6A1','SLC6A11'] and r['fold_cpm']!='NA':
            group.setdefault((r['gate'],r['mode'],r['weight']),{})[r['gene']]=float(r['fold_cpm'])
    for (gate,mode,w),x in group.items():
        a,b=x['SLC6A1'],x['SLC6A11']
        assert b<1
        yield dict(gate=gate,mode=mode,weight=w,GAT1=a,GAT3=b,min_share=round((1-b)/(a-b),6)if a>1 else 'none',
              min_ratio=round((1-b)/(a-1),6)if a>1 else 'none',hypothetical=round(.28*a+.43*b+.29,6))
if __name__=='__main__':
    out=Path(sys.argv[1])
    with (out/'capture_uptake.tsv').open()as f:dump(out/'bounds.tsv',list(calculate(csv.DictReader(f,delimiter='\t'))))
