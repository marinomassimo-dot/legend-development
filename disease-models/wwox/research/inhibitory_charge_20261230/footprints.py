"""Public mouse mosaic. python3 -B footprints.py CACHE OUT or footprints.py replay OUT"""
import sys,json,csv
from pathlib import Path
import numpy as np
from itertools import combinations
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'protection_activation_recovery'))
from mature284 import load,band,weighted
labels='Gphn Gabrg2 Atp2b2 Atp2b3 Slc12a5 Slc12a2 Gabbr1 Gabbr2 Wwox'.split()
def save(out,name,head,rows):
    with open(out/(name+'.tsv'),'w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        w(head.split())
        for row in rows:w([('NA' if not np.isfinite(x) else format(x,'.10g')) if isinstance(x,(float,np.floating)) else x for x in row])
def extract(d,out,manifest='mosaic.sha256',targets=None):
    selected=labels if targets is None else targets
    info={v['name']:v for v in json.loads((d/'dataset.json').read_text())['metaFields']}
    sub='predicted_subclass'
    def code(k):return np.array([int(v[:3]) if v[:3].isdigit() else -1 for v,n in info[k]['valCounts']])
    def select(ct,pv,sst,raw,match):return ct&np.isin(code(sub)[raw(sub)],[4,5,6,7,52,53])
    x,depth,mouse,lit,tg,gg,pv,col=load(d,str(here/manifest),select)
    types=code(sub)[col(sub)]
    names=list(x)
    ctrl=[gg.index(a)for a in ('Non_target','Safe_target')]
    ids=[gg.index(a) for a in selected]
    keep=np.isin(tg,ctrl+ids)
    y=np.column_stack([x[g][keep] for g in names])
    def binned(vec,n):
        z=np.zeros(len(tg),int)
        for t in np.unique(types):
            h=types==t
            z[h]=band(vec[h],n)
        return z[keep]
    keys=np.column_stack([mouse[keep],types[keep],col('batch')[keep],binned(depth,5),binned(col('guideUMIs'),3)])
    z=1e6*y/depth[keep,None]
    rows=[];support=[]
    for group,k in [('IT',types[keep]<=7),('PV',pv[keep]),('SST',types[keep]==53)]:
        for alg,n in [('guide',5),('depth',4)]:
            st=np.unique(keys[:,:n],axis=0,return_inverse=True)[1].ravel()
            ii,w,v=weighted(z,k,tg[keep],ctrl,st)
            for tag,lab in zip(ids,selected):
                h=tg[keep][ii]==tag
                a=ii[h]
                ls=lit[keep][a]
                ms=mouse[keep][a]
                support.append([group,alg,lab,int(sum(k&(tg[keep]==tag))),len(a),w[h].sum(),len(set(ms)),len(set(ls))])
                for L in sorted(set(ls)):
                    b=ls==L
                    U=np.sum(v[h][b]*w[h][b,None,None],axis=0)
                    total=y[a[b]].sum(0)
                    for j,g in enumerate(names):
                        rows.append([group,alg,lab,L,g,int(total[j]),w[h][b].sum(),*U[:,j]])
    save(out,'support','population match target eligible matched weight mice litters',support)
    save(out,'by_litter','population match target litter gene umi weight observed non safe',rows)
def summary(out):
    data=list(csv.DictReader((out/'by_litter.tsv').open(),delimiter='\t'))
    genes=list(dict.fromkeys(t['gene'] for t in data))
    lit=sorted(set(t['litter'] for t in data))
    assert len(lit)==8,lit
    rows=[];recovery=[];per=[]
    for pop in ['IT','PV','SST']:
        for matching in ['guide','depth']:
            A=np.zeros((len(labels),len(lit),len(genes),5))
            for t in data:
                if t['population']!=pop or t['match']!=matching:continue
                A[labels.index(t['target']),lit.index(t['litter']),genes.index(t['gene'])]=[float(t[v]) for v in ['observed','non','safe','umi','weight']]
            W=A[:,:,:,4]
            n=(W>0).sum(axis=1)
            M=A.sum(axis=1)
            for col,control in [(1,'N'),(2,'S')]:
                for j,l in enumerate(labels):
                    for k,g in enumerate(genes):
                        a=M[j,k,0];b=M[j,k,col];w=M[j,k,4]
                        if not w or not b:continue
                        drops=M[j,k]-A[j,:,k]
                        pos=(W[j,:,k]>0)&(drops[:,col]>0)
                        q=drops[pos,0]/drops[pos,col]
                        rows.append([pop,matching,control,l,g,n[j,k],int(M[j,k,3]),a/w,b/w,a/b,min(q,default=np.nan),max(q,default=np.nan)])
                if pop!='IT':continue
                assert (W>0).all()
                for kind in ['masked','own_only','all']:
                    incl=[g not in labels if kind=='masked' else g in labels if kind=='own_only' else True for g in genes]
                    def vector(idx):
                        z=A[:,idx,:,:].sum(axis=1)[:,incl,:]
                        x=z[:,:,0];r=z[:,:,col]
                        return np.divide(x-r,x+r,out=np.zeros_like(x),where=(x+r)>0)
                    for metric in ['cosine','L1']:
                        results=[]
                        for train in combinations(range(8),4):
                            test=sorted(set(range(8))-set(train))
                            q=vector(test);p=vector(list(train))
                            if metric=='cosine':
                                def unit(x):return x/np.linalg.norm(x,axis=1,keepdims=True)
                                dist=1-unit(q)@unit(p).T
                            else:dist=np.abs(q[:,None,:]-p[None,:,:]).sum(axis=2)
                            assert np.isfinite(dist).all()
                            winner=dist.argmin(1)
                            nearest=dist[-1,:-1].argmin()
                            results.append((winner,nearest))
                            per.append([matching,control,kind,metric,','.join(str(s) for s in train),sum(winner==np.arange(len(labels))),labels[nearest]])
                        win=np.array([r[0] for r in results])
                        self=(win==np.arange(len(labels))).sum(axis=0)
                        freq=np.bincount([r[1] for r in results],minlength=len(labels))
                        for i,l in enumerate(labels):
                            recovery.append([matching,control,kind,metric,l,len(results),self[i],freq[i] if l!='Wwox' else 'NA',self.sum(),win.size])
    save(out,'folds','population match control target gene litters umi cpm reference_cpm fold omit_min omit_max',rows)
    save(out,'recognition','match control panel metric target splits self_hits closest_to_Wwox all_hits all_queries',recovery)
    save(out,'splits','match control panel metric train_index hits closest_to_Wwox',per)
if __name__=='__main__':
    out=Path(sys.argv[2])
    if sys.argv[1]!='replay':extract(Path(sys.argv[1]),out)
    summary(out)
