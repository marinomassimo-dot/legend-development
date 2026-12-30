"""Public M1 selection challenge. CACHE OUT as in 348. No individual results written."""
import csv
from pathlib import Path
import sys
import numpy as np
from challenge349 import col, src, features, allgenes, evaluation, samples
from grid266 import runmodels


def pairgain(x,d,a,b,y,ms):
    """Fit two standardized features together for each column pair via a Schur complement."""
    p=np.zeros_like(a)
    null=np.zeros(len(y))
    groups,key=np.unique(ms,return_inverse=True)
    for m in groups:
        t=ms!=m
        def z(v):
            sd=v[t].std(0)
            return (v-v[t].mean(0))/np.where(sd<1e-8,1,sd)
        X=np.c_[z(x),d-d[t].mean(0)]
        A,B=z(a),z(b)
        Y=y-y[t].mean()
        q=X[t]
        iv=np.linalg.solve(q.T@q+np.eye(q.shape[1]),q.T)
        null[~t]=y[t].mean()+X[~t]@(iv@Y[t])
        ra=A-X@(iv@A[t])
        rb=B-X@(iv@B[t])
        aa=1+np.sum(A[t]*ra[t],0)
        bb=1+np.sum(B[t]*rb[t],0)
        ab=np.sum(A[t]*rb[t],0)
        da=ra[t].T@Y[t]
        db=rb[t].T@Y[t]
        det=aa*bb-ab*ab
        p[~t]=null[~t,None]+ra[~t]*((bb*da-ab*db)/det)+rb[~t]*((aa*db-ab*da)/det)
    wt=1/np.bincount(key)[key]
    return 1-((p-y[:,None])**2).T@wt/np.dot((null-y)**2,wt)


def compare(q,rows,out):
    r=[v for v in rows if v['prep']=='room']
    genes,raw=allgenes(q,r)
    prop=(raw>0).mean(0)
    mean=raw.sum(0)/np.maximum((raw>0).sum(0),1)
    stats=np.column_stack([prop,mean])
    scale=stats[prop>.05].std(0)
    pool=np.flatnonzero(~np.isin(genes,src.glist)&(prop>.05))
    x,n=features(r,'passive')
    ms=col(r,'mouse')
    y=col(r,'isi')
    lead=[]
    rivals=[]
    best=[]
    rng=np.random.default_rng(20261230)
    for g in ('Kcnb1','Acan'):
        k=genes.index(g)
        lead.append(raw[:,k])
        dist=np.linalg.norm((stats[pool]-stats[k])/scale,axis=1)
        ix=pool[np.argsort(dist,kind='stable')[:200]]
        rivals.append(raw[:,ix])
        best.append(runmodels(x[:,:n],x[:,n:],rivals[-1],y,ms)[:,5])
    # Each pool contains 200 matches. Draw six different candidates per pool in each
    # challenge. Compare the first choice and the winner on this same evaluation.
    sel=[np.array([rng.choice(200,6,replace=False) for _ in range(500)]) for _ in range(2)]
    indices=[]
    for f in (1,6):
        indices.append([t[np.arange(len(t)),np.argmax(g[t[:,:f]],axis=1)] for t,g in zip(sel,best)])
    indices.append([np.array([np.argmax(g)])for g in best])
    arrays=[np.column_stack([lead[j]]+[rivals[j][:,s[j]]for s in indices]) for j in (0,1)]
    gains=pairgain(x[:,:n],x[:,n:],*arrays,y,ms)
    assert np.isclose(gains[0],.0607162,atol=1e-6)
    with (out/'selection350.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('candidates_per_side draws unique_pairs observed_gain median p95 maximum at_least'.split())
        for size,v,s in zip([1,6,200],np.split(gains[1:],[500,1000]),indices):
            write([size,len(v),len(set(zip(*s))),*[round(float(k),7)for k in
                   (gains[0],np.median(v),np.quantile(v,.95),max(v))],int(sum(v>=gains[0]))])


def main(q,out):
    src.labels['flag']='Wildness'
    rows=samples(q,'exon')
    compare(q,rows,out)
    allrows,_=src.read(q,'exon')
    with (out/'family350.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('family rule series cells mice model detected_kcnb1 detected_acan gain improved'.split())
        for family in ('Pvalb','IT','Sst'):
            for check in ('all','unchanged'):
                r=[v for v in allrows if v['group']==family and v['r']>0 and
                   all(np.isfinite(col([v],k)[0]) for k in ('age','reads','genes','quality','r','sag','v','isi')) and
                   (check=='all' or v['flag']==0)]
                y=col(r,'isi')
                base=evaluation(r,y,'',False)
                for model in ('Kcnb1','Acan','Kcnb1+Acan'):
                    pred=evaluation(r,y,model,False)
                    for i,t in enumerate(('room','warm')):
                        z=[a for a in r if a['prep']==t]
                        if not z:continue
                        write([family,check,t,len(z),len(base[i]),model,
                               sum(x['Kcnb1']>0 for x in z),sum(x['Acan']>0 for x in z),
                               round(float(1-pred[i].mean()/base[i].mean()),7),sum(pred[i]<base[i])])


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
