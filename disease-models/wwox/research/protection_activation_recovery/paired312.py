"""Public postnatal screen, matched cell classes within animals. Run paired312.py UCSC_CACHE OUT.
Reproduce the preceding support, compare joint Nptn and Bsg profiles on shared mice.
"""
import numpy as np
from pathlib import Path
import json,sys
from mature284 import load,band,weighted,dump
from receptor308 import ratio
from sharing306 import baseline
FLAGS='Slc1a2 Aqp4 Pecam1 Kdr Cldn5 Flt1 Gfap Aldh1l1'.split()
GENES='Nptn Bsg Emb Wwox Slc16a7 Slc16a1 Slc16a3 Mpc1 Mpc2 Oxct1 Ldha Ldhb Sirt3 Slc2a3 Slc2a1 Pcp4 Tubb3 Map2 Snap25 Nrxn1 Nlgn2 Lhfpl4 Arhgef9 Shisa7'.split()

def groups(cache):
    info={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    sub='predicted_subclass'
    def code(k):return np.array([int(v[:3]) if v[:3].isdigit() else -1 for v,n in info[k]['valCounts']])
    def select(ct,pv,sst,raw,match):
        return ct&np.isin(code(sub)[raw(sub)],[4,5,6,7,22,30,52,53])
    x,d,mice,lit,tg,gg,pv,col=load(cache,'other312.sha256',select)
    types=code(sub)[col(sub)]
    ctrl=[gg.index(a)for a in ('Non_target','Safe_target')]
    wwx=gg.index('Wwox')
    groups={'PV':pv,'SST':types==53,'IT':types<=7,'ET':types==22,'CT':types==30,'Glut':types<52}
    def quant(a,n):
        z=np.zeros(len(tg),int)
        for c in np.unique(types):
            b=types==c;z[b]=band(a[b],n)
        return z
    depth,gu=quant(d,5),quant(col('guideUMIs'),3)
    y=np.column_stack([x[g]for g in GENES+FLAGS])
    hits=(y[:,len(GENES):]>0).sum(1)
    for recipe in ('guide','depth','exclude','strict'):
        for name,mask in groups.items():
            k=mask.copy()
            if recipe=='exclude':k&=hits<2
            if recipe=='strict':k&=hits==0
            keys=[mice[k],types[k],col('batch')[k],depth[k]]
            if recipe!='depth':keys.append(gu[k])
            strata=np.unique(np.column_stack(keys),axis=0,return_inverse=True)[1].ravel()
            ids,w,v=weighted(1e6*y[k,:2]/d[k,None],np.ones(k.sum(),bool),tg[k],ctrl,strata)
            i=np.flatnonzero(k)[ids]
            # One record per observed perturbation and mouse. Last two dimensions are arm, gene.
            X=np.zeros((len(gg),int(mice.max())+1,7))
            np.add.at(X,(tg[i],mice[i]),np.c_[w,w[:,None]*v.reshape(len(i),6)])
            take=k&np.isin(tg,[*ctrl,wwx])
            codes=np.unique(np.column_stack([a[np.isin(tg[k],[*ctrl,wwx])]for a in keys]),axis=0,return_inverse=True)[1].ravel()
            uu,ww,vv=weighted(1e6*y[take]/d[take,None],np.ones(take.sum(),bool),tg[take],ctrl,codes)
            j=np.flatnonzero(take)[uu]
            assert np.array_equal(i[tg[i]==wwx],j)
            np.testing.assert_allclose(X[wwx,:,1:].sum(0),(ww[:,None,None]*vv[:,:,:2]).sum(0).ravel())
            yield recipe,name,X,wwx,dict(zip(mice,lit)),(j,ww,vv,y[j],lit[j])

def values(X,control):
    z=X.reshape((*X.shape[:-1],3,2))
    with np.errstate(divide='ignore',invalid='ignore'):
        v=z[...,0,:]/z[...,control,:]
        return np.concatenate([v,(v[...,0]/v[...,1])[...,None]],axis=-1)

def compare(X,Y,j,c,lit,kind):
    use=((X[:,:,0]>0)&(Y[:,:,0]>0))
    n=use.sum(1)
    m=np.unique(np.where(use[j])[0])
    if not len(m):return None
    def totals(a):
        if kind=='overlap_weight':return (a[:,:,1:]*use[:,:,None]).sum(1)
        return (a[:,:,1:]/np.maximum(a[:,:,0:1],1)*use[:,:,None]).sum(1)
    x,y=[values(totals(a),c)for a in (X,Y)]
    with np.errstate(divide='ignore',invalid='ignore'):r=x[:,2]/y[:,2]
    L=np.array([lit[h] for h in m])
    def sub(a,k):
        u=a[j,m[k]]
        if kind=='equal_mouse':return (u[:,1:]/u[:,:1]).sum(0)
        return u[:,1:].sum(0)
    drops=[]
    for l in np.unique(L):
        a,b=[values(sub(t,L!=l),c)[2] for t in (X,Y)]
        if b>0 and np.isfinite(a/b):drops.append(a/b)
    # Active perturbation comparator labels share controls. No inferential p-values.
    eligible=np.isfinite(r)&(r>0)&(np.arange(len(r))!=j)
    p=[]
    for cutoff in [10,20,30]:
        v=r[eligible&(n>=cutoff)]
        p.extend([len(v),int(sum(v<=r[j])) if np.isfinite(r[j])else np.nan])
    return [len(m),len(np.unique(L)),*x[j],*y[j],r[j],len(drops),min(drops,default=np.nan),max(drops,default=np.nan),*p]

def main(cache,out):
    tbl=[];classes=[];sets={}
    for recipe,name,X,j,lit,more in groups(cache):
        ix,w,v,y,L=more
        z=(w[:,None,None]*v).sum(0)
        if recipe=='guide'and name=='PV':
            baseline('PV Nptn/Bsg',values(X[j,:,1:].sum(0),1)[2],.8465212,axes=[('weight',w.sum())],
                reference_axes=[('weight',95)],settings=recipe,reference_settings='guide',atol=1.e-7)
        for c,s in [(1,'N'),(2,'S')]:
            for pos,g in enumerate(GENES+FLAGS):
                a=z[0,pos];b=z[c,pos]
                classes.append([recipe,name,s,g,w.sum(),len(ix),len(np.unique(L)),int(y[:,pos].sum()),
                                ratio(a,w.sum()),ratio(b,w.sum()),ratio(a,b)])
        if name=='PV':sets[recipe]=X
        else:
            for c,s in [(1,'N'),(2,'S')]:
                for kind in ('equal_mouse','overlap_weight'):
                    a=compare(sets[recipe],X,j,c,lit,kind)
                    if a is not None:tbl.append([recipe,name,s,kind,*a])
    dump(out/'paired312.tsv','recipe other control weighting mice litters pv_nptn pv_bsg pv_ratio other_nptn other_bsg other_ratio interaction omissions low high labels10 at_most10 labels20 at_most20 labels30 at_most30',tbl)
    dump(out/'profile312.tsv','recipe group control gene weight nuclei litters molecules cpm control_cpm ratio',classes)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
