"""Check animal contributions under the public batch holdout in 351. CACHE OUT."""
import sys
import csv
import json
from pathlib import Path
import numpy as np
from function348 import samples, features, col, countmean, MODELS

CAND=[g for g in MODELS if g!='base' and '+' not in g and '*' not in g]


def main(q,out):
    r=[v for v in samples(q,'exon') if v['prep']=='room']
    ms=col(r,'mouse')
    mapping={}
    for path in sorted(q.glob('data8*.json')):
        for u in json.loads(path.read_text())['results']:
            mapping[u['asset_id']]=u['path'].split('cell-')[-1].split('_icephys')[0].replace('-','_')
    meta={v['Cell']:v['Sequencing batch'] for v in csv.DictReader(open(q/'m1_patchseq_meta_data.csv'),delimiter='\t')}
    batch=np.array([meta[mapping[t['asset']]] for t in r])
    y=col(r,'isi')
    xx,n=features(r,'passive')
    Z=np.column_stack([col(r,g)for g in CAND])
    def predict(train,test,idx):
        x=np.column_stack([xx[:,:n],Z[:,idx],xx[:,n:]])
        j=n+len(idx)
        x-=x[train].mean(0)
        sd=x[train,:j].std(0)
        x[:,:j]/=np.where(sd<1e-8,1,sd)
        z=x[train]
        mu=y[train].mean()
        b=np.linalg.solve(z.T@z+np.eye(z.shape[1]),z.T@(y[train]-mu))
        return x[test]@b+mu
    models={'base':[], 'channel':['Kcnb1'], 'matrix':['Acan'], 'fixed':['Kcnb1','Acan'],
            'redox':['panel'], 'trio':['Kcnb1','Acan','panel'], 'plusGpx':['Kcnb1','Acan','Gpx1']}
    errors={}
    for name,predictors in models.items():
        pred=np.full_like(y,np.nan)
        for v in np.unique(batch):
            test=batch==v
            train=~np.isin(ms,ms[test])
            pred[test]=predict(train,test,[CAND.index(g) for g in predictors])
        assert np.isfinite(pred).all()
        errors[name]=countmean((pred-y)**2,ms)
    with (out/'influence352.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('model reference mice improved gain median_delta min_delete1 max_delete1 trim5_pct drop_best5'.split())
        for name,ref in [('fixed','base'),('fixed','matrix'),('fixed','channel'),('redox','base'),('trio','fixed'),('plusGpx','fixed')]:
            e,r=errors[name],errors[ref]
            delta=r-e
            order=np.argsort(delta)
            jack=(delta.sum()-delta)/(r.sum()-r)
            def gain(i):
                return delta[i].sum()/r[i].sum()
            k=round(.05*len(r))
            write([name,ref,len(r),sum(delta>0),*[round(v,9) for v in
                   (gain(order),np.median(delta),min(jack),max(jack),gain(order[k:-k]),gain(order[:-5]))]])


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
