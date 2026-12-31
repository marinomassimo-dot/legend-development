"""Fixed classifier transferred to synthetic traces using measured marginal dwell arrays."""
from challenge import *
from observed import extract,cols
def train(folder,q):
    use=[np.load(folder/f'train_{m}_8192.npy')[:,:q]for m in labels]
    allx=np.vstack(use);sd=allx.std(0);mu=allx.mean(0)
    ref=[(x-mu)/sd for x in use];means=np.stack([x.mean(0) for x in ref])
    S=np.mean([np.atleast_2d(np.cov(x.T))for x in ref],0)
    inv=np.linalg.inv(S+.07*np.eye(q))
    weights=inv@means.T;bias=-.5*np.diag(means@weights)
    def pred(x):
        z=(x[:,:q]-mu)/sd@weights+bias
        u=np.exp(z-z.max(1,keepdims=True));return (u/u.sum(1,keepdims=True))[:,1]
    return pred,np.quantile(np.hstack([pred(x) for j,x in enumerate(use) if j!=1]),.95)
def generate_trace(rng,m,theta,pool,leak,initial,scale=1.,step=1,gain=1.,speed=1.):
    n=m*32; on,off=theta
    amp=np.exp(rng.uniform(np.log(4.5),np.log(11),size=(m,1))+.22*rng.standard_normal((m,32))).reshape(n,1)
    rise=np.exp(rng.uniform(np.log(3),np.log(21),size=(m,1))+.20*rng.standard_normal((m,32))).ravel()
    factors=np.ones(n);factors[::step]=scale
    amp*=gain;rise*=speed
    t=np.zeros((n,192));tau=rng.choice(leak,size=n)
    if initial=='steady':
        s=rng.random(n)<on.mean()/(on.mean()+off.mean()*factors)
        rem=rng.random(n)*np.where(s,rng.choice(on,size=n,p=on/on.sum()),rng.choice(off,size=n,p=off/off.sum())*factors)
        warm=20
    else:
        s=np.zeros(n,bool);rem=rng.choice(off,size=n)*factors;warm=0
    charge=s.astype(float)
    time=0
    for j in range(-warm,192):
        if j>=0:t[:,j]=charge;time+=s.sum()
        budget=np.full(n,3.)
        # Integrate exactly at transitions falling within this frame.
        while True:
            dur=np.minimum(budget,rem);charge=s+(charge-s.astype(float))*np.exp(-dur/np.where(s,rise,tau))
            rem-=dur;budget-=dur
            switch=rem<=0
            if switch.any():
                begin=switch&~s;end=switch&s
                if end.any():
                    tau[end]=rng.choice(leak,size=end.sum())
                    rem[end]=rng.choice(off,size=end.sum())*factors[end]
                if begin.any():rem[begin]=rng.choice(on,size=begin.sum())
                s^=switch
            if not np.any(budget>1e-8):break
    noise=pool[rng.integers(len(pool),size=(n,4))].reshape(n,-1)[:,:192]
    return describe(t*amp+noise,32),time/(192*n)
def main(d,p,N):
    pool=field(d);leaks=[10**x for name,x,f in data(p)]
    series={(label,period,mode):arr for label,mode,period,_,_,arr,_,_ in extract(p/'modes.xlsx')}
    models=[(name,*train(d/'known',k))for name,k in [('time',1),('opportunity',6),('trace',16)]]
    rows=[];basis=[]
    for i,(tag,initial,what) in enumerate(product(cols,['steady','fresh'],['pre','post','soft','short'])):
        arm='post' if what=='post' else 'pre'
        on,off=[series[tag,arm,mode]for mode in ('ON','OFF')]
        off=off*dict(pre=1,post=1,soft=.8,short=.6)[what]
        rng=np.random.default_rng(763552+i*111)
        xs=[];u=[]
        for j in range(0,N,64):
            x,t=generate_trace(rng,64,(on,off),pool,leaks[0],initial)
            xs.append(x);u.append(t)
        x=np.vstack(xs);assert len(x)==N
        basis.append([tag,initial,what,N,on.mean(),off.mean(),on.mean()/(on.mean()+off.mean()),np.mean(u),*x.mean(0)])
        for k,pred,cutoff in models:
            y=pred(x)
            rows.append([tag,initial,what,N,k,y.mean(),np.median(y),np.mean(y>=.5),cutoff,np.mean(y>=cutoff)])
        print(tag,initial,what,flush=True)
    write('switch_profiles','series start history ensembles on off stationary observed '+' '.join(features),basis)
    write('switch_screen','series start history ensembles method mean median calls cutoff calls95',rows)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]))
