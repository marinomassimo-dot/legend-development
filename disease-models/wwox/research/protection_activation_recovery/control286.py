"""Public UCSC mosaic. Select comparison genes by coding span and RNA outside perturbation screen.
From root, control286.py ACCESS_CACHE UCSC_CACHE OUT. Locally cache new public tracks before replay.
"""
from pathlib import Path
import numpy as np
import sys,json,hashlib
from geo285 import coding,dump
from access286 import read_rna
from mature284 import load,band,weighted
HERE=Path(__file__).parent
def selection(access,cache):
    g=coding()
    r=read_rna(access)
    idx=json.loads((cache/'index.json').read_text())
    genes=[k for k in sorted(g) if k in r and k in idx and np.min(r[k][:2])>0]
    x=np.array([[g[k][2]-g[k][1],*r[k][:2]]for k in genes])
    v=x[genes.index('Wwox')];z=np.log2(x/v)
    span=x[:,0]
    length=np.linalg.norm(z,axis=1)
    ordered={}
    for name,y,mask in [('long',length,span>=v[0]*.5),('short',np.linalg.norm(z[:,1:],axis=1),span<=v[0]*.1)]:
        other=[genes[i] for i in np.argsort(y,kind='stable') if mask[i]and genes[i]!='Wwox']
        for k in other[:30]:ordered[k]=(name,g[k][2]-g[k][1],*r[k][:2])
    return ordered
def main(access,cache,out):
    info=selection(access,cache)
    X,d,mice,lit,tg,gg,pv,col=load(cache,manifest='control286.sha256',select=lambda ct,pv,sst,raw,match:ct&match('neuron_type','GABA'))
    keys=[mice,col('batch'),col('predicted_subclass')]
    targets=['Wwox','Ppargc1a','Mef2c','Kcnc1','Syt2','Cplx1','Esrrg']
    ctrl=[gg.index(k)for k in ('Non_target','Safe_target')]
    genes=list(X);raw=np.column_stack(list(X.values()))
    cpm=raw*1e6/d[:,None]
    rows=[];stat=[]
    for label,mask in [('I',d>0),('PV',pv),('other',~pv)]:
        h=np.zeros(len(d));h[mask]=band(d[mask],5)
        _,idx=np.unique(np.column_stack(keys+[h]),axis=0,return_inverse=True)
        i,w,r=weighted(cpm,mask,tg,ctrl,idx.ravel())
        sums=np.zeros((len(gg),*r.shape[1:]))
        np.add.at(sums,tg[i],w[:,None,None]*r)
        support=np.bincount(tg[i],w,minlength=len(gg))
        for ref,j in [('N',1),('S',2)]:
            with np.errstate(divide='ignore',invalid='ignore'):
                ratios=sums[:,0]/sums[:,j]
            def locate(k):
                return np.array([info.get(g,(None,))[0]==k for g in genes])
            for t in targets:
                u=gg.index(t);mass=support[u];q=ratios[u]
                for n,g in enumerate(genes):
                    group,span,p1,p2=info.get(g,('focus',0,0,0))
                    rows.append([label,t,ref,g,group,span,p1,p2,mass,int(raw[i[tg[i]==u],n].sum()),sums[u,0,n]/mass,sums[u,j,n]/mass,q[n]])
                ww=genes.index('Wwox')
                for group in ('long','short'):
                    for policy in ('all','cpm'):
                        sel=locate(group)
                        if policy=='cpm':
                            sel&=(sums[u,j]>=sums[u,j,ww]/2)&(sums[u,j]<=sums[u,j,ww]*2)
                        sel&=np.isfinite(q)
                        if sel.sum()<3:continue
                        with np.errstate(divide='ignore',invalid='ignore'):
                            mid=np.nanmedian(np.where(np.isfinite(ratios[:,sel]),ratios[:,sel],np.nan),axis=1)
                            residual=ratios[:,ww]/mid
                        eligible=(support>=.8*mass)&(support<=1.25*mass)&np.isfinite(residual)&~np.isin(np.arange(len(gg)),[u,gg.index('Wwox')])
                        stat.append([label,t,ref,group,policy,sel.sum(),q[ww],mid[u],residual[u],sum(q[sel]<=q[ww]),eligible.sum(),sum(residual[eligible]<=residual[u])])
    dump(out/'panel286.tsv','population target ref gene group span RNAp1 RNAp2 support raw_umi mean_guide mean_reference ratio',rows)
    dump(out/'relative286.tsv','population target ref group policy n Wwox median residual at_or_below others other_at_or_below',stat)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
