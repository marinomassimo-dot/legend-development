"""Common capacity test. Native restoration references the original mixture at identical input."""
from substitute import *

def compare(t,nblocks=8,out=P):
    bundle=[];native=[];params=[]
    for s in range(nblocks):
        x=np.load(t/f'swap_{s}.npz')
        y=np.load(t/f'dyn0_{s}.npz')
        assert int(x['done'])==256 and list(y['cols'])==outputs
        assert np.array_equal(x['params'],y['params'][:256])
        assert list(x['cols'])=='NaAbs KAbs nadir Na K NaSelf KSelf NaRest KRest Arest valid'.split()
        bundle.append(x['z']);native.append(y['z'][:256]);params.append(x['params'])
    z,r,p=map(np.concatenate,(bundle,native,params))
    assert np.all((z[...,-1]==1)|(z[...,-1]==0)|np.isnan(z).all(axis=-1))
    effort=1.+p[:,5]*(1.-p[:,7])/(1.-p[:,5])
    print('restored alpha1 fold vs initial, q10,q50,q90',np.quantile(effort,[.1,.5,.9]))
    rows=[];comp=[];test=[]
    for m,b,a in itertools.product(range(2),repeat=3):
        q=z[:,m,b,a]
        ref=r[:,m,2*b,3*a]
        vs=q[...,-1]==1
        passed=usable(ref)&vs.all(axis=1)
        n,k,e,x,y=(value(ref,key) for key in ['NaLateAbs','KLateAbs','nadir','n10','k10'])
        prefix=[['Na','K'][m],['normal','low'][b],['base','pair'][a]]
        for kind,num,den in [('absolute',q[:,:,:2],np.c_[n,k]),('absoluteMatched',q[:,:,:2],np.c_[n,k]),('positive',q[:,:,3:5],np.c_[x,y]),
                             ('own',q[:,:,5:7],np.c_[x,y]),('signed',2*q[:,:,3:5]-q[:,:,:2],np.c_[2*x-n,2*y-k])]:
            keep=passed&(np.c_[n,k]>=.1).all(axis=1)
            if kind not in ['absolute','signed']:keep&=(np.c_[x,y]>=.1).all(axis=1)
            u=num[keep];v=den[keep];aa=q[keep,:,2]-e[keep,None]
            assert len(u)>0 and np.isfinite(u).all()
            r1=u-v[:,None,:]
            ratios=np.divide(r1,v[:,None,:],out=np.full_like(r1,np.nan),where=v[:,None,:]>=.1)
            for i,name in enumerate(pairs):
                extra=[]
                if kind!='signed':
                    for c in [.05,.1,.2]:
                        extra.append(((ratios[:,i,:]<=c).all(axis=1)&(aa[:,i]>=-.05)).sum())
                else:extra=['NA']*3
                rows.append(prefix+[kind,name,len(q),vs[:,i].sum(),passed.sum(),keep.sum(),*np.median(r1[:,i],axis=0),
                                    *(['NA']*2 if kind=='signed' else np.median(ratios[:,i],axis=0)),
                                    np.median(aa[:,i]),*extra])
            for i,j in [(0,3),(0,2),(1,3),(1,0),(3,2)]:
                delta=u[:,i]-u[:,j]
                idx=np.arange(len(q))[keep]//256
                d=np.asarray([np.median(delta[idx==s],axis=0) for s in range(nblocks)])
                comp.append(prefix+[kind,pairs[i],pairs[j],len(u),*np.median(delta,axis=0),*(delta<0).sum(axis=0),
                                    *((d<0).sum(axis=0)),np.median(aa[:,i]-aa[:,j])])
        for i,name in enumerate(pairs):
            k1=passed&(n>=.1)&(k>=.1)&(x>=.1)&(y>=.1)
            def hits(left,right):
                return (left<=1.1*right).all(axis=1)&(q[:,i,2]>=e-.05)
            common=hits(q[:,i,:2],np.c_[n,k])
            own=hits(q[:,i,5:7],np.c_[x,y])
            test.append(prefix+[name,k1.sum(),(k1&common).sum(),(k1&own).sum(),(k1&~common&own).sum(),
                                (k1&common&~own).sum(),*np.median(q[k1,i,7:10]-np.c_[p[k1,0],np.full(k1.sum(),3.),p[k1,1]],axis=0)])
    save(out,'swap','mode supply gain metric pair designs valid_arm valid_joint n deltaNa deltaK fracNa fracK deltaATP pass05 pass10 pass20',rows)
    save(out,'swap_diff','mode supply gain metric first second n deltaNa deltaK nLowerNa nLowerK blocksLowerNa blocksLowerK deltaATP',comp)
    save(out,'swap_rest','mode supply gain pair n absolute own onlyOwn onlyAbs NaRestShift KRestShift ARestShift',test)
if __name__=='__main__':compare(Path(sys.argv[1]))
