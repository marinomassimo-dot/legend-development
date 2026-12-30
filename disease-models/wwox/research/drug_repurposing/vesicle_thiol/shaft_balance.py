"""Litter-cluster sensitivity for E/I ratios. Identical mice on each side before resampling."""
from perturb import *
from math import factorial
from itertools import combinations_with_replacement
from functools import lru_cache

@lru_cache(None)
def law(n):
    rows=np.array([np.bincount(y,minlength=n)for y in combinations_with_replacement(range(n),n)])
    freq=np.array([factorial(n)//int(np.prod([factorial(int(v))for v in y])) for y in rows])
    assert int(freq.sum())==n**n
    return rows,freq

def limits(x,freq):
    good=np.isfinite(x)
    w=freq[good];y=x[good];ix=np.argsort(y)
    if not len(w):return [None]*4
    q=y[ix][np.searchsorted(np.cumsum(w[ix]),[.025*w.sum(),.975*w.sum()])]
    return [w.sum()/freq.sum(),*q,w[y<1].sum()/w.sum()]

def run(cache):
    p=Perturb(cache)
    idx=[p.genes.index(g)for g in ('Atp6v1f','Atp6v1d','Gss','Wwox','Syp')]
    out=[];units=[]
    @lru_cache(None)
    def profiles(g,bins,minimum):
        rows,_=p.weighted(g,bins,include=lambda w,ix:min(len(ix[1]),len(ix[2]))>=minimum)
        if not rows:return {}
        m,l,w,y=pack(rows)
        return {key:(a,n,z[:,idx])for key,a,n,z in zip(m,l,w,y)}
    for bins,minimum in [(5,1),(1,1),(10,1),(5,3),(5,5)]:
        for a,b in [('hip_E','-'),('PV','-'),('cortex_E','-'),('cortex_E','cortex_I'),('cortex_E','PV'),('hip_E','hip_I')]:
            e=profiles(a,bins,minimum)
            i=profiles(b,bins,minimum) if b!='-' else e
            shared=sorted(set(e)&set(i))
            if not shared:continue
            groups=np.array([e[m][0]for m in shared])
            assert all(i[m][0]==e[m][0]for m in shared)
            sizes=np.array([min(e[m][1],i[m][1])for m in shared])
            vals=np.stack([[x[m][2]for m in shared] for x in ([e,i]if b!='-' else [e])],axis=1)
            ls=np.unique(groups)
            y=np.stack([vals[groups==l].mean(0) for l in ls])
            conf=[a,b,bins,minimum,len(shared),len(ls),sum(sizes)]
            units.append([*conf,min(sum(groups==l)for l in ls),min(sum(sizes[groups==l])for l in ls),max(sum(sizes[groups==l])for l in ls),min(y[:,0,0,0]),max(y[:,0,0,0])])
            if len(ls)<3:continue
            rows,w=law(len(ls))
            design=np.vstack([np.ones(len(ls)),1-np.eye(len(ls)),rows])
            x=np.tensordot(design,y,axes=1)
            def fold(x):
                z=ratio(x[:,:,0:1],x[:,:,1:])
                return ratio(z[:,0],z[:,1]) if b!='-' else z[:,0]
            for label,metric in [('F',x[:,:,:,0]),('D',x[:,:,:,1]),('Gss',x[:,:,:,2]),('Wwox',x[:,:,:,3]),('F_D',ratio(x[:,:,:,0],x[:,:,:,1])),('F_Syp',ratio(x[:,:,:,0],x[:,:,:,4]))]:
                z=fold(metric)
                for j,ctrl in enumerate(('NT','ST')):
                    lo,hi=intervals(z[1:1+len(ls),j])
                    out.append([*conf,label,ctrl,z[0,j],lo,hi,*limits(z[1+len(ls):,j],w)])
    keys='first second bands min_controls matched_mice litters shared_mass '
    write('shaft_joint',keys+'feature control effect omit_min omit_max finite_resample share025 share975 below_one',out)
    write('shaft_joint_support',keys+'fewest_mice smallest_mass largest_mass min_F max_F',units)
if __name__=='__main__':run(Path(sys.argv[1]))
