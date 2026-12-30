"""Public M1. Nested selection within mouse or batch, same 265 cache. CACHE OUT."""
import sys
import csv
import json
from pathlib import Path
from collections import Counter
import numpy as np
from function348 import samples, features, col, countmean, MODELS

CAND=[g for g in MODELS if g!='base' and '+' not in g and '*' not in g]


def blocks(v,k,seed):
    rng=np.random.default_rng(seed)
    values,key=np.unique(v,return_inverse=True)
    return (rng.permutation(len(values))%k)[key]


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
    names=['base','fixed','chosen','channel','matrix']
    tallies=[]
    kb=CAND.index('Kcnb1')
    ac=CAND.index('Acan')
    with (out/'nested351.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('split repeat cells mice folds min_train max_excluded model rmse gain improved_mice'.split())
        for split,repeat in [('batch',0)]+[('mouse',i) for i in range(10)]:
            group=batch if split=='batch' else blocks(ms,8,99301+repeat)
            pred=np.full((len(r),len(names)),np.nan)
            selection=Counter()
            sizes=[]
            for h,val in enumerate(np.unique(group)):
                test=group==val
                train=~np.isin(ms,ms[test])
                assert not set(ms[test])&set(ms[train])
                sizes.append([sum(train),sum(~train&~test)])
                inside=np.full(len(r),-1)
                inside[train]=blocks(ms[train],5,10401+repeat*19+h)
                err=np.full_like(Z,np.nan)
                for k in range(5):
                    a=train&(inside!=k)
                    b=inside==k
                    for j in range(len(CAND)):
                        err[b,j]=(predict(a,b,[j])-y[b])**2
                losses=np.array([countmean(v[train],ms[train]).mean() for v in err.T])
                assert np.isfinite(losses).all()
                pair=sorted(np.argsort(losses,kind='stable')[:2])
                selection.update([tuple(CAND[i]for i in pair)])
                for j,idx in enumerate(([],[kb,ac],pair,[kb],[ac])):
                    pred[test,j]=predict(train,test,idx)
            assert np.isfinite(pred).all()
            errors=[countmean((a-y)**2,ms)for a in pred.T]
            for i,e in enumerate(errors):
                write([split,repeat,len(r),len(np.unique(ms)),len(np.unique(group)),
                       min(x[0]for x in sizes),max(x[1]for x in sizes),names[i],
                       round(e.mean()**.5,8),round(1-e.mean()/errors[0].mean(),8),sum(e<errors[0])])
            tallies.extend([[split,repeat,*a,v]for a,v in sorted(selection.items())])
    with (out/'choices351.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n')
        write.writerow('split repeat marker1 marker2 folds'.split())
        write.writerows(tallies)


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
