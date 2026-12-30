"""What floor or baseline does a composition account need? Solve for support, never fitted cell fractions."""
from marker_model import *
def solve(*args):
    for method,pre in [('highs',True),('highs-ipm',False),('highs-ds',False)]:
        r=linprog(*args,method=method,options={'presolve':pre})
        if r.status in (0,2):return r
    raise RuntimeError(r.message)
def maximum(x,lo,hi,proportions):
    g,k=x.shape
    a=x.T/x.max(0)[:,None]
    I=np.eye(g)
    A=np.vstack([np.column_stack([-hi[:,None]*a,a,0*a]),np.column_stack([lo[:,None]*a,-a,0*a]),
                 np.column_stack([I,-I,-I]),np.column_stack([-I,I,-I]),np.column_stack([np.zeros((1,2*g)),np.ones((1,g))])])
    b=np.r_[np.zeros(2*k+2*g),.6]
    eq=np.zeros((2,3*g));eq[0,:g]=1;eq[1,g:2*g]=1
    base=np.column_stack([a,0*a,0*a])
    def largest(objective,floor=.01,fixed=False):
        if fixed:
            mat=np.vstack([eq,np.column_stack([I,0*I,0*I])])
            rhs=np.r_[1,1,proportions]
        else:mat=eq;rhs=np.ones(2)
        r=solve(-objective,np.vstack([A,-base]),np.r_[b,np.full(k,-floor)],mat,rhs)
        if r.status==2:return np.nan
        assert r.success
        return -r.fun
    r=solve(np.r_[np.zeros(3*g),-1],np.vstack([np.column_stack([A,np.zeros(len(b))]),np.column_stack([-base,np.ones(k)])]),
         np.r_[b,np.zeros(k)],np.column_stack([eq,np.zeros(2)]),np.ones(2))
    if r.status==2:best=np.nan
    else:
        assert r.success
        best=-r.fun
    size=np.r_[I[1],np.zeros(2*g)]
    return [best,proportions[1],largest(size,fixed=True),largest(size),*[largest(z) for z in base]]
def exact(x,y,width):
    # x: genes by reference classes, y: genes by observed samples
    genes,m=y.shape
    k=x.shape[1];assert x.shape[0]==genes
    x=x/x.max(1)[:,None]
    y=y/y.max(1)[:,None]
    mix=np.column_stack([np.kron(np.eye(m),x),np.zeros((m*genes,genes+1))])
    predict=np.column_stack([np.zeros((m*genes,m*k)),np.vstack([np.diag(s) for s in y.T]),np.zeros(m*genes)])
    lower=-mix.copy();lower[:,-1]=1
    a=np.vstack([mix-width*predict,-mix+predict/width,lower])
    eq=np.column_stack([np.kron(np.eye(m),np.ones(k)),np.zeros((m,genes+1))])
    result=solve(np.r_[np.zeros(m*k+genes),-1],a,np.zeros(len(a)),eq,np.ones(m))
    if result.status==2:return np.nan
    assert result.success
    if -result.fun>1e-5:
        rat=(mix@result.x)/(predict@result.x)
        assert np.min(rat)>=1/width-1e-4 and np.max(rat)<=width+1e-4
    return -result.fun
def main(d,out):
    inputs=list(input_data(d))
    _,lo,hi=next(target(out))
    summary=[];indiv=[]
    for k,x,r in inputs:
        prob=np.bincount(r[1])/len(r[1])
        summary.append([k[0],k[1],*maximum(x,lo/1.25,hi*1.25,prob)])
    tab(out/'best_floor.tsv','study stratum best_floor reference_GABA fixed_at_1pct max_GABA '+' '.join(names),summary)
    for model in ['all','coding']:
        t={l['gene']:[float(l[s]) for s in ('C1','C2','K1','K2','K3','K4')] for l in csv.DictReader((out/'quant_genes.tsv').open(),delimiter='\t') if l['setting']=='raw' and l['type']==model}
        y=np.array([t[g] for g in names])
        assert y.min()>0
        for g,markers in panels():
            for carriers in [[],[5,6]]:
                idx=markers+carriers
                for sel in ['012345','01','2345']+['012345'.replace(c,'') for c in '012345']:
                    sub=y[idx][:,list(map(int,sel))]
                    for wid in [1.25,1.5,2.0]:
                        f=np.array([exact(x[:,idx].T,sub,wid) for k,x,r in inputs])
                        indiv.append([model,g,int(bool(carriers)),'s'+sel,wid,len(f),sum(f>1e-5),sum(f>=.001-1e-7),sum(f>=.01-1e-7),sum(f>=.05-1e-7),max(np.nan_to_num(f))])
    tab(out/'each_library.tsv','transcripts panel carriers included width n positive permille pct1 pct5 maxfloor',indiv)
if __name__=='__main__':
    x=np.array([[1.,.1],[.1,1.],[.6,.6]])
    assert exact(x,x,1)>.09
    assert not (exact(x,np.array([[1.,1.],[1.,1.],[.1,1.]]),1.25)>1e-5)
    main(*map(Path,sys.argv[1:]))
