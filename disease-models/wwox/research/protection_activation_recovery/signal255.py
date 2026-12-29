"""Public tissue and pooled hippocampal nuclei. Run python3 signal255.py OUT from root.
No assignment of effect to an individual and no quantitative disease ranking.
"""
import numpy as np
from pathlib import Path
import sys
import junction215 as j
from covary245 import logcenter
import mix179 as pools
from interaction249 import dump
from transfer251 import fold
from itertools import product
T=('ADRA1A ADRA1B ADRA2A ADRB1 ADRB2 ITPR2 PLCB1 SLC9A1 SLC9A5 SLC4A4 SLC4A7 SLC4A8 SLC4A10 '
   'CAR2 CAR14 HCN1 HCN2 KCNJ10 KCNMA1 ATP1A2 ATP1A3 GJA1 GJB6 AQP4 SNTA1 SLC16A1 SLC16A7 '
   'KCNQ2 KCNQ3 KCNJ11 ABCC8 GSR GCLC GCLM GSS GPX1 WWOX').split()
REFS={'astro':'ALDH1L1 SOX9 HEPACAM GLUL','neuron':'SYN1 SNAP25 SYT1 MAP2','GABA':'GAD1 GAD2 SLC32A1'}
gates=dict(pools.PANELS)
gates['Astro']=REFS['astro']
G=list(dict.fromkeys(T+' '.join(gates.values()).split()+'SLC1A3 DCX SOX11 CALB1 PROX1 WFS1 GRIK4 PVALB SST'.split()))
def source():
    old,pan=pools.PANEL,pools.PANELS.copy()
    try:
        pools.PANEL=G
        # The reader is shared with glia176. Do not select any gate twice.
        pools.PANELS.clear()
        d,a,x,_=pools.read()
    finally:
        pools.PANEL=old
        pools.PANELS.update(pan)
    assert x.shape==(len(a),len(G)) and pools.g.PANELS==pan
    return d,a,x
def masks(x,alt):
    p=gates.copy()
    if alt:p['Astro']='ALDH1L1 SOX9 SLC1A3 HEPACAM'
    return {k:x[:,[G.index(i) for i in v.split()]]>0 for k,v in p.items()}
def match(mask,a,x,d,pattern,g,n):
    # Pooled cut points on the selected class including both arms.
    ix=np.flatnonzero(mask);cats=[np.searchsorted(np.quantile(d[ix],np.arange(1,n)/n),d[ix])]
    if pattern is not None:cats.extend(pattern[ix].T)
    if g=='Exc' and pattern is not None:
        flag=lambda j:x[ix,G.index(j)]>0
        cats.extend([flag('DCX')|flag('SOX11')]+[flag(k)for k in 'CALB1 PROX1 WFS1 GRIK4'.split()])
    if g=='Inh' and pattern is not None:
        cats.extend([x[ix,G.index(k)]>0 for k in ['PVALB','SST']])
    _,lab=np.unique(np.stack(cats).T,axis=0,return_inverse=True)
    ct=np.stack([np.bincount(lab[a[ix]==b],minlength=max(lab)+1)for b in (0,1)])
    wt=ct.min(0);w=wt[lab]/ct[a[ix],lab]
    ans=[]
    for b in (0,1):
        keep=(a[ix]==b)&(w>0);k=ix[keep];z=w[keep]
        q=x[k,:len(T)]
        assert np.isclose(z.sum(),wt.sum())
        cp=1e6*q/d[k,None]
        cpm=np.average(cp,axis=0,weights=z)
        weighted=1e6*(z@q)/(z@d[k])
        a1=np.where(q>0,z[:,None],0)
        det=a1.sum(0)/z.sum()
        eff=np.divide((z@cp)**2,np.sum((z[:,None]*cp)**2,axis=0),out=np.zeros(len(T)),where=(z@cp)>0)
        ans.append((len(ix[a[ix]==b]),len(k),q.sum(0),cpm,weighted,det,eff))
    return wt.sum(),ans
def pooled(out):
    d,a,x=source();rows=[];sizes=[]
    for alt in (0,1):
        p=masks(x,alt);h={k:v.sum(1)for k,v in p.items()}
        for g,l in product(['Inh','Exc','Astro'],[2,3]):
            mask=(h[g]>=l)&(np.stack([v for k,v in h.items()if k!=g]).max(0)<2)
            for nz,pat in ((1,False),(10,False),(5,True),(10,True)):
                weight,ab=match(mask,a,x,d,p[g] if pat else None,g,nz)
                cc,kk=ab
                key=[g,alt,l,nz,int(pat),weight]
                sizes.append(key+[cc[0],kk[0],cc[1],kk[1]])
                for i,k in enumerate(T):
                    ratio=lambda j:kk[j][i]/cc[j][i]if cc[j][i]else np.nan
                    rows.append(key+[k]+[z[i]for j0 in range(2,7)for z in [cc[j0],kk[j0]]]+[ratio(3),ratio(4),ratio(5)])
    dump(out/'cell255.tsv','population alt hits bins pattern weight gene UMI_C UMI_K CPM_C CPM_K aggregate_C aggregate_K detect_C detect_K effective_C effective_K fold agg_fold det_fold',rows)
    dump(out/'support255.tsv','population alt hits bins pattern weight pool_C pool_K match_C match_K',sizes)
def tissue(out):
    old=j.genes;j.genes=T+' '.join(REFS.values()).split()
    data=[]
    try:
        for name,layer,x,ctl,universe,q,k in j.datasets():
            with np.errstate(divide='ignore',invalid='ignore'):
                lg={g:np.log2(t)for g,t in x.items()}
                refs={'raw':np.zeros(len(ctl)),'median':logcenter(universe)}
                refs.update({ref:np.mean([lg[h] for h in panel.split()],axis=0)for ref,panel in REFS.items()})
                for gene in T:
                    for ref,r in refs.items():
                        v=lg[gene]-r
                        balanced=2**(q[k]@v) if q is not None and np.isfinite(v).all()else np.nan
                        data.append([name,layer,gene,ref,ctl.sum(),(~ctl).sum(),min(x[gene]),*fold(v,ctl),balanced])
    finally:j.genes=old
    dump(out/'layers255.tsv','model layer gene ref ctrl loss min_input fold omit_min omit_max sex_balanced',data)
if __name__=='__main__':
    out=Path(sys.argv[1]);pooled(out);tissue(out)
