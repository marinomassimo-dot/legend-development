"""Public P17 long coding abundance without shared denominator. Read paths via branch276."""
from branch276 import design,pinned,Path,np,sys
from work373 import dump
from itertools import product,permutations
def errors(folds,l,s,pv):
    # Nonnegative regression, no intercept. All within-block shuffles at once.
    test=np.unique(folds)[:,None]==folds
    wt=1.0-test
    ss=(wt@s**2)[:,None];sl=(wt@(s*l))[:,None]
    sp=(wt*s)@pv.T;lp=(wt*l)@pv.T;pp=wt@(pv**2).T
    det=ss*pp-sp**2
    assert (det>1e-12).all()
    b=np.maximum(0,(ss*lp-sp*sl)/det)
    a=np.maximum(0,(sl-sp*b)/ss)
    b=np.where(a==0,lp/pp,b)
    base=(sl/ss).ravel()@test*s-l
    extra=a.T@test*s+b.T@test*pv-l
    return base,extra
def run(out):
    _,paths=pinned()
    markers=['PVALB','KCNC2','MBP','SYT2','GAD1']
    data=list(design(paths,['KCNC1',*markers]))
    rows=[];effects=[]
    for reg,ds in [('hippo',data[:3]),('cortex',data[3:])]:
        l,s=[np.concatenate([x[t][3]for _,c,x in ds])for t in ('ENSMUST00000160433','ENSMUST00000025202')]
        arm=np.concatenate([2*k+1-c.astype(int)for k,(_,c,x)in enumerate(ds)])
        rec=np.arange(len(l))
        join=np.concatenate([rec[arm==q]for q in sorted(set(arm))])
        orders=np.array([np.concatenate(i)[np.argsort(join)] for i in product(*(permutations(rec[arm==q])for q in sorted(set(arm))))])
        assert len(orders)==(576 if reg=='hippo'else 144) and (orders[0]==rec).all() and (arm[orders]==arm).all()
        groupings={'single':rec,'arm':arm,'status':arm%2}
        if reg=='hippo':groupings.update(model=arm//2)
        for mk in markers:
            label=np.concatenate([sum(v for gene,k,_,v in x.values()if gene==mk and k=='protein_coding')for st,c,x in ds])
            for method,folds in groupings.items():
                base,err=errors(folds,l,s,label[orders])
                mae=np.abs(err).mean(1)
                mae0=np.abs(base).mean()
                rows.append([reg,method,mk,len(l),mae0,mae[0],mae0-mae[0],len(orders),int(sum(mae<=mae[0]+1e-9)),np.median(mae),np.mean(abs(err[0])<abs(base))])
                for i,grp in enumerate(sorted(set(arm//2))):
                    ctrl=arm==2*grp;ko=arm==2*grp+1
                    delta=lambda v:v[ko].mean()-v[ctrl].mean()
                    effects.append([reg,method,mk,ds[i][0],delta(l),delta(l+base),delta(l+err[0]),-delta(err[0])])
    dump(out/'unscaled376.tsv','region held_out gene n short_mae added_mae gain permutations as_good median_mae improved_fraction',rows)
    dump(out/'residual376.tsv','region held_out gene contrast observed from_short from_both residual',effects)
if __name__=='__main__':run(Path(sys.argv[1]))
