"""Dimensionless K/clamp thought experiment. No species, drug or treatment rates.
Run exchange308.py CACHE OUT with the cycle 307 Allen inputs.
"""
from pathlib import Path
import sys
import numpy as np
from itertools import product
from scipy.integrate import solve_ivp
from same307 import simultaneous,baseline
from interaction249 import dump

def analytic(a,b,g,h,t):
    # c=Cl_i/Cl_* - 1, k=K_o/K_rest - 1. c'=g(k-c), k=b exp(-h t)
    return a*np.exp(-g*t)+g*b*(t*np.exp(-g*t) if h==g else (np.exp(-h*t)-np.exp(-g*t))/(g-h))

def trace(a,b,g,h,t,law):
    def f(u,c):
        k=b*np.exp(-h*u)
        if law=='log':return g*(np.log1p(k)-np.log1p(c))
        if law=='linear':return g*(k-c)
        if law=='oneway':return np.minimum(0,g*(k-c))
        raise ValueError(law)
    sol=solve_ivp(f,(0,t[-1]),[a],rtol=1e-10,atol=1e-12,t_eval=t,method='DOP853',max_step=.25)
    assert sol.success
    if law=='linear':
        np.testing.assert_allclose(sol.y[0],analytic(a,b,g,h,t),rtol=1e-7,atol=1e-9)
    return sol.y[0]

def simulate(out):
    t=np.array([0.,.1,.25,.5,1.,2.,4.,8.])
    rows=[];cross=[]
    for a,h,law in product([.25,.5,1.,2.],[.25,1.,4.],['linear','log','oneway']):
        z={}
        for b,g in product([0.,.5,1.,2.],[.5,1.,2.]):
            c=trace(a,b,g,h,t,law)
            z[b,g]=c
            for u,r in zip(t,c):
                k=b*np.exp(-h*u)
                rows.append([law,a,b,h,g,u,k,r,r/a,np.log((1+r)/(1+k))])
        for b in [.5,1.,2.]:
            for i,u in enumerate(t):
                ref=z[0.,1.][i]
                cap=z[0.,2.][i]-ref
                wave=z[b,1.][i]-ref
                effect=z[b,2.][i]-z[b,1.][i]
                cross.append([law,a,b,h,u,ref,cap,wave,effect,effect-cap])
    dump(out/'clamp308.tsv','law initial_Cl excess_K K_rate carrier_rate time K_now Cl_residual fraction_initial log_drive_out',rows)
    dump(out/'cross308.tsv','law initial_Cl excess_K K_rate time baseline faster_no_K K_at_reference faster_with_K interaction',cross)

def shared(q,out):
    d=simultaneous(q)
    records=[];late=[]
    for path,qry in sorted(d.items()):
        for model,z in sorted(qry.items()):
            v=np.stack([x[1]for x in z.values()])
            for i,t in enumerate(('first','late')):
                raw,base,pre=[v[:,:,j]for j in (i,i+5,i+7)]
                for tol in (0.,.020):
                    for mode,r in [('raw',raw),('base',base),('pre',pre),('raw_base',np.minimum(raw,base)),('raw_pre',np.minimum(raw,pre)),('all',np.minimum(np.minimum(raw,base),pre))]:
                        hit=r>tol
                        yes=hit.all(1);mismatch=hit[:,0]!=hit[:,1]
                        rows=(path,model,t,tol,mode,len(z),yes.sum(),mismatch.sum(),(~yes&~mismatch).sum(),np.sum(hit),np.median(abs(r[:,0]-r[:,1])))
                        records.append(rows)
                        if (path,model,t,tol)==('pvalb_E','time','late',0.)and mode in ['raw','all']:late.append((mode,rows))
    assert {m for m,x in late}=={'raw','all'}
    for m,x in late:
        baseline('disagree',x[7],{'raw':2,'all':7}[m],axes=[('dyad',x[5])],reference_axes=[('dyad',10)],settings=m,reference_settings=m,atol=0.)
    dump(out/'criteria308.tsv','path design window margin_mV criterion dyads yes_yes mixed no_no positive_connections median_abs_contrast_gap_mV',records)

if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    simulate(out);shared(cache,out)
