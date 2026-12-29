"""State and breadth matching as a challenge to a joint supply hypothesis.
This describes co-detection, without estimating independent animal effects.
"""
from pathlib import Path
import numpy as np
from context import groups
from fraction_tables import emit
import nuclei as nu
import sys
upstream='SLC16A7 MPC1 SLC2A3 MPC2 NMNAT2 NAMPT SARM1 NMRK1 ADK NADSYN1 PARP1 GSS'.split()
pairs=['SLC16A7 MPC1','SLC2A3 MPC1','MPC1 MPC2','SLC16A7 NMNAT2','NMNAT2 NAMPT','NMNAT2 SARM1','NAMPT SARM1','ADK NMNAT2']
def run(root):
    genes,idx,a,ko,copies=nu.read(root)
    def expressed(names):
        return (a[[idx[g] for g in names if g in idx]]>0).astype(int)
    ves=expressed(groups['vesicles'])
    early=expressed(groups['activity'])
    activity=np.minimum(early.sum(0),3)
    count=ves.sum(0)
    identity=np.dot(2**np.arange(len(ves)),ves)
    # Activity and vesicle panels are disjoint from the tested transport and enzyme symbols.
    assert not set(upstream)&set(groups['activity']+groups['vesicles'])
    variants={'basic':0*count,'vesicles':count,'activity':activity,'both':4*count+activity,
              'vesicle_pattern':identity,'pattern_activity':4*identity+activity}
    overlaps=[];marginals=[];joint=[]
    X=a[[idx[g]for g in upstream]].astype(float)
    binary=(X>0).astype(int)
    for name,pick,code,_,depth in nu.selections(a,idx,ko):
        if name not in ['E_state','I_state','E_strict','E_DG','E_CA']:continue
        for match,state in variants.items():
            _,keys=np.unique(np.stack((code,state)),axis=1,return_inverse=True)
            keys=keys.ravel()
            two=[pick&z for z in [~ko,ko]]
            K=keys.max()+1
            counts=np.array([np.bincount(keys[z],minlength=K)for z in two])
            mass=counts.min(axis=0)
            if sum(mass)==0:continue
            y=[];posit=[];co=[]
            support=[]
            for arm,mask in enumerate(two):
                k=keys[mask]
                wt=mass[k]/counts[arm,k]
                support.append(np.count_nonzero(wt))
                depthsum=depth[mask]@wt
                y.append((X[:,mask]@wt)*1e6/depthsum)
                posit.append((binary[:,mask]@wt)/wt.sum())
                bygroup=np.stack([np.bincount(k,weights=r[mask],minlength=K)for r in binary])
                means=bygroup/np.maximum(counts[arm],1)
                co.append([])
                for pair in pairs:
                    i,j=map(upstream.index,pair.split())
                    together=(binary[i,mask]*binary[j,mask])@wt/wt.sum()
                    expect=(means[i]*means[j])@mass/mass.sum()
                    co[-1].append((together,expect,together-expect))
            overlaps.append([name,match,sum(mass),sum(mass>0),sum(mass==1),*support])
            for i,g in enumerate(upstream):
                x,z=y[0][i],y[1][i]
                marginals.append([name,match,g,sum(mass),nu.fmt(x),nu.fmt(z),nu.ratio(z,x),
                                  nu.fmt(posit[0][i]),nu.fmt(posit[1][i])])
            for i,pair in enumerate(pairs):
                joint.append([name,match,*pair.split(),sum(mass),*np.round(co[0][i]+co[1][i],6)])
    emit('fuel_support','selection match mass strata singleton_strata retainedC retainedK',overlaps)
    emit('fuel_marginal','selection match gene mass CPMc CPMk FC detectC detectK',marginals)
    emit('fuel_joint','selection match first second mass jointC productC excessC jointK productK excessK',joint)
if __name__=='__main__':run(Path(sys.argv[1]))
