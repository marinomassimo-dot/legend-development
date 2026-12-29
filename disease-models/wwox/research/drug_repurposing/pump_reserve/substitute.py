"""Simulate substitution at fixed maximal activity and common absolute basal input."""
import gc
from resting import *
pairs=['a1b1','a1b2','a2b1','a2b2']
def run(t,s):
    p=design(s,8)
    z=np.full((256,2,2,2,4,11),np.nan)
    start=time.monotonic()
    fields='NaAbs KAbs nadir Na K NaSelf KSelf NaRest KRest Arest valid'.split()
    output=t/('swap_'+str(s)+'.npz')
    done=0
    if output.exists():
        d=np.load(output)
        assert np.array_equal(d['params'],p)
        z=d['z'];done=int(d['done'])
    for j in range(done,256):
        for m,l,a,k in itertools.product(range(2),range(2),range(2),range(4)):
            answer=simulate(p[j],1+2*l,3*a,m,trace=True,common=True,replace=pairs[k])
            if answer is None:continue
            val,path=answer
            n,q,b=path[0,:3]
            u=np.trapezoid(np.maximum(path[256:321,:2]-[n,q],0),dx=.125,axis=0)
            raw=np.asarray(val)
            z[j,m,l,a,k]=[value(raw,g) for g in ['NaLateAbs','KLateAbs','nadir','n10','k10']]+[*u,n,q,b,int(usable(raw))]
        if (j+1)%4==0:gc.collect()
        if (j+1)%16==0:
            tmp=output.with_suffix('.partial.npz')
            np.savez(tmp,z=z,params=p,done=j+1,cols=fields)
            tmp.replace(output)
            print(s,j+1,round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]))
