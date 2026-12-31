"""Upper envelopes for common restart rules. Kinetic changes are the same in both classes."""
from history_run import *
from paired_summary import save
import numpy as np
from scipy.optimize import linprog
from functools import lru_cache
series=('Baf','Con','Diph','SidK')
seeds=(977135,316904)
@lru_cache(maxsize=85)
def load(k,seed):
    path=verify(work,k,trials,seed)
    data=np.loadtxt(path,dtype=str).reshape(4,14,2,8,30)
    assert np.all(data[:,0,0,0,0]==series)
    assert np.all(data[0,:,0,0,1].astype(int)==np.arange(14))
    assert np.all(data[0,0,:,0,2].astype(int)==[0,1])
    assert np.all(data[0,0,0,:,3].astype(int)==np.arange(8))
    req,fu=(data[...,j].astype(float) for j in (4,5))
    v=data[...,6:].astype(float).reshape(4,14,2,8,2,2,3,2)
    assert np.allclose(v.sum(3)[:,:,0],v.sum(3)[:,:,1],atol=2e-9)
    assert np.allclose(fu.sum(3)[:,:,0],fu.sum(3)[:,:,1],atol=1e-9)
    assert np.allclose(v[:,:,:,7,0],v[:,:,:,7,1])
    assert np.allclose(req[:,:8],1)
    assert np.allclose(req[:,9],1)
    assert np.allclose(req[:,12],1)
    assert (fu[:,:8].sum(3)<=1+1e-8).all()and(v[:,:12]>=-1e-10).all()
    assert np.all(v[:,:12]<=fu[:,:12,...,None,None,None,None]+1e-9)
    return v,fu
@lru_cache(maxsize=730)
def design(k,seed,h,c,z,source=load):
    v,fu=source(k,seed)
    # Series, windows, actions, coefficients [7 probabilities of ON, intercept].
    t=v[:,:,h,:,:,c,:,z]
    lin=np.concatenate([t[:,:,:7,1]-t[:,:,:7,0],t[:,:,:,0].sum(2,keepdims=True)],2).swapaxes(2,3)
    floor=lin[:,:8,0]
    change=lin[:,:,1:]-lin[:,:,:1]
    drive=change[:,[6,7,9,12,13]] if c==0 else change[:,[0,1,2,3,4,5,6,7,8,9,12,13]].copy()
    if c==1:drive[:,8]/=k[3]
    return floor,drive.reshape(4,-1,8),fu[:,:8,h].sum(2)
def matrix(k,e,seed,h,z,ind,source=load):
    floor,I,u=design(k,seed,h,0,z,source)
    floorE,E,w=design(e,seed,h,1,z,source)
    terms=[]
    for a,c,lower,req in [(floor,0,.1,False),(floorE,1,.1,False),(I,0,0,True),(-E,1,-.005,False)]:
        row=np.zeros(a.shape[:2]+(9+ind*7,))
        j=7*c*ind
        row[:,:,j:j+7]=-a[:,:,:7];row[:,:,-2]=int(req);row[:,:,-1]=a[:,:,7]-lower
        terms.append(row)
    return np.concatenate(terms,axis=1),min(u.min(),w.min())
def score(A,p):
    d=A[:,:,-1]-A[:,:,:-2]@p
    return d[:,:16].min()+.10,d[:,16:26].min(),.005-d[:,26:].min()
def solve(A):
    a=A.reshape(-1,A.shape[-1]);n=a.shape[-1]-2
    z=linprog([0]*n+[-1],A_ub=a[:,:-1],b_ub=a[:,-1],bounds=[(0,1)]*n+[(-1,1)],method='highs',options={'threads':1,'primal_feasibility_tolerance':1e-9})
    if z.status==2:return
    assert z.success,z.message
    p=z.x[:-1];floor,im,em=score(A,p)
    assert floor>=.1-1e-7 and em<=.005+1e-7 and abs(im+z.fun)<1e-7
    return p
def run():
    out=[];omit=[];shapes=[]
    sets=list(settings())
    for i,k in enumerate(sets):
        for seed in seeds:
            v,fu=source(k,seed)
            for w in [0,6,7,9]:
                u=fu[:,w,0,:].sum(1)
                old=fu[:,w,0,:7].sum(1)
                shapes.append(dict(id=i,seed=seed,lag=k[4],block=k[5],pool=k[0],gap=k[2],bg=k[3],bin=w,floor=u.min(),mean=u.mean(),reused=old.mean(),noHistory=fu[:,w,0,6].mean()))
        for j,e in enumerate(sets):
            if k[3:]!=e[3:]:continue
            for z,h,ind in itertools.product((0,1),repeat=3):
                a,work0=matrix(k,e,seeds[0],h,z,ind);b,work1=matrix(k,e,seeds[1],h,z,ind)
                keys=dict(lag=k[4],block=k[5],bg=k[3],i=i,e=j,matched=int(i==j),clock=z,oracle=h,split=ind)
                r=dict(**keys,work=work0,replayWork=work1,possible=0,fit=0,passReplay=0)
                for key in ['iMin','eMax','baseline','policy','iNew','eNew','baselineNew','swapI','swapE','swapBase']:r[key]=None
                out.append(r)
                p=solve(a) if work0>=.98 else None
                if p is not None:
                    r['possible']=1
                    m,x,y=score(a,p);n,g,t=score(b,p)
                    rev,_=matrix(e,k,seeds[1],h,z,ind)
                    sr,si,se=score(rev,p)
                    r.update(iMin=x,eMax=y,baseline=m,policy=','.join(f'{v:.10g}'for v in p),iNew=g,eNew=t,baselineNew=n,swapI=si,swapE=se,swapBase=sr,fit=int(x>=.02),passReplay=int(x>=.02 and n>=.1 and g>=.02 and t<=.005 and work1>=.98))
                if not ind and not h:
                    for m,name in enumerate(series):
                        # Exclude the omitted series even from the opportunity test.
                        w0=min(np.delete(design(key,seeds[0],0,c,z)[2],m,0).min()for key,c in [(k,0),(e,1)])
                        w1=min(design(key,seeds[1],0,c,z)[2][m].min()for key,c in [(k,0),(e,1)])
                        u=solve(np.delete(a,m,0)) if w0>=.98 else None
                        y=dict(**keys,dropped=name,trainWork=w0,testWork=w1,fitI=None,testI=None,testE=None,testBase=None,hit=0)
                        if u is not None:
                            lo,im,em=score(b[m:m+1],u)
                            gain=score(np.delete(a,m,0),u)[1]
                            y.update(fitI=gain,testI=im,testE=em,testBase=lo,hit=int(gain>=.02 and im>=.02 and em<=.005 and lo>=.1 and w1>=.98))
                        omit.append(y)
    save('policies.tsv',out);save('policy_omit.tsv',omit);save('policy_work.tsv',shapes)
if __name__=='__main__':
    work=Path(sys.argv[1]);trials=int(sys.argv[2]);run()
