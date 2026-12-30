"""Public M1 selection checks. Run python3 challenge349.py CACHE OUT on the 265 cache."""
import sys
import csv
import json
import gzip
from pathlib import Path
import numpy as np
from function348 import samples, features, col, countmean, src
from grid266 import runmodels


def allgenes(q,r):
    lookup={}
    for path in sorted(q.glob('data8*.json')):
        for u in json.loads(path.read_text())['results']:
            lookup[u['asset_id']]=u['path'].split('cell-')[-1].split('_icephys')[0].replace('-','_')
    with gzip.open(q/'m1_patchseq_exon_counts.csv.gz','rt') as f:
        names=next(f).strip().split(',')[1:]
        idx=[names.index(lookup[x['asset']]) for x in r]
        rows=[]
        genes=[]
        for line in f:
            g,s=line.split(',',1)
            genes.append(g)
            rows.append(np.fromstring(s,sep=',')[idx])
    x=np.stack(rows).T
    return genes,np.log1p(1e6*x/x.sum(axis=1,keepdims=True))


def evaluation(r,y,model,capacity):
    x,n=features(r,'passive')
    ms=col(r,'mouse')
    room=col(r,'prep')=='room'
    if capacity:
        x=np.column_stack([x[:,:n],col(r,'maximum'),x[:,n:]])
        n+=1
    if model:
        z=np.column_stack([col(r,k) for k in model.split('+')])
        x=np.column_stack([x[:,:n],z,x[:,n:]])
        n+=z.shape[1]
    pred=np.full(len(y),np.nan)
    for m in list(np.unique(ms[room]))+[None]:
        train=room & (ms!=m) if m is not None else room
        test=room & (ms==m) if m is not None else ~room
        mat=x-x[train].mean(axis=0)
        sd=mat[train,:n].std(0)
        mat[:,:n]/=np.where(sd<1e-8,1,sd)
        u=mat[train]
        b=np.linalg.solve(u.T@u+np.eye(u.shape[1]),u.T@(y[train]-y[train].mean()))
        pred[test]=y[train].mean()+mat[test]@b
    return [countmean(((pred-y)**2)[u],ms[u]) for u in (room,~room)]


def main(q,out):
    r=samples(q,'exon')
    assert all(min(x['isi'],x['maximum'])>0 for x in r)
    sub=[z for z in r if z['prep']=='room']
    genes,raw=allgenes(q,sub)
    prop=(raw>0).mean(0)
    mean=raw.sum(0)/np.maximum((raw>0).sum(0),1)
    stats=np.column_stack([prop,mean])
    scale=stats[prop>.05].std(0)
    u=~np.isin(genes,src.glist)&(prop>.05)
    x,n=features(sub,'passive')
    ms=col(sub,'mouse')
    with (out/'controls349.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('gene endpoint detection peers_detection mean_positive peers_mean gain n_peers at_least p50 p95 max_gain'.split())
        for g in ('Kcnb1','Acan','Kcns3','Kcnq5','Kcnb2','Gria4','Nptxr'):
            i=genes.index(g)
            assert np.allclose(raw[:,i],col(sub,g))
            distance=np.linalg.norm((stats-stats[i])/scale,axis=1)
            pool=np.flatnonzero(u)
            near=pool[np.argsort(distance[pool],kind='stable')[:200]]
            for endpoint in ('isi','maximum','late'):
                y=col(sub,endpoint)
                gains=runmodels(x[:,:n],x[:,n:],raw[:,np.r_[i,near]],y,ms)[:,5]
                val,rest=gains[0],gains[1:]
                write([g,endpoint,*[round(float(z),6) for z in (prop[i],prop[near].mean(),mean[i],mean[near].mean(),val,len(rest),sum(rest>=val),np.median(rest),np.quantile(rest,.95),rest.max())]])
    joint='Kcnb1+Acan'
    models=['','Kcnb1','Acan',joint,joint+'+Gpx1',joint+'+panel','Kcnb1+panel','Acan+panel']
    for v in r:
        v['intkb']=v['Kcnb1']*v['panel']
        v['intac']=v['Acan']*v['panel']
    models.append(joint+'+panel+intkb+intac')
    with (out/'challenge349.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('outcome capacity model compare series mice rmse_before rmse_after gain min_omit_eval max_omit_eval improved'.split())
        for scale,y in [('isi',col(r,'isi')),('logisi',np.log(col(r,'isi'))),('maximum',col(r,'maximum'))]:
            for cap in ([False,True] if scale!='maximum' else [False]):
                v={name:evaluation(r,y,name,cap) for name in models}
                for name in models[1:]:
                    for ref in ('','Kcnb1','Acan',joint,joint+'+panel'):
                        if name==ref or not set(ref.split('+') if ref else [])<=set(name.split('+')):continue
                        for z,series in enumerate(('room','warm')):
                            a,b=v[ref][z],v[name][z]
                            omit=1-(b.sum()-b)/(a.sum()-a)
                            write([scale,int(cap),name,ref or 'base',series,len(a),
                                   *[round(float(k),7)for k in (np.sqrt(a.mean()),np.sqrt(b.mean()),
                                   1-b.mean()/a.mean(),omit.min(),omit.max())],sum(b<a)])


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
