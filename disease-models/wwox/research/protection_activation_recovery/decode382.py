"""Decode the repeated identity on held-out presentation pairs, not new images or animals.
Usage: SCRATCH BLOCKS session_index, or SCRATCH BLOCKS OUT. One BLAS thread."""
from vb_read382 import *
def decode(x,y,train,test,style):
    mu=x[train].mean(0);sd=x[train].std(0)
    z=(x-mu)/np.maximum(sd,.2)
    if style=='norm':z/=np.maximum(np.linalg.norm(z,axis=1,keepdims=True),1e-8)
    means=np.stack([z[train&(y==i)].mean(0) for i in range(8)])
    assert np.isfinite(means).all()
    # Fixed tie order independent of the test event and treatment side.
    return (2*z[test]@means.T-(means**2).sum(1)).argmax(-1)
def run(q,blocks,i):
    sessions,_=pop(q);s=sorted(sessions)[i-1]
    with np.load(q/f'{s}.npz')as f:d=dict(f)
    a,p,m,_,_=pairs(d)
    img,om=m.T
    x=d['image_name'][a];miss=d['omitted'][a]==1
    names,lab=np.unique(x[~miss],return_inverse=True)
    assert len(names)==8
    y=np.full(len(x),-1);y[~miss]=lab
    target=y[img];assert np.array_equal(target,y[om+1]) and np.array_equal(target,y[img+1])
    good=(~miss)&(d['is_change'][a]==0)
    for k in [-2,-1,1,2]:good&=np.roll(x,k)==x
    good[:5]=good[-5:]=False
    for pos in [-1,0,1,2]:good[m.ravel()+pos]=False
    t=np.arange(len(a));fold=t*5//len(t)
    keys=np.sort(fold[m],axis=1)
    partitions=[]
    for b in np.unique(keys,axis=0):
        test=np.all(keys==b,axis=1)
        ix=~np.isin(fold,b)
        train=good&(np.convolve(ix.astype(int),np.ones(11,int),'same')==11)
        assert not train[m[test].ravel()].any()
        assert np.min(np.bincount(y[train],minlength=8))>=5
        partitions.append((train,test))
    assert np.all(np.sum([x[1] for x in partitions],axis=0)==1)
    rows=[]
    for tag,ix in [('active',a),('replay',p)]:
        for j in [1,3,4,5]:
            for typ in ['count','binary','norm']:
                mat=d['counts'][:,ix,j].T.astype(float)
                if typ=='binary':mat=(mat>0).astype(float)
                pred=np.zeros((len(m),2,4),int)
                for train,test in partitions:
                    te=m[test,:,None]+np.arange(-1,3)[None,None,:]
                    pred[test]=decode(mat,y,train,te,typ)
                hit=pred==target[:,None,None]
                outputs=np.sum(hit,axis=0)
                for pos in range(4):
                    loss=np.sum(hit[:,0,pos]&~hit[:,1,pos])
                    gain=np.sum(hit[:,1,pos]&~hit[:,0,pos])
                    rows.append([i,tag,typ,j,pos-1,len(target),*outputs[:,pos],gain,loss])
    file=blocks/f'res_{i}.tsv';tmp=file.with_suffix('.partial')
    with tmp.open('w')as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
    tmp.replace(file)
    print(i,len(m),len(partitions),flush=True)
def summary(blocks,out):
    d={}
    merged=[]
    for i in range(1,18):
        for row in csv.reader(open(blocks/f'res_{i}.tsv'),delimiter='\t'):
            subject,tag,typ,j,pos,*nums=row
            n,r,o,g,l=map(int,nums)
            assert int(subject)==i and g-l==o-r
            d.setdefault((tag,typ,j,pos),[]).append([r/n,o/n,(o-r)/n])
            merged.append(row)
    assert len(d)==96
    with open(out/'decode382.tsv','w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n')
        wr.writerow('mouse block signal window pos trials ref_correct gap_correct gain loss'.split());wr.writerows(merged)
    with open(out/'accuracy382.tsv','w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n')
        wr.writerow('block signal window pos ref after change median higher lo hi'.split())
        for key,z in d.items():
            a=np.asarray(z);assert a.shape==(17,3)
            rng=np.random.default_rng(382123)
            e=a[rng.integers(len(a),size=(20000,len(a))),2].mean(1)
            wr.writerow([*key,*np.round(a.mean(0),6),round(np.median(a[:,2]),6),sum(a[:,2]>0),*np.round(np.quantile(e,[.025,.975]),6)])
if __name__=='__main__':
    q,b=map(Path,sys.argv[1:3])
    if sys.argv[3].isdigit():run(q,b,int(sys.argv[3]))
    else:summary(b,Path(sys.argv[3]))
