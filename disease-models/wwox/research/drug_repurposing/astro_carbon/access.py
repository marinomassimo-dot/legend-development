"""Minimum optional entry relative to original ceiling in the matched continuous draw."""
from pathlib import Path
import sys,time
import numpy as np
from scipy.optimize import linprog
from continuum import settings, params, centers, save, periods

positions={'C7':1,'C8':3,'alanine':5,'malate':6,'citrate':7,'AKG':8}
def requirement(s,fuel):
    c,w,glucose,stock,quiet=s
    cost,U,upper,A,y,b,k=periods(c,fuel,.15-quiet,.05,True,False)
    b[-4:-1]=[(0,0)]*3
    b[-1]=(0,1)
    caps=np.zeros((4,len(b)))
    for i in range(4):
        offset=i*len(k)
        if i%2:b[offset+k.index('export')]=(.25+quiet,)*2
        else:b[offset+k.index('work')]=(w,None)
        b[offset+k.index('glucose')]=(0,glucose)
        a=offset+k.index('entry')
        caps[i,a]=1
        caps[i,-1]=-b[a][1]
        if i<3:
            for j in range(3):
                a=i*3+4*len(k)+j
                b[a]=(0,b[a][1]*stock)
    U=np.concatenate([U[:4],caps])
    upper=upper[:4]+[0]*4
    q=linprog(-cost,U,upper,A,y,b,method='highs-ipm')
    if q.status not in (0,2):
        q=linprog(-cost,U,upper,A,y,b,method='highs-ds')
    if q.status==2:return np.inf
    if not q.success:raise RuntimeError(q.message)
    assert np.max(abs(A@q.x-y))<2e-6 and np.max(U@q.x-upper)<2e-6
    m=dict(zip(k,q.x[:4*len(k)].reshape((4,len(k))).sum(axis=0)))
    incoming=m['entry'] if fuel in ('AKG','citrate','malate') else 0
    assert abs(m['pc']+m['pcc_mut']+incoming-m['malic']-.4)<2e-6
    return max(0.,q.fun)

def collect(cache,tag,reference):
    allchunks=[]
    for i in range(8):
        original=np.load(reference/f'{tag}_{i}.npy',allow_pickle=False)
        out=cache/f'{tag}_{i}.npy'
        if not out.exists():
            a=np.array([[requirement(params(x,tag),f) for f in positions] for x in settings[i*512:(i+1)*512]])
            np.save(out,a,allow_pickle=False)
        a=np.load(out,allow_pickle=False)
        assert np.array_equal(np.isfinite(a),original[:,list(positions.values())])
        assert np.array_equal(a[:,:2]<=.25+1e-7,original[:,[2,4]])
        assert np.array_equal((a<=1e-7).all(axis=1),original[:,0])
        allchunks.append(a)
        print(tag,i,round(time.monotonic()-start),flush=True)
    return np.concatenate(allchunks)
def tabulate(tag,a):
    h=a[:,0]
    for j,f in enumerate(list(positions)[1:],1):
        m=a[:,j]
        active=np.isfinite(m)&np.isfinite(h)&(h>1e-7)
        for share in [1.,.75,.50,.25,.10]:
            for x,y in ([(1.,1.)] if share==1. else [(1.,share),(share,1.),(share,share)]):
                p=h<=x+1e-7
                q=m<=y+1e-7
                yield [tag,f,x,y,len(h),sum(p&~q),sum(q&~p),sum(p&q),sum(~(p|q)),
                       sum(active),sum(active&(h<m-1e-6)),sum(active&(m<h-1e-6)),
                       sum(abs(m[active]-h[active])<=1e-6)]
if __name__=='__main__':
    cache,reference=map(Path,sys.argv[1:])
    cache.mkdir(exist_ok=True)
    rows=[]
    start=time.monotonic()
    for tag in centers:
        rows.extend(tabulate(tag,collect(cache,tag,reference)))
        save('access','setting other C7_access other_access total C7_only other_only both neither joint_active C7_lower other_lower equal',rows)
