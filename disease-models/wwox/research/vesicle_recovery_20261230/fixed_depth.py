"""Recompute detection on common support after thinning, identically in both arms.
Conditional marker detection is fixed before thinning. No artificial independent observations."""
from gse_state import np,sys,Path,nu,extra,writer
from math import comb
def detect(k,N,d):
    # 1 - C(N-k,d)/C(N,d), stable for small k via the symmetric product.
    ans=np.ones(len(k))
    for j in range(int(k.max())):
        at=k>j
        ans[at]*=np.maximum(0,(N[at]-d-j)/(N[at]-j))
    return 1-ans
assert np.allclose(detect(np.arange(16),np.full(16,15),6),[1-comb(15-k,6)/comb(15,6) for k in range(16)])
genes,idx,a,ko,count=nu.read(Path(sys.argv[1]))
L='ATP6V0B ATP6V1A ATP6V0A1 ATP6V0D1 DNM2 DNM1 SH3GL1 SH3GL2 SLC38A1 SLC38A2 SLC32A1 GAD1 GAD2 SYP NMNAT2'.split()
w=writer('fixed_depth','gate UMI common ctrl KO gene mean_CPM_ratio observed_detection observed_positive_CPM thinned_detection thinned_positive_mean')
for tag,pick,code,wt,u in [*nu.selections(a,idx,ko),*extra(a,idx,ko)]:
    if tag not in ['I_free','I_full','I_neuron','I_MGE','I_DLX','E_state','astro2','oligo']:continue
    for d in (1000,2000,5000):
        elig=pick&(u>=d)
        n=np.stack([np.bincount(code[elig&m],minlength=code.max()+1) for m in [~ko,ko]])
        w0=n.min(0)[code]/np.maximum(1,n[ko.astype(int),code])*elig
        if w0.sum()<20:continue
        obs=w0>0
        W=np.stack([w0[obs]*(~ko[obs]),w0[obs]*ko[obs]])
        assert np.isclose(*W.sum(1))
        for g in L:
            k=a[idx[g],obs].astype(int)
            U=u[obs]
            y=W@(k/U)
            z=W@(k>0)
            q=W@detect(k,U,d)
            if np.any(y<=0):continue
            r=y[1]/y[0]
            m=z[1]/z[0]
            h=q[1]/q[0]
            w([tag,d,round(W[0].sum()),*(W>0).sum(1),g,*np.round([r,m,r/m,h,r/h],6)])
