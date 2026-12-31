"""Public M1. Quantify which electrical measurements carry marker information.
SCRATCH OUT after external363.py. Descriptive single-feature slopes, not a mediation analysis."""
from current363 import np,sys,csv,Path,MODE,features,extend,subset,col
from late357 import countmean

def predict(r,y,marker):
    x,n=features(r,'identity')
    if marker:x,n=extend(r,x,n,[marker])
    m=col(r,'mouse')
    mum,g=np.unique(m,return_inverse=True)
    allpred=np.zeros_like(y,dtype=float)
    signs=[]
    for i,grp in enumerate(mum):
        ix=g!=i
        mu=x[ix].mean(0)
        s=x[ix,:n].std(0)
        s[s<1e-8]=1
        z=x-mu
        z[:,:n]/=s
        a=z[ix]
        coef=np.linalg.solve(a.T@a+4*np.eye(a.shape[1]),a.T@(y[ix]-y[ix].mean()))
        allpred[~ix]=z[~ix]@coef+y[ix].mean()
        if marker:signs.append(coef[n-1])
    return np.mean(countmean((y-allpred)**2,g)),signs

def main(b,out):
    with (out/'direction363.tsv').open('w',newline='')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('group mode phenotype marker cells mice base_mse gain_pct slope_min slope_med slope_max'.split())
        for group in ('Pvalb','IT','Sst'):
            for mode in MODE:
                r=subset(b,mode,100,group,joint=True)
                for key in ('log_neg','negative_v','input_v','r','initial'):
                    y=col(r,key)
                    base=predict(r,y,None)[0]
                    for marker in ('Kcnj11','Abcc8','Kcnq5','Kcnq2','Kcnq3','Kcnb1','Pvalb','Acan'):
                        mse,slopes=predict(r,y,marker)
                        write([group,mode,key,marker,len(y),len(slopes),*np.round([base,100*(1-mse/base),min(slopes),np.median(slopes),max(slopes)],7)])
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
