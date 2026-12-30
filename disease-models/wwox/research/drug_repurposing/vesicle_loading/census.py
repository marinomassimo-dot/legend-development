"""Control-calibrated cross-guide effects. Uses the same sources and inclusion as match.py."""
from match import *
from time import monotonic
def compute(path,out):
    s=Screen(path)
    for site in ('all','PV','SST'):
        start=monotonic()
        s.strata(site,5)
        ii=s.ii
        lit_values=np.unique(s.lit)
        n=len(s.st)
        # Sparse guide cells, crossed with control strata shared by both references.
        def aggregate(x):
            ix=np.flatnonzero(s.taglocal==x)
            cols=s.cols[ii[ix]]
            gi=s.gi[ix]
            ss,ig,ns=np.unique(gi,return_inverse=True,return_counts=True)
            data=np.zeros((len(ss),cols.shape[1]))
            np.add.at(data,ig.ravel(),cols)
            return ss,ns,data/ns[:,None]
        ctrl=[]
        for k in (2,3):
            ss,ns,y=aggregate(k)
            a=np.zeros((n,len(s.ks)))
            a[ss]=y
            ctrl.append(a)
        lit=np.zeros(n,dtype=int);lit[s.gi]=s.lit[ii]
        result=np.zeros((len(s.names),len(lit_values),3,len(s.ks)))
        weights=np.zeros(result.shape[:2])
        kept=np.zeros_like(weights)
        mice=np.zeros(len(s.names))
        for k in range(4,len(s.names)):
            ss,ns,y=aggregate(k)
            w=np.minimum.reduce([ns,s.nctrl[0][ss],s.nctrl[1][ss]])
            mice[k]=len(set(s.st[ss[w>0],0]))
            g=np.column_stack([(lit[ss]==l) for l in lit_values]).T
            weights[k]=g@w
            kept[k]=g@(ns*(w>0))
            for j,x in enumerate([y,ctrl[0][ss],ctrl[1][ss]]):
                result[k,:,j]=(g*w)@x
        np.savez(Path(out)/(site+'.npz'),a=result,w=weights,ns=kept,keys=s.ks,labels=s.names,mice=mice,lit=lit_values)
        print(site,len(ii),len(s.st),np.sum(weights.sum(1)>0),round(monotonic()-start,1),flush=True)
if __name__=='__main__':compute(*sys.argv[1:])
