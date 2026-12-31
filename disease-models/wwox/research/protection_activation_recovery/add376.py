"""Public P17. A post-selection test of adding each predictor to the other, separate by region."""
from unscaled376 import design,pinned,Path,np,sys,dump
from scipy.optimize import nnls
def run(out):
    _,paths=pinned()
    extra=['PVALB','KCNC2','SYT2','MBP','RASD1']
    data=list(design(paths,['KCNC1',*extra]))
    r=[]
    for reg,ds in [('hippo',data[:3]),('cortex',data[3:])]:
        l,s=[np.concatenate([x[t][3]for st,c,x in ds])for t in ('ENSMUST00000160433','ENSMUST00000025202')]
        def exp(g):return np.concatenate([sum(v for gene,k,_,v in x.values()if gene==g and k=='protein_coding')for st,c,x in ds])
        idx=np.concatenate([np.repeat(i,len(c))for i,(_,c,_)in enumerate(ds)]) if reg=='hippo' else np.arange(len(l))
        def evaluate(z):
            a=np.column_stack([s]+z)
            residual=np.zeros_like(l)
            for i in np.unique(idx):
                fit=idx!=i
                b,_=nnls(a[fit],l[fit])
                residual[~fit]=l[~fit]-a[~fit]@b
            return np.abs(residual)
        for h in extra[1:]:
            p,q=exp('PVALB'),exp(h)
            a,b,c=evaluate([p]),evaluate([q]),evaluate([p,q])
            r.append([reg,h,len(s),a.mean(),b.mean(),c.mean(),(a-c).mean(),(b-c).mean(),int((a>c+1e-8).sum()),int((b>c+1e-8).sum())])
    dump(out/'add376.tsv','region comparator libraries pv other both gain_over_pv gain_over_other better_pv better_other',r)
if __name__=='__main__':run(Path(sys.argv[1]))
