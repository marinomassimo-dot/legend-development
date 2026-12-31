"""Use previously acquired Allen recordings, exclude pilot and every shared slice."""
from clean import *
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"inhibitory_window_20261231"))
from holding import observations,vc_match
from current import choose
def arrays():
    folder=Path(os.environ['SYNDB'])
    ids=choose(folder)
    ex={r['ext_id'] for j,r in selected()};sl={r['slice_id'] for j,r in selected()}
    meta,rows=observations(folder,1,100)
    for i,(r,qa,qb) in ids.items():
        if i==0:continue
        obs=[a for a in rows if a[0]['idx']==i]
        omit=r['ext_id']in ex or r['slice_id']in sl
        yield i,r,omit,obs
def both(rows,rule):
    y=defaultdict(list)
    for _,_,t,connected,other in vc_match(rows,'pv' if rule=='pv'else 'all',blank=rule=='blank'):
        y[t].append((connected,*other))
    return y
def estimates(group):
    # All driver windows for this preparation at this potential define one robust background.
    d=[a for g in group for a in g]
    a,b=[np.array([r[i] for r in d],dtype=float) for i in [1,2]]
    s,p=score(a),score(b)
    sd=noise(s)
    r=evaluate(s,p,sd)
    t={}
    for sign,pol in [(1,'pos'),(-1,'neg')]:
        for w,z in windows(calls(sign*s),calls(sign*p)).items():
            val=(z>4*sd).sum(axis=-1)
            t[pol,w]=np.minimum(val,1) if w in ('first','last','recover')else val
        for w in ['gap','far']:t[pol,w+'_adj']=t[pol,w]-t[pol,'base']
    for mode,tab in [('raw',t),('sub',r)]:
        for (pol,w),u in tab.items():
            first=[];ctrl=[];off=0
            for sweep in group:
                first.append(u[off]);ctrl.append(u[off+1:off+len(sweep)].mean())
                off+=len(sweep)
            assert off==len(u)
            yield dict(mode=mode,sign=pol,window=w,sigma=round(sd,6),ref=round(np.mean(first),7),comparator=round(np.mean(ctrl),7),diff=round(np.mean(np.subtract(first,ctrl)),7))
def run(out):
    flow=[];data=[];g=defaultdict(list)
    for i,r,omit,obs in arrays():
        for key in ('all','pv','blank'):
            arms=both(obs,key)
            n,m=len(arms[-55]),len(arms[-70])
            keep=int(min(n,m)>=3 and not omit)
            info=dict(draw=i,pair=r['pair_id'],shared=int(omit),rule=key,n55=n,n70=m,retain=keep)
            flow.append(info)
            if not keep:continue
            for hold,group in arms.items():
                for x in estimates(group):
                    data.append(dict(**info,hold=hold,**x))
                    for f in ('ref','comparator','diff'):
                        g[key,hold,x['mode'],x['sign'],x['window'],f].append(x[f])
    dump(out/'other_flow.tsv',flow);dump(out/'other.tsv',data)
    dump(out/'other_summary.tsv',[dict(rule=k,hold=h,mode=m,sign=s,window=w,quantity=t,**summary(x))for (k,h,m,s,w,t),x in g.items()])
if __name__=='__main__':run(Path(sys.argv[1]))
