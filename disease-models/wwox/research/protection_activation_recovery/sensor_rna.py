"""Cross-check flux hypotheses against public WWOX RNA. Uses coupling.py pinned inputs."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
from coupling import astrostate, save
import coupling

out,variant=map(Path,sys.argv[1:])
out.mkdir(exist_ok=True,parents=True)
neural="SLC16A7 MPC1 MPC2 SIRT3 SLC25A51 KCNJ11 ABCC8 KCNJ8 KCNQ2 KCNQ3 OXCT1 BDH1 ACAT1".split()
astro="GBE1 GYS1 PYGB AGL GYG1 LDHA SLC16A3 HTR2B HTR2C".split()
plex="FOLR1 CLIC6 OTX2 KCNJ13 AQP1".split()
astrostate.PANEL=sorted(set(astrostate.PANEL+neural+astro+plex+["TTR"]+"DCX SOX11 CALB1 PROX1 WFS1 GRIK4".split()))
r,paths,depth,x,arm=astrostate.read()
coupling.SETS=[
 ("structure","GBE1","GYS1","PYGB"),
 ("debranching","AGL","GYS1","PYGB"),
 ("matrix","SIRT3 MPC1 SLC25A51 OXCT1 BDH1 ACAT1","MPC2","SDHA MDH2 VDAC1 TOMM20 NDUFS1"),
 ("neuronal","KCNJ11 ABCC8 KCNJ8 KCNQ2 KCNQ3 SIRT3 OXCT1","SYN1 SNAP25 SYT1 MAP2","RBFOX3 NEFL NEFM TUBB3")]
with TemporaryDirectory(dir=out) as tmp:
    coupling.bulk(paths,Path(tmp))
    coupling.variant(variant,Path(tmp))
    for label in ["bulk","variant"]:
        (Path(tmp)/f"coupling_{label}.tsv").replace(out/f"sensor_{label}.tsv")

signals=[]
boundary=[]
plex_hits=sum((x[g]>0).astype(int) for g in plex)
# Ttr is deliberately absent from the exclusion rule because of diffuse detection.
for name,idx,y,w in astrostate.designs(r,depth,x,arm):
    if name not in ("raw","exact","state","expanded_exclusion"):
        continue
    for side in [0,1]:
        a=idx[(y==side)&(w>0)]
        h=x["HTR2C"][a]
        boundary.append([name,side,len(a),sum(h>0),int(h.sum()),int(h.max()),
                         sum(x["TTR"][a]>0),sum(x["CLIC6"][a]>0),int(h[x["CLIC6"][a]>0].sum()),
                         sum(plex_hits[a]>0),int(h[plex_hits[a]>0].sum())])
save(out/"sensor_boundary.tsv",
     "scheme loss profiles Htr2c_positive Htr2c_umi max_umi Ttr_positive Clic6_positive Htr2c_in_Clic6 panel_positive Htr2c_in_panel",boundary)
joint=[]


def summary(label,match,idx,w,s,genes,checks):
    y=arm[idx]
    denom=np.bincount(y,weights=w)
    assert np.isclose(denom[0],denom[1])
    support=w>0
    for g in genes:
        if g not in x:
            continue
        v=x[g][idx]
        counts=np.bincount(y[support],weights=v[support]).astype(int)
        avg=np.bincount(y,weights=w*v*1e6/depth[idx])/denom
        pooled=np.bincount(y,weights=w*v*1e6)/np.bincount(y,weights=w*depth[idx])
        signals.append([label,match,g,*np.bincount(y[support]),denom[0],*counts,*avg,
                        *[m[1]/m[0] if min(m)>0 else "NA" for m in (avg,pooled)]])
    for names in checks:
        if not set(names.split())<=set(x):
            continue
        for side in [0,1]:
            use=(y==side)&support
            b=s[use]
            size=np.bincount(b)
            cells=idx[use]
            flags=np.stack([x[g][cells]>0 for g in names.split()])
            # Expected intersection under independent label placement given within-bin margins.
            e=size.astype(float)
            for hit in flags:
                e*=np.bincount(b,weights=hit)/np.maximum(size,1)
            joint.append([label,match,names,side,len(cells),int(flags.all(0).sum()),e.sum()])


hits={k:np.column_stack([x[g]>0 for g in panel.split()]) for k,panel in r.CLASSES.items()}
for label in ("exc","inh","astro"):
    f=hits[label]
    other=np.any([a.sum(1)>=2 for k,a in hits.items() if k!=label],axis=0)
    for minimum,remove in [(2,False),(3,False),(2,True)]:
        eligible=(f.sum(1)>=minimum)&(~other)&(depth>=500)
        if remove:
            eligible &= plex_hits==0
        idx=np.flatnonzero(eligible)
        y=arm[idx]
        q=np.searchsorted(np.quantile(depth[idx],np.arange(1,10)/10),depth[idx],side="right")
        identity=np.c_[q,f[idx]]
        schemes={"identity":identity}
        if label=="exc":
            state=[(x["DCX"]+x["SOX11"])>0]+[x[g]>0 for g in "CALB1 PROX1 WFS1 GRIK4".split()]
            schemes["state"]=np.c_[identity,np.stack(state,axis=1)[idx]]
        if label=="astro":
            count=lambda panel:sum((x[g]>0).astype(int) for g in panel)
            state=[count(panel)>=n for panel,n in [(astrostate.EARLY,2),(astrostate.MATURE,2),
                                                   (astrostate.REACTIVE,1)]]
            schemes["state"]=np.c_[identity,np.stack(state,axis=1)[idx]]
        for name,keys in schemes.items():
            _,s=np.unique(keys,axis=0,return_inverse=True)
            s=s.ravel()
            sizes=np.bincount(2*s+y,minlength=2*(s.max()+1)).reshape(-1,2)
            w=sizes.min(1)[s]/sizes[s,y]
            if not w.sum():
                continue
            checks=["SLC16A7 MPC1","SLC16A7 MPC1 SIRT3","KCNJ11 ABCC8","SLC16A7 MPC1 KCNJ11 ABCC8",
                    "SLC16A7 MPC1 SIRT3 KCNJ11 ABCC8","KCNQ2 KCNQ3"]
            if label=="astro":
                checks=["GBE1 GYS1","GBE1 PYGB"]
            summary(label,("exclude" if remove else str(minimum))+"_"+name,idx,w,s,astro if label=="astro" else neural,checks)
save(out/"sensor_nuclei.tsv",
     "profiles match gene ctrl_n loss_n weight ctrl_umi loss_umi ctrl_cpm loss_cpm fold pooled_fold",signals)
save(out/"sensor_overlap.tsv","profiles match genes loss on_support observed conditional_expected",joint)
