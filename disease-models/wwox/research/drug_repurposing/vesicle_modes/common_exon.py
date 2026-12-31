"""Finite six-library sensitivity. No phasing, p-values or cell type assignments."""
from tools_vt import *
import numpy as np
from math import comb
r=load('extension_reads.tsv','event measure part')
g=load('extension_gene.tsv','feature')
def values(d):
    return np.array([int(d[x])for x in 'WT1 WT2 KO1 KO2 KO3 KO4'.split()])
def proxy(names):return np.exp(np.mean([np.log(values(g[n,]))for n in names.split()],axis=0))
def ll(y,n,mu):
    m=np.clip(mu,1e-12,1-1e-12)
    return y*np.log(m)+(n-y)*np.log(1-m)
def run():
    event='TBC1D24:16:2497113:2497710'
    out=[];pred=[];units=[]
    s=np.linspace(0,1,1001)
    ratios=dict(uniform=np.ones(6),inh=proxy('GAD1 GAD2 SLC32A1')/proxy('SLC17A7'),lineage=proxy('LHX6 DLX1')/proxy('MAP2 TUBB3 RBFOX3'),state=proxy('SRRM4')/proxy('SRRM3'))
    for m in 'reads Q20 five_words'.split():
        for boundary in ('entry','exit'):
            y=values(r[event,m,boundary]);n=y+values(r[event,m,'skip'])
            h=y.sum();d=n.sum();c=n[:2].sum()
            out.append([m,boundary,c,d-c,h,comb(d-c,h)/comb(d,h),1-.05**(1/c)])
            for name,q in ratios.items():
                scores=[]
                for k in (0.25,1,4,16) if name!='uniform' else (1,):
                    # Mixture weight is a smooth sensitivity function, not an estimated cell fraction.
                    w=k*q/(1+k*q)
                    full=[];coefs=[]
                    for b in [-1,0,1,2,3,4,5]:
                        ids=np.arange(6)!=b
                        best=(-np.inf,None,None)
                        # All combinations of two rates 0..1 in steps of .01
                        for z in s[::10]:
                            fit=w*z+(1-w)*s[::10,None]
                            v=ll(y,n,fit)[:,ids].sum(axis=1)
                            a=np.argmax(v)
                            if v[a]>best[0]:best=v[a],(z,s[::10][a]),fit[a]
                        if b==-1:
                            coefs=best[1]
                            px=best[2]
                            score=best[0]
                        else:full.append(ll(y[b],n[b],best[2][b]))
                    pred.append([m,boundary,name,k,*coefs,score,sum(full),np.prod((1-px[:2])**n[:2]),px[2:].mean()])
                    if m=='reads':
                        for j in range(6): units.append([boundary,name,k,j+1,y[j],n[j],q[j],w[j],px[j]])
    write('common_exon','method boundary control_den loss_den loss_hits p_zero_ctrl_fixed p95_upper_ctrl_binom',out)
    write('common_models','method boundary proxy scaling rate_high rate_low ll loo_ll p_zero_ctrl mean_expected_loss',pred)
    write('common_units','boundary proxy scaling library hits den ratio weight expected',units)
if __name__=='__main__':run()
