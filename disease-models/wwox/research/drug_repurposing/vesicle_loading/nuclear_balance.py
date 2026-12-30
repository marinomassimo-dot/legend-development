"""Descriptive, paired V0 to V1 ratios in nuclear pools with negative controls."""
from panels import panels
from common import *
import sys
from collections import Counter,defaultdict
groups=dict(exc='SLC17A7 CAMK2A SATB2 RBFOX3',inh='GAD1 GAD2 SLC32A1',astro='AQP4 ALDH1L1 SLC1A3 GLUL',oligo='SOX10 OLIG2 MOG PLP1')
DLX='LHX6 SST VIP ERBB4 DLX1 DLX2 DLX5 DLX6'
def gate(z,d,names,arm):
    def idx(s):return [names.index(g) for g in s.upper().split()]
    def pos(s):return (z[idx(s)]>0).sum(0)>=2
    for name in ['GAD','DLX','exc','astro','oligo']:
        group='inh' if name in ('GAD','DLX') else name
        use=pos(dict(groups,GAD='GAD1 GAD2',DLX=DLX)[name])
        use&=~np.any([pos(s) for k,s in groups.items() if k!=group],axis=0)
        for th in (500,2000):
            keep=use&(d>=th)
            st=np.searchsorted(np.quantile(d[keep],np.arange(1,6)/6),d)
            for mode in ('depth','state') if group in ('exc','inh') else ['depth']:
                v=defaultdict(lambda:[[],[]])
                marks=idx('LHX6 SST VIP' if group=='inh' else 'DCX SOX11 CALB1 PROX1 WFS1 GRIK4')
                for i in np.flatnonzero(keep):
                    g=tuple(z[marks,i]>0) if mode=='state' else ()
                    v[st[i],g][arm[i]].append(i)
                common=[p for p in v.values() if all(p)]
                support=sum(min(map(len,p)) for p in common)
                if not support:continue
                weight=np.zeros((len(d),2))
                for p in common:
                    for k,u in enumerate(p):weight[u,k]=min(map(len,p))/len(u)/support
                assert np.allclose(weight.sum(0),1.)
                yield [name,th,mode,*np.sum(weight>0,0),support],weight

def main(cache):
    mat=np.load(cache/'nuclear.npz')
    z,d,names,arm,span=(mat[g] for g in ('z','d','names','arm','span'))
    names=names.tolist();records=Counter(names)
    def ix(s):
        assert all(records[g]==1 for g in s.upper().split())
        return [names.index(g) for g in s.upper().split()]
    unique=np.array([records[g]==1 for g in names])
    ids=[ix(panels[t]) for t in ('v0','v1')]
    targets=sum(ids,[])+ix('Slc32a1 Gad2 Slc38a1 Slc16a7 Mpc1 Ckb Clcn3 Clcn4 Pdxk Pnpo Gls Slc6a1 Slc6a8 Ckmt1 Pgk1 Hk1')
    valid=unique&(span>0)
    valid[targets]=False
    valid[ix(' '.join(groups.values())+' '+DLX)]=False
    result=[];matched=[];influence=[];bench=[]
    def ratio(a):
        return np.divide(a[...,1],a[...,0],out=np.full(a.shape[:-1],np.nan),where=a[...,0]>0)
    rng=np.random.default_rng(20261230)
    for info,w in gate(z,d,names,arm):
        n=(w.sum(1)>0)
        T=z[:,n]
        a=T@(w[n]*1e6/d[n,None])
        b=(T>0)@w[n]


        for i in targets:
            bench.append([*info,names[i],span[i],*T[i,arm[n]==0].sum(keepdims=True),*T[i,arm[n]==1].sum(keepdims=True),*b[i],*a[i],float(ratio(a[i]))])
        def measure(skip):
            p=np.array([a[[i for i in group if i not in skip]].sum(0) for group in ids])
            u,v=ratio(p)
            return [u,v,u/v if v>0 else np.nan]
        lead=[max(group,key=lambda i:np.sum(a[i])) for group in ids]
        for skip in [[]]+[[i] for i in sum(ids,[])]+[lead]:
            influence.append([*info,'+'.join(names[i] for i in skip) or 'none',*measure(skip)])
        # Use combined captures for matching to avoid selecting on controls alone.
        for source in ('combined','control'):
            A=a.mean(1) if source=='combined' else a[:,0]
            B=b.mean(1) if source=='combined' else b[:,0]
            U=valid&(A>0)&(B>0)
            for length in (0,1):
                sampled={}
                for j in targets:
                    if span[j]==0 or A[j]<=0:continue
                    dist=np.full(len(A),np.inf)
                    dist[U]=np.sqrt(np.log2(A[U]/A[j])**2+np.log2(B[U]/B[j])**2+length*np.log2(span[U]/span[j])**2)
                    near=np.argsort(dist,kind='stable')[:30]
                    assert np.isfinite(dist[near]).all()
                    sampled[j]=near
                    rr=ratio(a[near])
                    finite=rr[np.isfinite(rr)]
                    fc=float(ratio(a[j]))
                    matched.append([*info,source,length,names[j],fc,len(finite),dist[near[-1]],np.median(finite) if len(finite) else np.nan,np.mean(finite<=fc) if len(finite) and np.isfinite(fc) else np.nan])
                # Each panel draws distinct features. Conditional on the fixed observed pools.
                test=[[j for j in group if j in sampled] for group in ids]
                used=np.empty((10000,0),int)
                pseudo=[]
                for group in test:
                    values=np.zeros((len(used),2))
                    for j in group:
                        draw=rng.choice(sampled[j],len(used))
                        while True:
                            dup=np.any(used==draw[:,None],axis=1)
                            if not np.any(dup):break
                            draw[dup]=rng.choice(sampled[j],dup.sum())
                        used=np.c_[used,draw]
                        values+=a[draw]
                    pseudo.append(ratio(values))
                F=measure(set(sum(ids,[]))-set(sampled))
                with np.errstate(divide='ignore',invalid='ignore'):dist=pseudo[0]/pseudo[1]
                dist=dist[np.isfinite(dist)]
                result.append([*info,source,length,*map(len,test),*F,len(dist),*np.quantile(dist,[.05,.5,.95]),np.mean(dist<=F[2])])
    head='gate cutoff match ctrl loss support '
    save('sector.tsv',head+'reference length n0 n1 V0 V1 balance finite q05 q50 q95 lower_fraction',result)
    save('sector_omit.tsv',head+'omit V0 V1 balance',influence)
    save('sector_features.tsv',head+'gene span controlUMI lossUMI ctl_detect loss_detect ctlCPM lossCPM ratio',bench)
    save('sector_match.tsv',head+'reference length gene ratio eligible radius reference_ratio lower_fraction',matched)
if __name__=='__main__':main(Path(sys.argv[1]))
