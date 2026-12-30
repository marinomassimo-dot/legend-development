"""Public mosaic. Exact P(zero detections) under exchangeability conditional on each stratum.
This is an ascertainment diagnostic. No unpaired cells are used."""
from pathlib import Path
import math,csv,sys
import numpy as np
from arms359 import load
from balance227 import support

def diagnostic(sets,x,alt):
    expected=0
    p=1
    det=0
    counts=0
    for z in sets:
        n=len(z[0])
        sub=np.concatenate([z[k] for k in alt])
        hit=int((x[sub]>0).sum())
        counts+=len(sub)
        det+=hit
        expected+=n*hit/len(sub)
        p*=math.comb(len(sub)-hit,n)/math.comb(len(sub),n)
    return counts,det,round(expected,6),format(p,'.7g')

def main(cache,out):
    genes,_,arm,depth,raw,animal,litter,cat,ctx,hip,exc,inh,pv,th,nn=load(cache)
    with (out/'detect359.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('class bins gene arms n_w observed_w n_all detected_all expected_w prob_zero'.split())
        for label,flag in {'PV':ctx&pv,'otherI':ctx&inh&~pv,'E':ctx&exc}.items():
            for n in (5,10,1):
                sets=support(flag,cat,arm,depth,n)
                ix=np.concatenate([z[0]for z in sets])
                for name in ('Sqor','Mpst','Cbs','Cth','Tst','Ethe1','Kcnq5'):
                    x=raw[:,genes.index(name)]
                    for a in ('WN','WS','WNS'):
                        write([label,n,name,a,len(ix),(x[ix]>0).sum(),*diagnostic(sets,x,['WNS'.index(c)for c in a])])
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
