"""Reweight after single omission and removal of individual inhibitory gate markers."""
import sys
import numpy as np
from pathlib import Path
from bulk import save
from inputs import nu
def run(folder,out,cache=None):
    if cache:
        d=np.load(cache)
        i={g:k for k,g in enumerate(d['genes'])}
        a=d['counts']
        ko=d['ko']
    else:
        _,i,a,ko,_=nu.read(folder)
    n=a.sum(axis=0)
    hits=lambda s:sum((a[i[g]]>0).astype(int) for g in s.split())
    z=np.floor(2*np.log2(n)).astype(int)*4+(hits('DCX SOX11')>0)+2*hits('CALB1')
    e=hits('SLC17A7 CAMK2A SATB2 NEUROD6')
    rows=[]
    for rule in ['GAD1 GAD2 SLC32A1','GAD1 GAD2','GAD1 SLC32A1','GAD2 SLC32A1','GAD1 GAD2 SLC32A1 LHX6']:
        for limit in [1,2]:
            pick=np.flatnonzero((hits(rule)>=2)&(e<limit))
            a0=ko[pick]
            code=z[pick]
            W=[]
            for j in range(-1,len(pick)):
                t=np.arange(len(pick))!=j
                masks=[t&~a0,t&a0]
                cnt=np.array([np.bincount(code[m],minlength=code.max()+1) for m in masks])
                W.append([mask*np.min(cnt,axis=0)[code]/np.maximum(tab[code],1) for mask,tab in zip(masks,cnt)])
            W=np.stack(W);mass=W.sum(2)
            for gene in ['CPLX1','CPLX2','SYN2','SYT2','SYP']:
                y=a[i[gene],pick]
                pos=W@(y>0)
                tot=W@y
                vals=[tot/(W@n[pick]),pos/mass,np.divide(tot,pos,out=np.full_like(tot,np.nan),where=pos>0)]
                for stat,v in zip(['cpm','detection','umi_positive'],vals):
                    if np.min(v[:,0])<=0 or not np.isfinite(v).all():continue
                    f=v[:,1]/v[:,0]
                    rows.append([rule.replace(' ','+'),limit,round(mass[0,0]),gene,stat,*np.round([f[0],min(f[1:]),max(f[1:])],5)])
    save(out/'omit.tsv','gate excit_below mass gene measure ratio min_leave max_leave',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
