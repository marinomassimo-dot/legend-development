"""Public bounds on changes in mural RNA composition. See design371.md and bounds371.md.
Use single-threaded BLAS and fixed versions for bisection. No individual outputs."""
import numpy as np,sys,json,math,hashlib,time
from pathlib import Path
from scipy.optimize import linprog
from panel370 import contrasts,weights,read,save
from profiles177 import reference,CELL
from itertools import product
from scipy import __version__ as scipyversion

GENES='KCNJ8 ABCC9 PDGFRB RGS5 CSPG4'.split()
CLASSES='PC aSMC aaSMC vSMC'.split()
N=2000
SEED=3713031
SUB=[(4,False),(4,True),(5,False),(5,True)]

def make(cache,storage,out):
    d,h,m,p,z,b=read(cache,True)
    items=np.stack([next(d[k] for k in d if k.upper()==g) for g in GENES]+[z],axis=1)
    rng=np.random.default_rng(SEED)
    mats=[]
    for mouse in sorted(set(m[h=='PC'])):
        def bootstrap(a):
            k=len(a)
            point=a.sum(axis=0,keepdims=True)
            samples=rng.multinomial(k,np.full(k,1/k),size=N)@a
            x=np.vstack((point,samples))
            return x[:,:-1]/x[:,[-1]]*1e6
        mats.append(np.stack([bootstrap(items[(h==group)&(m==mouse)]) for group in CLASSES],axis=2))
    E=np.stack(mats)
    assert E.shape==(2,N+1,5,4) and (E.max(-1)>0).all()
    key=[];fold=[]
    for name,method,data,c,s,_ in contrasts(GENES,cache):
        if name=='GSE156243':continue
        x=np.log2(np.column_stack([data[g] for g in GENES]))
        if not np.isfinite(x).all():
            raise ValueError((name,method,'missing values'))
        code=tuple((name,method))
        key.append(code)
        # Reuse the bootstrap indices for both transcript scopes in the same study.
        rs=np.random.default_rng(SEED+int(hashlib.sha256(name.encode()).hexdigest()[:8],16))
        point=weights(c,s)[0]@x
        vals=np.zeros((N,5))
        for t in sorted(set(s)):
            for a,sign in [(False,1),(True,-1)]:
                v=x[(s==t)&(c==a)]
                sample=v[rs.integers(len(v),size=(N,len(v)))]
                vals+=sign*sample.mean(1)/len(set(s))
        fold.append(np.exp2(np.vstack([point,vals])))
    np.savez(storage/'design.npz',keys=np.array(key),F=np.array(fold),E=E)
    g,a=reference()
    info=[]
    for k in GENES+'SPP1 SFRP2 IGF2 UCHL1 SLC6A13 NXPH4 GGT1'.split():
        if k not in g: continue
        for group,vals in zip(CELL,a[g.index(k)]):
            info.append([k,group,*[round(float(v),5)for v in vals]])
    save(out/'external371.tsv','gene type fpkm1 fpkm2',info)
    print('Stored',len(key),'contrasts',np.__version__,scipyversion,flush=True)

def analytic(e,f):
    ratios=e[0]/e[1]
    obs=f[0]/f[1]
    factor=max(1.,obs,1/obs)
    return math.sqrt(max(1.,factor*ratios.min()/ratios.max()))

def feasible(e,f,major,q):
    # Solve on scaled rows for numerical stability. Recheck inequalities outside the solver.
    r=e/e.max(1,keepdims=True)
    lo=f[:,None]*r
    v=np.block([[-lo*q,r],[lo,-r*q],[-r,0*r],[0*r,-r]])
    y=np.r_[np.zeros(2*len(r)),np.full(2*len(r),-1e-5)]
    if major:
        w=r[:2].copy()
        w[:,0]*=-1
        v=np.vstack((v,np.block([[w,0*w],[0*w,w]])))
        y=np.r_[y,np.zeros(4)]
    result=linprog(np.zeros(8),A_ub=v,b_ub=y,A_eq=np.array([[1.]*4+[0.]*4]),b_eq=[1.],
                 method='highs-ds',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    if result.status==2:return None
    if result.success:
        w=result.x
    else:
        # Never treat solver status 'unknown' as infeasibility. Repeat as a phase-I
        # minimum-slack problem with an interior point solver and no presolve.
        repair=linprog(np.r_[np.zeros(8),1.],A_ub=np.column_stack([v,-np.ones(len(y))]),
            b_ub=y,A_eq=np.array([[1.]*4+[0.]*5]),b_eq=[1.],method='highs-ipm',options={
              'presolve':False,'primal_feasibility_tolerance':1e-10,
              'dual_feasibility_tolerance':1e-10,'ipm_optimality_tolerance':1e-11})
        if not repair.success:raise RuntimeError((repair.message,e,f,q,major))
        print('phase-I',result.status,repair.fun,flush=True)
        if repair.fun>1e-9:return None
        w=repair.x[:8]
    assert min(w)>-5e-8 and max(v@w-y)<5e-8 and abs(w[:4].sum()-1)<5e-8
    return w

def solve(e,f,major,bits):
    w=feasible(e,f,major,1.)
    if w is not None:return 1.,1.,w
    # q=max_i sqrt(max f / min f) suffices for identical pure pericyte profiles
    left=0.
    right=math.log2(max(f)/min(f))/2+1e-6
    w=np.zeros(8)
    w[0]=1
    w[4]=math.sqrt(max(f)*min(f))
    assert min(e[:,0]/e.max(1))>1.e-5 and w[4]*min(e[:,0]/e.max(1))>1.e-5
    for _ in range(bits):
        mid=(right+left)/2
        trial=feasible(e,f,major,2**mid)
        if trial is None:left=mid
        else:right,w=mid,trial
    ratio=(e@w[4:])/(e@w[:4])/f
    assert abs(max(max(ratio),max(1/ratio))-2**right)<2.e-3 or max(max(ratio),max(1/ratio))<2**right
    return 2**left,2**right,w

def source(store):
    f=np.load(store/'design.npz')
    return (f['keys'],f['E'],f['F'])

def point(store,out):
    keys,E,F=source(store)
    results=[]
    for a,i in product(range(len(keys)),range(2)):
        for end,major in [(2,False),*SUB]:
            e,f=E[i,0,:end],F[a,0,:end]
            low,high,w=solve(e,f,major,18)
            if end==2:
                v=analytic(e,f)
                assert low-1e-5<=v<=high+1e-5,(keys[a],v,low,high)
            frac=w[4:]/w[4:].sum()
            pred=(e@w[4:])/(e@w[:4])
            assert max(max(pred/f),max(f/pred))<=high+2e-5
            z=[low,high,*w[:4],*frac,w[4:].sum(),*F[a,0],*pred]
            results.append([*keys[a],i+1,end,int(major),*[round(float(x),7)for x in z],*['NA']*(5-end)])
    save(out/'bounds371.tsv','series method source genes major low high pc0 a0 aa0 v0 pc1 a1 aa1 v1 scale '+' '.join(['obs_'+k for k in GENES]+['fit_'+k for k in GENES]),results)
    print('Validated',len(results),'fits',flush=True)

def block(store,i,j):
    keys,E,F=source(store)
    t=time.monotonic()
    target=store/('block_%04d_%04d.npy'%(i,j))
    assert 1<=i<j<=N+1
    shape=(j-i,len(keys),2,len(SUB),2)
    if target.exists():
        assert np.load(target).shape==shape
        return
    x=np.empty(shape)
    for k in range(i,j):
        for a,b in product(range(len(keys)),range(2)):
            for pos,(end,major) in enumerate(SUB):
                low,high,_=solve(E[b,k,:end],F[a,k,:end],major,9)
                x[k-i,a,b,pos]=[low,high]
    np.save(target,x)
    print(i,j,round(time.monotonic()-t,1),'s',flush=True)

def report(store,out):
    keys,E,F=source(store)
    grid=sorted(store.glob('block_*.npy'))
    run=[];k=1
    for file in grid:
        _,a,b=file.stem.split('_')
        assert int(a)==k
        k=int(b);run.append(np.load(file))
    assert k==N+1
    x=np.concatenate(run)
    assert x.shape==(N,len(keys),2,len(SUB),2) and (x[:,:,:,:,1]>=x[:,:,:,:,0]).all()
    for lo,hi in [(0,1),(0,2),(1,3),(2,3)]:assert (x[:,:,:,lo,0]<=x[:,:,:,hi,1]+1e-6).all()
    rows=[]
    for a,key in enumerate(keys):
        for b,(end,major) in enumerate(SUB):
            for src in [1,2,'both']:
                qs=x[:,a,:,b].max(1) if src=='both' else x[:,a,src-1,b]
                values=[]
                for cutoff in [1,1.05,1.1,1.25,1.5,2.0]:
                    values.extend([int(sum(qs[:,1]<=cutoff)),int(sum(qs[:,0]<=cutoff)) if cutoff!=1 else int(sum(qs[:,1]==1))])
                rows.append([*key,src,end,int(major),N,*[round(t,6)for t in np.percentile(qs[:,1],[5,50,95])],*values])
    save(out/'stability371.tsv','series method source genes major samples p05 p50 p95 '+' '.join(f'{k}_{limit}'for k in ('exact','q05','q10','q25','q50','q100') for limit in ['min','max']),rows)
    print('Validated bootstrap feasibility and nesting',flush=True)

if __name__=='__main__':
    cmd,storage,*args=sys.argv[1:]
    if cmd=='make':make(Path(args[0]),Path(storage),Path(args[1]))
    if cmd=='point':point(Path(storage),Path(args[0]))
    if cmd=='block':block(Path(storage),*map(int,args))
    if cmd=='report':report(Path(storage),Path(args[0]))
