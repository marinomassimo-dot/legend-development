"""Sensitivity to conditional random allocation within each technical pair.
Exact finite-population variance, numerical bounds on absolute tail, no biological test.
"""
from pathlib import Path
import math,sys
import numpy as np
from links import read,save
from statistics import median
def single(a,b,c,d):
    # a and c are included, b and d are competing paths
    n=a+b;m=c+d
    u=a+c;v=b+d
    t=n+m
    x=np.arange(max(0,n-v),min(n,u)+1)
    def logfact(k):return math.lgamma(k+1)
    def lprob(j):return -sum(logfact(k) for k in (j,u-j,n-j,v-n+j))
    y=np.array([lprob(int(j)) for j in x])
    mask=y>y.max()-45
    p=np.exp(y-y.max());p/=p.sum()
    vals=100*((u-x)/m-x/n)
    var=1e4*t*t/(m*n*(t-1))*(u/t)*(v/t)
    assert abs(p@vals)<1e-6 and abs(p@(vals**2)-var)<1e-6
    return n,m,100*(c/m-a/n),var,vals[mask],p[mask],p[~mask].sum()
def numerical(cells,observed,res):
    shifts=[];pops=[];discard=0
    for coef,x,p,lost in cells:
        shifts.append(np.rint(coef*x/res).astype(int))
        pops.append(p);discard+=lost
    starts=sum(a.min() for a in shifts)
    spans=sum(int(np.ptp(a)) for a in shifts)
    n=2**int(spans).bit_length()
    f=np.ones(n//2+1,dtype=complex)
    for a,p in zip(shifts,pops):
        f*=np.fft.rfft(np.bincount(a-a.min(),weights=p,minlength=n))
    dist=np.maximum(np.fft.irfft(f,n)[:spans+1],0)
    assert abs(dist.sum()-1)<1e-8
    margin=len(cells)*res/2+1e-10
    delta=np.abs((np.arange(spans+1)+starts)*res)
    return dist[delta>=abs(observed)+margin].sum(),min(1,dist[delta>=abs(observed)-margin].sum()+discard)
def run(d,o):
 rows=read(d/'adult_by_label.tsv')
 obs=[];stats=[]
 for g in sorted(set(t['gene']for t in rows)):
    for q in ['n','high']:
        tab={(t['gsm'],t['order']):t for t in rows if t['gene']==g and t['quality']==q}
        keys=sorted(set(k for k,r in tab))
        z={};cls={};tot=[]
        for k in keys:
            a,b=[tab[k,r]for r in ('1','2')]
            assert a['label']==b['label']
            cls[k]=a['label']
            counts=[int(t[y]) for t in (a,b)for y in ('includes','other')]
            z[k]=single(*counts)
            n,m,gap,var,*_=z[k]
            obs.append([g,q,k,cls[k],*counts,gap,math.sqrt(var),gap/math.sqrt(var)])
        for excluded in ([],['GSM6636878']):
            keep=[k for k in keys if k not in excluded]
            def weight(k,s):return (1 if cls[k]=='P47T'else -1)/sum(cls[j]==cls[k]for j in s)
            def change(s):return sum(weight(k,s)*z[k][2]for k in s)
            gap=change(keep)
            sd=math.sqrt(sum(weight(k,keep)**2*z[k][3]for k in keep))
            cuts=[change([j for j in keep if j!=k])for k in keep]
            vals=[(weight(k,keep),*z[k][4:])for k in keep]
            a,b=numerical(vals,gap,0.01)
            c,e=numerical(vals,gap,0.002)
            assert max(a,c)<=min(b,e)+1e-9
            stats.append([g,q,len(keep),median(n for k in keep for n in z[k][:2]),gap,sd,min(cuts),max(cuts),max(a,c),min(b,e)])
 save(o/'split.tsv','gene quality gsm group inc_1 alt_1 inc_2 alt_2 diff_pp conditional_sd standardized',obs)
 save(o/'allocation.tsv','gene quality labels median_support gap_pp conditional_sd gap_low_omit gap_high_omit tail_low tail_high',stats)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
