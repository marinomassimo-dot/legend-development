"""Sensitivity of the nonlinear peak count to two equal positive additions.
No fitting, no physiological amplitude estimate. Work in scores by linearity, verify one against a raw addition.
"""
from waves import dt
from detect import *
from describe import read,summary
from collections import defaultdict
def challenge(meta,a,b):
    s,p,sd=estimate(a,b,10)
    # First onset 420–440 ms at 1 ms increments. Second can be 20 ms later.
    # ±1.6 ms near each onset for paired resolution, ±6 ms for signed net count.
    i=seg(420,420).start
    t=np.arange(-10,30+dt/2,dt)
    win=np.lib.stride_tricks.sliding_window_view(s,len(t),axis=-1)[:,:,i-50:i-50+101:5]
    assert win.shape==(len(a),4,21,len(t))
    x=win.reshape(-1,len(t))
    thresh=4*np.repeat(np.tile(sd,len(a)),21)[:,None]
    zero=[calls(w*x)>thresh for w in (1,-1)]
    for rise,decay in [(.55,10),(.25,5),(1.5,20)]:
        fulltime=np.arange(a.shape[-1])*dt-100
        for delay in [0,1,2,3,5,8,12,20]:
            z=pulse(fulltime-420,rise,decay)+pulse(fulltime-420-delay,rise,decay)
            v=score(z,10)[i-50:i+151]
            assert np.allclose(score(a[0,0]+12*z,10)[i-50:i+151],x[0]+12*v)
            zone=(t>=-6.01)&(t<=delay+6.01)
            near1=np.abs(t)<1.61;near2=np.abs(t-delay)<1.61;union=near1|near2
            def two(m):
                return m[:,near1].any(axis=1)&m[:,near2].any(axis=1)&(m[:,union].sum(axis=1)>=2)
            prior=two(zero[0]);emp=zero[0][:,union].sum(axis=1)
            for mag in (3,5,8,12,20,30):
                q=x+mag*v
                pos,neg=[calls(w*q)>thresh for w in (1,-1)]
                gain=two(pos)&~prior
                conservative=two(pos)&(pos[:,union].sum(axis=1)-emp>=2)
                assert np.all(~conservative|gain)
                delta=lambda y,r:y[:,zone].sum(axis=1)-r[:,zone].sum(axis=1)
                vals=[prior,gain,conservative,delta(pos,zero[0]),delta(neg,zero[1])]
                for k,route in enumerate(names[:4]):
                    vls=[a1.reshape(len(a),4,21)[:,k].mean() for a1 in vals]
                    yield dict(pair=meta['pair'],hold=meta['hold'],route=route,n=len(a),jobs=len(a)*21,rise=rise,decay=decay,delay=delay,amp=mag,**dict(zip(('prior','gain','strict','plus_net','minus_net'),np.round(vls,8))))
def run(out):
    data=[]
    for meta,a,b in recordings(False):
        if not meta['primary']:continue
        data.extend(challenge(meta,a,b))
        print(meta['pair'],meta['hold'],flush=True)
    dump(out/'twopulse.tsv',data)
    g=defaultdict(list)
    for r in data:
        if r['route']!='AX':continue
        for k in ('gain','strict','plus_net','minus_net'):
            g[r['hold'],r['rise'],r['delay'],r['amp'],k].append(r[k])
    dump(out/'two_summary.tsv',[dict(hold=h,rise=r,delay=d,amp=a,key=k,**summary(x))for (h,r,d,a,k),x in g.items()])
    one=defaultdict(list)
    for r in read(out/'full_recovery.tsv'):
        if r['primary']!='1':continue
        for k in ('already','new','lost'):
            one[tuple(r[v] for v in ('hold','route','window','template','rise','decay','width','mag'))+(k,)].append(int(r[k])/int(r['placements']))
    dump(out/'one_summary.tsv',[dict(hold=h,route=w,window=g,k=t,rise=r,decay=d,width=z,amp=a,key=k,**summary(x))for (h,w,g,t,r,d,z,a,k),x in one.items()])
if __name__=='__main__':run(Path(sys.argv[1]))
