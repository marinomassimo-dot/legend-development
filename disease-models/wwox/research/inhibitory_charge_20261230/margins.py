"""Replot mouse means as four comparisons by delay. Summaries conditional on support, no causal model."""
from pathlib import Path
import sys
from statistics import mean,median
from late import source,records
from isoforms import emit

def analyze(cache,out):
    _,s=source(cache)
    rows=[]
    def contrasts(a,b):
        off,on=[mean(c)for c in zip(*a)]
        k,both=[mean(c)for c in zip(*b)]
        return [both-on,both-k,both-off,(both-k)-(on-off),both-min(on,k,off)]
    for l,r,delay in [(7,102,'0'),(109,175,'0.5'),(181,218,'2'),(225,275,'gt2')]:
        a,b=[records(s,l,r,cols,'Animal')for cols in ['JKL','NOP']]
        full=contrasts(a,b)
        drops=[contrasts(a[:i]+a[i+1:],b) for i in range(len(a))]+[contrasts(a,b[:i]+b[i+1:]) for i in range(len(b))]
        for name,x,z in zip(['vs_PV','vs_KCC2','vs_neither','interaction','vs_best_other'],full,zip(*drops)):
            rows.append([delay,name,len(a),len(b),x,min(z),max(z)])
    emit(out/'duration.tsv','delay contrast GFP_n KCC2_n seconds omit_min omit_max',rows)
if __name__=='__main__':analyze(*map(Path,sys.argv[1:]))
