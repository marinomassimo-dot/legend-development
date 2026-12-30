"""Finite-sample within-stratum contrast. Compare intact and cross-cell pairs under identical marginal distributions."""
from guide_support import data,prepare,metadata,panel,tab,np,sys,Path
from mosaic_contrast import bands
def estimate(z,mode):
    if mode=='rank':
        y=z[:,None,:]-z[None,:,:]
        z=((y>0)+0.5*(y==0)).mean(1)
    n=len(z)
    assert n>=2
    joint=np.prod(z,axis=1).mean()
    cross=(z.sum(0).prod()-joint*n)/(n*(n-1))
    if n<12:
        a=z[:,0,None]*z[None,:,1]
        assert np.isclose(cross,a[~np.eye(n,dtype=bool)].mean())
    return np.array([joint,cross,joint-cross])
def main(d,out):
    prepare(d)
    args=data(d)
    g,labels,cat,lit,u,tx,regs=args
    check,ng,gu=metadata(d)
    assert np.array_equal(check,g)
    ix=[panel.index(k) for k in ('Slc38a1','Slc38a2')]
    rows=[]
    for extra in [1,5]:
        pools={}
        for reg in ['CTX_PV','CTX_Glut']:
            sel=regs[reg]&np.isin(g,[2,3,labels.index('Wwox')])&(ng==1)
            sub=np.flatnonzero(sel)
            cut=np.quantile(gu[sel&(g<=3)],np.arange(1,extra)/extra)
            _,code=np.unique(np.column_stack([cat[sel],bands(u[sel],5),np.searchsorted(cut,gu[sel])]),axis=0,return_inverse=True)
            a=g[sel].copy()
            a[a>3]=1
            by=np.bincount(3*code+a-1,minlength=3*(code.max()+1)).reshape(-1,3)
            batch={}
            order=code.argsort()
            edge=np.r_[0,np.cumsum(by.sum(1))]
            for i in np.flatnonzero(by.min(1)>0):
                j=order[edge[i]:edge[i+1]]
                which=cat[sub[j[0]],0]
                batch.setdefault(which,[]).append([sub[j[a[j]==arm]] for arm in [1,2,3]])
            pools[reg]=batch
        paired=sorted(set.intersection(*(set(b) for b in pools.values())))
        for reg,batch in pools.items():
            support={}
            for k in paired:
                b=[s for s in batch[k] if min(map(len,s))>=2]
                if b:support[k]=b
            if not support:continue
            l=np.array([lit[b[0][0][0]] for b in support.values()])
            sizes=np.array([[len(x) for x in s] for b in support.values() for s in b])
            n=sizes.min(1).sum()
            for unit in ('cpm','count'):
                for mode in ('strict','split','rank'):
                    for ref in [1,2]:
                        def block(s):
                            def pair(z):
                                y=tx[z][:,ix].astype(float)*[1,-1]
                                return y/u[z,None] if unit=='cpm' else y
                            med=np.median(pair(s[ref]),axis=0)
                            def score(h):
                                y=pair(s[h])
                                return estimate(y if mode=='rank' else (y>med)+(.5 if mode=='split' else 0.)*(y==med),mode)
                            return [score(0),score(3-ref)]
                        v=np.stack([np.average([block(s) for s in b],weights=[min(map(len,s)) for s in b],axis=0) for b in support.values()])
                        diff=v[:,0,2]-v[:,1,2]
                        omit=[diff[l!=x].mean() for x in np.unique(l)] if len(set(l))>=2 else [np.nan]
                        rows.append([reg,extra,unit,mode,'N' if ref==1 else 'S',len(l),len(set(l)),n,len(sizes),*sizes.sum(0),*v.mean(0).flatten(),diff.mean(),min(omit),max(omit)])
    tab(out/'decouple.tsv','class guide_bins units method reference mice litters weight strata nW nN nS W_joint W_cross W_gap comparator_joint comparator_cross comparator_gap diff omitMin omitMax',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
