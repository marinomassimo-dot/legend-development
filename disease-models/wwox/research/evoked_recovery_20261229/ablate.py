"""Which observation makes the reference model fail? No inference by gene selection."""
from broad import *
def main(d,out):
    inputs=list(means(d))
    rows=[]
    tag,lo,hi=next(labels(out))
    assert tag=='01'
    for b in [1,5]:
        src=[x for a,x in inputs if a[4]=='glia' and a[5]==b]
        for width in [1.,1.25,1.5]:
            for idx in [-1,0,1,2,3,4,5,6,7,8,9]:
                use=[g for g in range(7) if g!=idx and not(idx==7 and g>=5) and not(idx==8 and g<5) and not(idx==9 and g in [3,4])]
                name={-1:'none',7:'both_carriers',8:'five_markers',9:'GAD1_SLC17A7'}.get(idx,symbols[idx])
                vals=np.array([measure(x[:,use],lo[use]/width,hi[use]*width,.05) for x in src])
                rows.append([b,width,name,len(src),np.isfinite(vals).sum(),(vals<=.3+1e-7).sum(),np.min(vals)])
    tab(out/'ablations.tsv','bins wider omitted strata possible possible30 min_tv',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
