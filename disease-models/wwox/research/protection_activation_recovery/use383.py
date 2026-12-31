"""Non-ratio association of first and later voltage.
Usage SYN OUT. Allen N33 selection. Early command response and later responses on different sweeps."""
from offset383 import *
def main(folder,out):
    base=make(folder)
    assert len(base)==24
    lookup={}
    for v,x,y in read(folder,1,100):
        if v['idx'] not in base or v['gap'] not in GAPS:continue
        def win(lo,hi):return np.mean(x[(lo+100)*5:(hi+100)*5],dtype=float)
        # Increment at pulse 8 within the ongoing train vs immediately pre-pulse.
        lookup[v['idx'],v['sweep'],v['driver']]=win(136,139)-win(144,156)
    rows=[]
    def compute(z):
        # Independent recordings on identical nominal drive. U denominator n(n-1) within label.
        # Estimate covariance across true responses with finite repeat noise removed.
        mean=np.stack([m.mean(0) for m in z])
        total=np.cov(mean,rowvar=False,ddof=1)[0]
        wcov=np.stack([np.cov(m,rowvar=False,ddof=1)[0]for m in z])
        noise=wcov/np.array([len(m)for m in z])[:,None]
        return mean,total,wcov,noise
    draw=np.random.default_rng(383148).integers(24,size=(20000,24))
    for j,g in enumerate(GAPS):
        data=[]
        for i,trials in base.items():
            def capture(t):
                def vec(v):
                    local=lookup[i,v['sweep'],v['driver']]
                    return np.r_[v['first'],v['last'],local,v['relative'],v['voltage'][2,1,1],v['voltage'][2,1,2:].mean()]
                _,a,b=t
                raw=vec(a);ref=np.mean([vec(v)for v in b],0)
                return np.stack([raw,ref,raw-ref])
            data.append(np.stack([capture(t)for t in trials[j]]))
        for a,tag in enumerate(['driver','other','difference']):
            z=[m[:,a]for m in data]
            mean,total,wcov,noise=compute(z)
            assert np.isfinite(mean).all()
            d=mean[draw];x=d-d.mean(1,keepdims=True)
            between=(x[:,:,:1]*x).sum(1)/23
            for k,name in enumerate(['first','eighth_global','eighth_local','probe','proximal','later']):
                row=[g,tag,name,mean[:,k].mean(),total[k],noise[:,k].mean()]
                for v in [wcov[:,k][draw].mean(1),between[:,k]-noise[:,k][draw].mean(1)]:
                    row.extend(np.quantile(v,[.025,.975]))
                row.extend([wcov[:,k].mean(),total[k]-noise[:,k].mean()])
                rows.append(row)
    dump(out,'use383.tsv','gap arm endpoint mean_mV raw_cov noise within_lo within_hi corrected_lo corrected_hi within_cov corrected_cov',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
