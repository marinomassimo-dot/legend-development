"""Cross-fit nearest image signatures on time segments. No fit on paired or adjacent opportunities.
An image is a class, not an identifier of a mouse. Results remain descriptive.
"""
from describe import *
from collections import Counter
import os
def design_info(z,k,p):
    names=z['names'][:k];o=z['omitted'][:k].astype(bool)
    # Omission identity is that of the previous image, checked against the following one
    prev=np.roll(names,1)
    target=np.where(o,prev,names)
    classes,labels=np.unique(target,return_inverse=True)
    assert len(classes)==8 and 'omitted' not in classes and not o[0]
    assert np.array_equal(labels[p[:,0]],labels[p[:,1]])
    assert np.array_equal(labels[p[:,0]+1],labels[p[:,1]+1])
    run=np.cumsum(target!=np.roll(target,1));run[0]=run[1] if target[0]==target[1] else run[0]
    train=(~o)&(~np.roll(o,1))&(~np.roll(o,-1))&(names==prev)&(names==np.roll(names,-1))
    # Exclude all exact test slots and immediate neighbors used for outcome windows.
    train[[u for i in p.ravel() for u in (i-1,i,i+1)]]=False
    train[[0,-1]]=False
    fold=np.minimum(4,np.arange(k)*5//k)
    border=np.r_[0,np.flatnonzero(np.diff(fold))+1,k]
    splits=[]
    for b in range(5):
        lo,hi=border[b:b+2]
        omit=(run>=run[lo]-1)&(run<=run[hi-1]+1)
        ix=np.flatnonzero(train & ~omit)
        assert np.min(np.bincount(labels[ix],minlength=8))>=10
        splits.append(ix)
    return labels,fold,splits
def event_matrix(z,reg,n,lo,hi):
    times=z['start_time']
    return np.array([a.searchsorted(times+hi/1000)-a.searchsorted(times+lo/1000) for a in (z[reg+str(j)]for j in range(n))],dtype='i2').T
def transform(x,style):
    if style=='pattern':return np.sqrt(x.astype(float))
    if style=='total':return np.sqrt(x.sum(axis=1,keepdims=True).astype(float))
    if style=='any':return (x>0).astype(float)
    if style=='relative':
        u=np.sqrt(x.astype(float))
        return u/(np.sqrt(x.sum(axis=1,keepdims=True)).clip(min=1))
    raise ValueError(style)
def classify(x,y,splits,fold,idx):
    # nearest centroid standardized using training scale, fixed 0.1 floor
    out=np.zeros((len(idx),8))
    for b,ix in enumerate(splits):
        sel=np.flatnonzero(fold[idx]==b)
        tr=x[ix];loc=np.array([tr[y[ix]==q].mean(axis=0) for q in range(8)])
        sd=tr.std(axis=0).clip(min=.1)
        d=(((x[idx[sel],None,:]-loc)/sd)**2).sum(axis=-1)
        wins=(d<=d.min(axis=-1,keepdims=True)+1e-10)
        out[sel]=wins/wins.sum(axis=-1,keepdims=True)
    assert np.allclose(out.sum(axis=1),1)
    return out
def accuracy(v,y):
    # mean recall per image, no population-frequency benefit
    n=np.bincount(y,minlength=8)
    if np.min(n)<1:raise ValueError(n)
    return float((v[np.arange(len(y)),y]/n[y]).sum()/8)
def datasets(row,folder):
    f=root/folder/(row['file']+'.npz')
    if not f.exists():return
    with np.load(f) as z:
        d=dict(z)
    if folder:
        with np.load(root/f.name) as z:
            for k in ('names','omitted','start_time','flashes_since_change','active','is_change'):assert np.array_equal(d[k],z[k])
    yield d,16 if folder else 8
def events(z):
    k,p,m=pairs(z)
    if not len(p):return
    i,j=p.T
    idx=np.array([i,j,i+1,j+1,i-1,j-1])
    y,fold,splits=design_info(z,k,p)
    assert np.all(y[idx]==y[i])
    return k,idx,y,fold,splits
def execute(row,z,n,folder):
    k,idx,y,fold,splits=events(z)
    for reg in areas:
        img=event_matrix(z,reg,n,30,130)
        pre=event_matrix(z,reg,n,-170,-70)
        for b,block in enumerate(blocks):
            a=slice(b*k,(b+1)*k)
            for style in ('pattern','any','total','relative'):
                x=transform(img[a],style);v=transform(pre[a],style)
                # Same decoder on pre and post times. Separately fit pre to test a different representation.
                sx=classify(np.concatenate([x,v]),np.tile(y,2),splits,np.tile(fold,2),np.r_[idx.ravel(),idx.ravel()+k])
                sy=classify(v,y,splits,fold,idx.ravel())
                pred=np.r_[sx,sy].reshape(3,6,len(idx[0]),8)
                for q,label in enumerate(('post','pre','pre_fit')):
                    scores={key:accuracy(pred[q,c],y[idx[0]])for c,key in enumerate(('O','R','G','N','PO','PR'))}
                    yield dict(file=row['file'],mouse=row['mouse'],first=row['first'],units=n,area=reg,block=block,style=style,window=label,matches=idx.shape[1],smallest=min(np.bincount(y[idx[0]])),**{t:round(j,8) for t,j in scores.items()})
def build(out,folder):
    a=[]
    for row in roster():
        for z,n in datasets(row,folder):a.extend(execute(row,z,n,folder))
    dump(out/('identity'+str(n)+'.tsv'),a)
def summarize(out,n):
    outd=defaultdict(list);p=read(out/('identity'+str(n)+'.tsv'))
    for x in p:
        for key in ('R','O','G','N','R-O','G-N','PO-PR'):
            u=key.split('-')
            d=float(x[u[0]])-(float(x[u[1]])if len(u)>1 else .125)
            outd[x['first'],x['area'],x['block'],x['style'],x['window'],key].append(d)
    dump(out/('identity_summary'+str(n)+'.tsv'),[dict(first=f,area=g,block=b,style=s,window=w,key=k,**summary(x))for (f,g,b,s,w,k),x in outd.items()])
if __name__=='__main__':
    out=Path(sys.argv[1]);n=int(sys.argv[2]);build(out,'reserve' if n==16 else '');summarize(out,n)
