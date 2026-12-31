"""Paired design stress test on new simulated ensembles, same frozen score."""
from empirical_trace import *
def local(d,p,N):
    pool=field(d);leak=[10**x for name,x,f in data(p)][0]
    series={(label,mode):arr for label,mode,period,_,_,arr,_,_ in extract(p/'modes.xlsx') if period=='pre'}
    pred,cut=train(d/'known',16)
    arms=dict(unchanged={},short=dict(scale=.6),subset=dict(scale=.6,step=4),brighter=dict(gain=1.35),faster=dict(speed=.6))
    scores={};starts=['steady','fresh']
    for i,(tag,start,what) in enumerate(product(cols,starts,arms)):
        rng=np.random.default_rng(763552+310000+i*137)
        theta=[series[tag,k]for k in ('ON','OFF')]
        a=np.concatenate([pred(generate_trace(rng,64,theta,pool,leak,start,**arms[what])[0])for j in range(0,N,64)])
        assert np.isfinite(a).all() and len(a)==N
        scores[tag,start,what]=a
        print(tag,start,what,flush=True)
    rows=[]
    for (tag,start,arm),a in scores.items():
        b=a[N//2:]
        limits={'fixed':cut}
        for t in cols:
            for s in starts:
                if t!=tag and s!=start:continue
                key='local' if t==tag and s==start else ('other_origin' if t==tag else t)
                limits[key]=np.quantile(scores[t,s,'unchanged'][:N//2],.95)
        for ref,c in limits.items():
            rows.append([tag,start,arm,ref,len(b),c,(b>=c).sum(),np.mean(b>=c)])
    write('calibration','series start condition reference heldout threshold detected fraction',rows)
if __name__=='__main__':local(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]))
