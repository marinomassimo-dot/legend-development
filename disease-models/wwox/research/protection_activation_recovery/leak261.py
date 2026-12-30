"""Reproduce the sag countermodel and descriptive mouse comparisons from the project root.
python3 PATH/leak261.py CACHE OUT
"""
import sys
from pathlib import Path
import numpy as np
from itertools import product
from math import exp
from layer260 import load,ratio,support,dump

# Bretón et al. Table 1, pyramidal group means. Sag as absolute magnitude.
cortex=[('WT',-79.25,102.88,1.18,.24),('HT',-75.51,143.26,2.04,.44),('KO',-73.62,143.03,2.57,.42)]
def sag(o):
    curves=[]
    # Reference parameters in the first case from WT Fig 2D of PMC4805597.
    for resistance,hold,(half,width,rev) in product(['peak','late'],['rest',-70,-80],
            [(-80.82,10.9,-46),(-80.82,10.9,-35),(-90,10,-46),(-100,8,-35)]):
        def gate(v):return 1/(1+exp((v-half)/width))
        for group,rest,r,obs,sem in cortex:
            v0=rest if hold=='rest' else hold
            peak=v0-.2*r-(obs if resistance=='late' else 0)
            end=peak+obs
            # Treat the early membrane conductance (including baseline activation) as linear.
            base=200/(v0-peak)
            added=base*obs/(rev-end)
            inferred=added/(gate(end)-gate(v0))
            if group=='WT':common=inferred
            # Only the peak-based calculation predicts a sag independent of the test sag.
            lo,hi=0,v0-peak
            for _ in range(60):
                s=(lo+hi)/2
                if s*base<common*(gate(peak+s)-gate(v0))*(rev-peak-s):lo=s
                else:hi=s
            curves.append([resistance,hold,half,width,rev,group,obs,sem,peak,end,
                           obs/(v0-peak),added,inferred,inferred/common,s,s-obs])
    dump(o/'sag261.tsv','R_proxy start Vhalf slope Erev group obs_mV SEM peak end sag_fraction dG_nS max_nS max_relWT shared_mV residual_mV',curves)

def classes(cache,o):
    g,a,d,x,src,lit,cat,m=load(cache,'channels261.sha256',True)
    depth=x*1e6/d[:,None]
    comparisons=[];counts=[];groups=[]
    for k,mask in m.items():
        for bins in [5,1,10]:
            blocks=support(mask,cat,a,d,bins)
            if not blocks:continue
            families=np.array([lit[b[0][0]] for b in blocks])
            animal=np.array([src[b[0][0]] for b in blocks])
            w=np.array([min(map(len,b)) for b in blocks])
            mean=np.stack([[depth[t].mean(0) for t in b] for b in blocks])
            raw=np.stack([[x[t].sum(0) for t in b] for b in blocks]).sum(0)
            gates=np.stack([[np.sum(x[t]>0,0) for t in b] for b in blocks]).sum(0)
            groups.append([k,bins,len(blocks),len(set(animal)),len(set(families)),w.sum(),
                           *[sum(len(b[j]) for b in blocks) for j in range(3)]])
            total=np.average(mean,0,weights=w)
            equal=np.mean([np.average(mean[animal==i],0,weights=w[animal==i]) for i in np.unique(animal)],0)
            ref='Atp1a3' if k!='ctxAstro' else 'Slc4a4'
            def fold(t):return ratio(t[:1],t[1:])
            estimates=fold(total)
            relative=ratio(estimates,estimates[:,[g.index(ref)]])
            groupfold=fold(equal)
            omit=np.stack([fold(np.average(mean[families!=i],0,weights=w[families!=i]))
                for i in np.unique(families)]) if len(set(families))>1 else np.full((1,2,len(g)),np.nan)
            for i,gene in enumerate(g):
                counts.append([k,bins,gene,*raw[:,i],*gates[:,i],*total[:,i]])
                for j,label in enumerate(['N','S']):
                    y=omit[:,j,i]
                    comparisons.append([k,bins,gene,label,estimates[j,i],groupfold[j,i],
                                        y.min(),y.max(),ref,relative[j,i]])
    dump(o/'available261.tsv','group bins blocks sources litters overlap W N S',groups)
    dump(o/'channel261.tsv','group bins gene UMI_W UMI_N UMI_S positive_W positive_N positive_S CPM_W CPM_N CPM_S',counts)
    dump(o/'screen261.tsv','group bins gene vs fold equal_source omit_litter_lo omit_litter_hi reference relative',comparisons)
if __name__=='__main__':
    cache,o=map(Path,sys.argv[1:])
    sag(o);classes(cache,o)
