"""Linear feasibility of expressions averaged by cell. Weights can move either way.
Control weights (1-c,c), KO weights (a,b), optionally a+b=1. Enumerate constraint intersections.
"""
from substitute import Path,sys,np,targets,tab,groups
import csv,itertools,functools
@functools.lru_cache(None)
def triples(n):
    return np.array(list(itertools.combinations(range(n),3)))
def possible(ref,lo,hi,fixed):
    mx=ref.max(axis=0)
    if np.min(mx)<=0:return None
    e,i=ref/mx
    # a*e + b*i <= hi*(e + c*(i-e)), and corresponding lower bound.
    A=np.vstack([np.column_stack([e,i,-hi*(i-e)]),np.column_stack([-e,-i,lo*(i-e)]),-np.eye(3),[0,0,1]])
    B=np.r_[hi*e,-lo*e,0,0,0,1.]
    if fixed:
        A=np.vstack([A,[1,1,0],[-1,-1,0]])
        B=np.r_[B,1.,-1.]
    ix=triples(len(A))
    ix=ix[np.abs(np.linalg.det(A[ix]))>1e-11]
    cand=np.linalg.solve(A[ix],B[ix][...,None])[...,0]
    ok=cand[(cand@A.T<=B[None,:]+1e-9).all(1)]
    if not len(ok):return False
    a,b,c=ok.mean(0)
    denom=(1-c)*e+c*i
    if np.min(denom)<=1e-9:return False
    v=(a*e+b*i)/denom
    assert (v<=hi+1e-5).all() and (v>=lo-1e-5).all()
    return True
def main(d,out):
    base=['SLC4A8','SLC4A10']
    syn=['SYN1','SNAP25','SYT1']
    ident=['SLC17A7','GAD1']
    limits={r['gene']:[float(r[x]) for x in ('omit_lo','omit_hi')] for r in csv.DictReader((out/'junction_genes.tsv').open(),delimiter='\t') if r['panel']=='cds' and r['quality']=='exact' and r['omit_lo']!='NA'}
    rr=[];data=list(groups(d))
    for bins in [1,5]:
        rows=[(r,x,z) for r,x,z in data if r[7]=='tel' and r[8]==bins and r[11]>=30 and r[12]>.99 and 75<=r[6]<=135]
        for extra in [[],ident,syn,syn+ident[:1],syn+ident]:
            names=base+extra
            low,high=np.array([limits[g] for g in names]).T
            for fixed in [True,False]:
                for f in [1,1.25,1.5]:
                    trial=[]
                    for r,x,z in rows:
                        fit=possible(z[:,[targets.index(g) for g in names]],low/f,high*f,fixed)
                        trial.append([fit is not None,bool(fit),int((x[:,:2]*r[11]).min()>=5-1e-6),r[4]])
                    measured,yes,covered,lan=np.array(trial,int).T
                    rr.append([bins,'+'.join(names),int(fixed),f,len(trial),measured.sum(),yes.sum(),(covered*measured).sum(),(covered*yes).sum(),(lan*measured).sum(),(lan*yes).sum()])
    tab(out/'relax.tsv','bins markers fixed extra strata valid possible covered_valid covered_possible Lancaster_valid Lancaster_possible',rr)
if __name__=='__main__':
    # Two-point unit checks, including coincident directional endpoints.
    m=np.array([[1.,1.],[2.,.5]])
    y=np.array([1.5,.75])
    assert possible(m,y,y,True) and not possible(m,y*2,y*2,True) and possible(m,y*2,y*2,False)
    main(*map(Path,sys.argv[1:]))
