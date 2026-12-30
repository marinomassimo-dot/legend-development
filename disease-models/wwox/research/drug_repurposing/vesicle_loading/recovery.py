"""Censored transfer across measured delays. External wild-type benchmark only."""
from common import *
import sys,itertools,time
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'inhibition_return'))
import gaps
def samples(src,minimum=3,paired=False):
    x,info=gaps.subset(src)
    g=gaps.panels(x,info)
    slope=g['slope'];peak=g['peak']
    valid=(x[:,:,12]==1).all(1)&np.isfinite(peak).all(1)&np.isfinite(slope).all(1)
    stable=valid&(abs(slope[:,8]/slope[:,0]-1)<=.05)&(abs(peak[:,8]-peak[:,0])<=2)
    p=info[:,0].astype(int);t=info[:,10].astype(int)
    signals=np.array([g['response'],g['fit'],g['response']-g['noise']])
    for circuit in ['PV-ex','PV-in']:
     for short in [True,False]:
        schedule=[125,250,500,1000,4000] if short else [250,500,1000,2000,4000]
        keep=stable&(info[:,7]==circuit)
        batch=defaultdict(list);times=[];cnt=0
        for k in np.unique(p[keep]):
            ix=[np.where(keep&(p==k)&(t==u))[0] for u in schedule]
            if min(map(len,ix))<minimum:continue
            cnt+=sum(map(len,ix))
            times.append([np.median(x[b,8,9]-x[b,7,9]) for b in ix])
            batch[int(info[ix[0][0],3])].append(np.stack([signals[:,b,:].mean(1) for b in ix],axis=1))
        dt=np.median(times,axis=0)
        assert np.allclose(dt,np.array(schedule)*.001,atol=.006)
        a=np.array([np.mean(v,0) for v in batch.values()])
        key=[circuit,schedule[0],len(a),len(times),cnt]
        if paired:yield key,dt,np.vstack(list(batch.values())),np.repeat(np.arange(len(a)),list(map(len,batch.values())))
        else:yield key,dt,a

def curves(dt,tau,p):
    a=np.ones_like(tau)
    r=[]
    for gap in [0]+[.02]*7:
        a=1-(1-a)*np.exp(-gap/tau)
        r.append(a);a=a*(1-p)
    for delay in dt:
        b=1-(1-a)*np.exp(-delay/tau)
        for k in range(4):
            r.append(b)
            b=1-(1-b*(1-p))*np.exp(-.02/tau)
    return np.array(r).T

def grids(dt):
    q=np.array([.01,.025,.05,.075,.1,.15,.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75,.8,.85,.9,.95,1.])
    def grid(t):
        k=np.array(list(itertools.product(t,q)))
        C=curves(dt,k[:,0],k[:,1])
        return k,C
    slow,S=grid([40,55,80,120,225])
    fast,F=grid([.01,.02,.04,.06,.08,.10,.125,.15,.2,.25,.3,.4,.5,.65,.8,1,1.3,1.6,2,2.4,3,3.5,4,5,6,8,10,12,16,20,25,30])
    yield 'slow',S,np.c_[np.zeros_like(slow),slow,np.ones(len(slow))]
    yield 'fast',F,np.c_[fast,np.zeros_like(fast),np.zeros(len(fast))]
    # A two-speed mixture allows imbalanced first-train expenditure.
    for h in np.arange(1,20)/20:
        X=((1-h)*F[:,None,:]+h*S[None,:,:]).reshape(-1,S.shape[1])
        z=np.c_[np.repeat(fast,len(slow),axis=0),np.tile(slow,(len(fast),1)),np.full(len(X),h)]
        yield 'blend',X,z

def target(z):
    return np.concatenate([z[...,[0,4],:8].mean(-2),z[...,0,8:],z[...,4,8:]],axis=-1),z[...,1:4,8:].reshape(*z.shape[:-2],12)
def blocks(v,rep,seed):
    n=len(v)
    y=[v.mean(0)[None,...],(v.sum(0)-v)/(n-1)]
    if rep:
        W=np.random.default_rng(seed).multinomial(n,[1/n]*n,size=rep)/n
        y.append((W @ v.reshape(n,-1)).reshape(rep,*v.shape[1:]))
    return np.vstack(y)
def fit(z,dt):
    train,test=target(z)
    result={};cols=np.r_[0:12,24:28];hold=np.arange(12,24)
    for model,X,params in grids(dt):
        # Nonnegative scalar fit by projection. Select with training data only.
        norm=np.linalg.norm(X[:,cols],axis=1)
        M=np.ascontiguousarray(X[:,cols]/norm[:,None])
        j=[];dot=[]
        for start in range(0,len(train),48):
            s=train[start:start+48]@M.T
            w=np.argmax(s,axis=1)
            j.extend(w);dot.extend(s[np.arange(len(s)),w])
        j=np.array(j);dot=np.maximum(0,dot)
        amp=dot/norm[j]
        Y=X[j]*amp[:,None]
        pred=Y[:,hold]
        rmse=lambda a:np.sqrt(np.mean(a*a,axis=1))
        vals=np.c_[dot,params[j],amp,rmse(Y[:,cols]-train),rmse(pred-test),rmse((pred-test)[:,::4]),pred,test]
        if model not in result:result[model]=vals
        else:
            improve=vals[:,0]>result[model][:,0]
            result[model][improve]=vals[improve]
    return result
def run(src,path,rep):
    start=time.monotonic()
    path=path/('rate_'+str(rep));path.mkdir(exist_ok=True)
    for j,(info,dt,v) in enumerate(samples(src)):
        fn=path/(str(j)+'.tsv')
        if fn.exists():continue
        obs=blocks(v,rep,232300+j)
        res=fit(obs.reshape(-1,5,12),dt)
        rows=[]
        for model,x in res.items():
            for n,row in enumerate(x):
                rows.append([*info,model,['response','fit','corrected'][n%3],n//3,*dt,*row[1:]])
        save(fn,'circuit shortest prefixes pairs sweeps model metric draw d0 d1 d2 d3 d4 tau_fast p_fast tau_slow p_slow slow_share scale train test return1 '+' '.join(key+str(l) for key in ('pred','obs') for l in range(12)),rows)
        print(j,info,len(rows),round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]))
