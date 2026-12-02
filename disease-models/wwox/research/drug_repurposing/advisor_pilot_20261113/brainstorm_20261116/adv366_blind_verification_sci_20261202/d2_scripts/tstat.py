import json,sys,math
import numpy as np
q=json.load(open(sys.argv[1]))
up=set(q['S1']['up']); dn=set(q['S1']['down'])
print('S1 up',len(q['S1']['up']),'unique',len(up),'down',len(q['S1']['down']),'unique',len(dn),'overlap',len(up&dn))
def midrank_pct(vals):
    v=np.array(vals,float); n=len(v)
    order=np.argsort(v,kind='mergesort'); sv=v[order]
    ranks=np.empty(n); i=0
    while i<n:
        j=i
        while j+1<n and sv[j+1]==sv[i]: j+=1
        ranks[order[i:j+1]]=(i+j)/2+1; i=j+1
    return ranks/n
def T(d,drop_zero):
    items=[(g,v) for g,v in d.items() if isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) and (not drop_zero or v!=0)]
    g=[x[0] for x in items]; p=midrank_pct([x[1] for x in items]); m=dict(zip(g,p))
    u=[m[x] for x in up if x in m]; w=[m[x] for x in dn if x in m]
    return len(items),len(u),len(w),float(np.mean(u)-np.mean(w))
for name in sys.argv[2:]:
    d=json.load(open(f'data/{name}.json'))
    nonnum=sum(1 for v in d.values() if not isinstance(v,(int,float)))
    zeros=sum(1 for v in d.values() if isinstance(v,(int,float)) and v==0)
    a=T(d,True); b=T(d,False)
    print(f'{name}: entries {len(d)} nonnumeric {nonnum} zeros {zeros} | primary |U|={a[0]} up_in_U={a[1]} down_in_U={a[2]} T={a[3]:+.4f} | full-list N={b[0]} up={b[1]} down={b[2]} T={b[3]:+.4f}')
