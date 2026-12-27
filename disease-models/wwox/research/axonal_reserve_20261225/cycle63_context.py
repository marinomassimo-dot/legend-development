"""Specificity and annotation checks. Public GSE158684. One pool per genotype. Post hoc."""
import sys
import numpy as np
from pathlib import Path
import astrostate
from pv_transfer import save
out=Path(sys.argv[1])
refs={'matrix':'CS MDH2 OGDH SDHA IDH2','membrane':'VDAC1 TOMM20 TOMM40 TIMM23 TIMM50','respiration':'NDUFS1 UQCRC2 ATP5A1 COX4I1 SDHB','synapse':'SYN1 SNAP25 SYT1 MAP2'}
genes='MCU MICU1 TMEM65 SLC8B1 LETM1 CKB CKMT1 ATP2B1 ATP2B2 ATP2B3 ATP2B4 SLC16A7 SLC12A5 SLC12A2 ATP1A3 SLC8A1'.split()
extra='PROX1 WFS1 GRIK4 DCX SOX11 CALB1 PDGFRA CSPG4 OLIG1 OLIG2 SOX10'.split()
astrostate.PANEL=sorted(set(astrostate.PANEL+genes+extra+' '.join(refs.values()).split()))
r,_,d,x,a=astrostate.read()
def hits(s):return sum((x[g]>0).astype(int) for g in s.split())
keys={**r.CLASSES,'oligo':'OLIG1 OLIG2 SOX10'}
ng=sum((hits(s)>=2).astype(int) for s in keys.values())
rows=[]
for need in [2,3]:
    for subgroup,lim in [('all',d>0),('DG_marked',hits('PROX1')>0),('no_PROX1',hits('PROX1')==0)]:
        use=(hits(keys['exc'])>=need)&(ng==1)&(d>=500)&lim
        arm=a[use]
        flags=[x[g][use]>0 for g in keys['exc'].split()]+[hits(s)[use]>0 for s in ['PROX1','WFS1','GRIK4','DCX SOX11','CALB1']]
        level=np.searchsorted(np.quantile(d[use],np.arange(1,10)/10),d[use],side='right')
        k=np.unique(np.column_stack([level,*flags]),axis=0,return_inverse=True)[1].ravel()
        sizes=np.bincount(k*2+arm,minlength=2*(max(k)+1)).reshape(-1,2)
        wt=sizes.min(1)[k]/sizes[k,arm]
        vals={}
        for g in sorted(set(genes+' '.join(refs.values()).split())):
            if g not in x:continue
            u=x[g][use]
            b=np.bincount(arm,weights=wt*u/d[use])
            raw=np.bincount(arm,weights=u*(wt>0))
            if min(b)>0:vals[g]=(b[1]/b[0],*raw)
        for group,rr in refs.items():
            kept=[g for g in rr.split() if g in vals and min(vals[g][1:])>=15]
            if len(kept)<3:continue
            ref=np.array([vals[g][0] for g in kept])
            for g in genes:
                if g not in vals:continue
                q=vals[g][0]
                ratio=q/np.exp(np.log(ref).mean())
                rows.append([need,subgroup,wt.sum()/2,g,*vals[g],group,' '.join(kept),ratio,min(q/ref),max(q/ref)])
save(out/'cycle63_context.tsv','min_hits group weight gene raw wt_umi ko_umi reference genes relative lowest_single highest_single',rows)
