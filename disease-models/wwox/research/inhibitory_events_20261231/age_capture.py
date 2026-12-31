"""Descriptive rank for Adora1 in matched excitatory nuclei. Single pools, not a significance test."""
from subfield import load,arrays,assign,code,weights,A,B
from pathlib import Path
from ordinals import save
import numpy as np,sys
def run(src):
    genes,z,g=load(src);d,x,h=arrays(genes,z)
    L=dict(assign(h))['AB3'];ok=L=='Exc'
    state=code(x['DCX']+x['SOX11'],z[genes.index('CALB1')].toarray().ravel())
    strata,w,m=weights(ok,d,g,5,state)
    assert m==934
    exclude=set((' '.join([*A.values(),*B.values()])+' Dcx Sox11 Calb1 Adora1 Gabbr1 Gabbr2').upper().split())
    avail=np.array([k not in exclude for k in genes])
    idx=genes.index('ADORA1')
    pos=z.sign()
    def features(v):
        def stats(ko):
            u=v*(g==ko)
            y=(~ok)*(g==ko)
            return np.stack([pos@u/u.sum(),z@(1e6*u/d)/u.sum(),pos@y/y.sum()],1)
        return stats(False),stats(True)
    stats=[];detail=[]
    def assess(fold,train,test,used):
        ctrl,ko=test
        for label,y in [('control',train[0]),('pooled',(train[0]+train[1])/2),('loss',train[1])]:
            for typ,nf in [('amount',2),('context',3)]:
                # A continuous distance on scale ratios. 0.001 stabilizes non-excitatory fractions only.
                u=y[:,:nf].copy()
                if nf==3:u[:,2]+=.001
                use=(u.min(1)>0)&avail
                ids=np.flatnonzero(use)
                dist=np.linalg.norm(np.log(u[ids]/u[idx]),axis=1)
                order=np.argsort(dist,kind='stable')
                for size in (50,100,250):
                    hit=ids[order[:size]]
                    a=ko[idx,:2]/ctrl[idx,:2]
                    assert ctrl[hit,:2].min()>0
                    rr=ko[hit,:2]/ctrl[hit,:2]
                    stats.append([fold,used,label,typ,len(ids),size,dist[order[size-1]],*a,*(rr<=a).sum(0),*np.median(rr,0)])
                    if fold==0 and size==100:
                        for k,y2 in zip(hit,rr):detail.append([label,typ,genes[k],*y2])
    raw=features(w)
    assess(0,raw,raw,m)
    rng=np.random.default_rng(311284)
    for it in range(1,25):
        half=np.zeros(len(g),dtype=bool)
        for t in np.unique(strata[w>0]):
            for a in [False,True]:
                cells=np.flatnonzero((strata==t)&(g==a)&(w>0))
                half[rng.permutation(cells)[:len(cells)//2]]=True
        def reweight(side):
            active=side&(w>0)
            n=np.bincount(strata[active]*2+g[active],minlength=(1+max(strata))*2).reshape(-1,2)
            return active*n.min(1)[strata]/n[strata,g.astype(int)].clip(1)
        a,b=reweight(half),reweight(~half)
        assess(it,features(a),features(b),int(round(b.sum()/2)))
    save('age_comp.tsv','split weight ref matching eligible neighbors radius hit cpm as_low_hit as_low_cpm median_hit median_cpm',stats)
    save('age_neighbors.tsv','ref matching gene fold_hit fold_cpm',detail)
if __name__=='__main__':run(Path(sys.argv[1]))
