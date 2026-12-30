"""Tipping analysis on available PV-ex sweeps. No imputed values enter the primary tables."""
import sys
import numpy as np
from synphys import write
from gaps import panels

def audit(path):
    d=np.load(path)
    x,i=d['samples'],d['info']
    g=panels(x,i)
    slope,peak=g['slope'],g['peak']
    complete=np.isfinite(x[:,:,0]).all(1)&(x[:,:,1]==1).all(1)
    ok=complete&(i[:,7]=='PV-ex')&(x[:,:,12]==1).all(1)&np.isfinite(peak).all(1)&np.isfinite(slope).all(1)
    ok&=(abs(slope[:,8]/slope[:,0]-1)<=.05)&(abs(peak[:,8]-peak[:,0])<=2)
    p,t=i[:,0].astype(int),i[:,10].astype(int)
    pairs=[k for k in np.unique(p[ok]) if min((ok&(p==k)&(t==u)).sum() for u in (250,4000))>=3]
    assert len(pairs)==41
    rows=[]
    for gap in (250,4000):
        ids=np.where(np.isin(p,pairs)&(t==gap))[0]
        y=g['response'][ids]
        usable=np.isfinite(y)&(x[ids,:,1]==1)
        for side in ('first','later'):
            pos=np.array([0] if side=='first' else [1,2,3])
            valid=usable[:,np.r_[pos,pos+8]].all(1)
            change=(y[:,pos+8]-y[:,pos]).mean(1)
            vals=[]
            for k in pairs:
                j=p[ids]==k
                assert (j&valid).sum()>=3
                obs=change[j&valid]
                vals.append([int(i[ids[j][0],3]),obs.mean(),obs.sum()/j.sum(),1-len(obs)/j.sum()])
            z=np.array(vals)
            groups=np.unique(z[:,0])
            assert len(groups)==22
            v=np.stack([z[z[:,0]==g].mean(0) for g in groups])
            _,cc,zero,m=v.mean(0)
            q,mx=np.quantile(abs(change[valid]),[.95,1])
            rows.append([gap,side,len(ids),valid.sum(),(~valid).sum(),cc,zero,m,-zero/m if m else 'NA',q,
                         zero+m*q,mx,zero+m*mx])
    write('incomplete','gap_ms slot available observed missing observed_mV missing_zero_mV missing_weight erase_mV abs95_mV stress95_mV abs_max_mV stress_max_mV',rows)

if __name__=='__main__':audit(sys.argv[1])
