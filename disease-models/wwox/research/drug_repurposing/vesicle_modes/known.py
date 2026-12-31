"""Known clock challenge on a single-field observation grid. Only synthetic kinetic paths."""
from recross import *
from leak import data
from itertools import product
arms={'ref':{},'OFF':dict(off=42),'ON':dict(on=200),'rise':dict(rise_scale=.5),'height':dict(boost=1.35),'decay':dict(dist=1),'dual':dict(copies=2),'deactivate':dict(on=66),'mixed':dict(on=66,dist=1),'masked':dict(off=42,on=66,dist=1),'dim':dict(boost=.75),'lowerLeak':dict(leak_scale=1.8)}
def field(d):
    a=get(d);z=norm(a,'local')[pick(a)['pre_main'],44:97]
    return z[(nd.uniform_filter1d(z,5,axis=1).max(1)<3)&(nd.uniform_filter1d(z,5,axis=1).min(1)>-3)]
def generate(rng,n,pool,leaks,amp,rise,off=70,on=125,dist=0,copies=1,rise_scale=1.,leak_scale=1.,boost=1.):
    # 0.5 s grid. Age at observation starts after a short lead-in, no fitting to whichever arm won.
    d=0.5;t=192;warm=120;tot=6*t+warm
    u=rng.random((tot,copies,n))
    active=rng.random((copies,n))<on/(on+off)
    up=-np.expm1(-d/off);down=-np.expm1(-d/on)
    p=active.any(0);g=p.astype(float)
    tau=rng.choice(leaks[dist],size=n)*leak_scale
    rate=np.exp(-d/tau)
    loc=np.full(n,-1);done=np.zeros(n,bool);returned=np.zeros(n,bool);restarted=np.zeros(n,int)
    signal=np.zeros((n,t));dwell=np.zeros(n,int)
    for k in range(tot):
        active=u[k]<np.where(active,1-down,up)
        q=active.any(0)
        away=p&~q
        if away.any():
            rate[away]=np.exp(-d/(leak_scale*rng.choice(leaks[dist],size=away.sum())))
        g=np.where(q,1-(1-g)*np.exp(-d/(rise*rise_scale)),g*rate)
        if k>=warm:
            h=k-warm
            if h%6==0:signal[:,h//6]=g
            first=away&(loc<0)&(h<6*t-120)
            loc[first]=h
            back=q&~p
            returned|=back&(loc>=0)&((h-loc)<=120)
            restarted+=back;dwell+=q
        p=q
    # Draw four intact 53-frame baseline segments with replacement per site.
    noise=pool[rng.integers(len(pool),size=(n,4))].reshape(n,-1)[:,:t]
    return signal*amp*boost+noise,loc>=0,returned,dwell/(6*t),restarted
def stats(v):
    x,good,hit,active,cnt=v;n=len(x)
    s=nd.uniform_filter1d(x,5,axis=1)
    result=[]
    for h in [3,4,5]:
        y=cross(s,h);a,b=resolve(y,20)
        result.append([n,good.sum(),hit.sum(),active.sum(),cnt.sum(),(y[0]>0).sum(),(y[0]>1).sum(),a.sum(),b.sum(),(a&hit).sum(),(b&hit).sum(),(b&~hit).sum()])
    return np.array(result)
def experiment(d,p,n):
    pool=field(d);leaks=[10**x for name,x,f in data(p)]
    out=[];cal=[]
    for i,(amp,rise,arm) in enumerate(product([4.5,6.5,10,14],[3,9,21],arms)):
        rng=np.random.default_rng(815357+37*i)
        total=[]
        for k in range(0,n,512):
            v=generate(rng,min(512,n-k),pool,leaks,amp,rise,**arms[arm])
            total.append(stats(v))
        sums=np.array(total).sum(0)
        for h,row in zip([3,4,5],sums):
            N,G,B,A,R,H,L,K,J,U,V,W=row
            out.append([amp,rise,arm,h,*row[:3],B/G,A/N,R/N,H/N,L/N,K,J,J/K if K else None,U/K if K else None,V/J if J else None,W])
        print(i,amp,rise,arm,flush=True)
    write('known','peak rise_s mode threshold n true_eligible true_return true_frac active transitions high repeats eligible back apparent actual_in_eligible common_positive unmatched_positive',out)
    y=load('known.tsv','peak rise_s mode threshold')
    for h in ['3','4','5']:
        for arm in arms:
            dif=[]
            for (e,t,k,r),v in y.items():
                if r!=h or k!=arm:continue
                q=y[e,t,'ref',r]
                if v['apparent']=='NA' or q['apparent']=='NA':continue
                dif.append([float(v[f])-float(q[f])for f in ['true_frac','active','high','repeats','apparent']])
            z=np.array(dif)
            cal.append([h,arm,len(z),*np.median(z,0),z[:,-1].min(),z[:,-1].max(),(z[:,-1]>.05).sum(),(z[:,-1]<-.05).sum()])
    write('known_summary','threshold mode cells_of_grid true_delta active_delta high_delta repeated_delta apparent_delta min max rise05 drop05',cal)
if __name__=='__main__':experiment(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]))
