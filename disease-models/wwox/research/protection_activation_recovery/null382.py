"""Re-estimate exact primary decoder predictions, verify matches before within-pair label reference."""
from decode382 import *
def main(q,out):
 sessions,_=pop(q)
 r=np.random.default_rng(20261231)
 y=[];null=[];observed=[]
 for i,s in enumerate(sorted(sessions),1):
    with np.load(q/f'{s}.npz')as f:d=dict(f)
    a,p,m,_,_=pairs(d)
    img,om=m.T
    x=d['image_name'][a];miss=d['omitted'][a]==1
    names,lab=np.unique(x[~miss],return_inverse=True)
    truth=np.full(len(x),-1);truth[~miss]=lab;target=truth[img]
    good=(~miss)&(d['is_change'][a]==0)
    for k in [-2,-1,1,2]:good&=np.roll(x,k)==x
    good[:5]=good[-5:]=False
    for pos in [-1,0,1,2]:good[m.ravel()+pos]=False
    t=np.arange(len(a));fold=t*5//len(t)
    keys=np.sort(fold[m],axis=1)
    pred=np.full((2,len(m),2),-1)
    for k,ix in enumerate([a,p]):
        mat=d['counts'][:,ix,3].T.astype(float)
        for b in np.unique(keys,axis=0):
            test=np.all(keys==b,axis=1)
            use=good&(np.convolve((~np.isin(fold,b)).astype(int),np.ones(11,int),'same')==11)
            pred[k,test]=decode(mat,truth,use,m[test]+1,'count')
    assert (pred>=0).all()
    z=(pred==target[None,:,None]).mean(1)
    observed.append(z)
    # Same permuted labels for both conditions and blocks. Descriptive reference only.
    label=r.permuted(np.broadcast_to(target,(5000,len(target))),axis=1)
    null.append((pred[None,:,:,:]==label[:,None,:,None]).mean(2))
 with open(out/'null382.tsv','w')as f:
    wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow('block value observed shuffle_mean low high'.split())
    s=np.mean(observed,axis=0);v=np.mean(null,axis=0)
    for b,tag in enumerate(['active','replay']):
        for k,name in enumerate(['ordinary','gap','change']):
            w=s[b,k]if k<2 else s[b,1]-s[b,0]
            m=v[:,b,k]if k<2 else v[:,b,1]-v[:,b,0]
            wr.writerow([tag,name,*np.round([w,m.mean(),*np.quantile(m,[.025,.975])],6)])
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
