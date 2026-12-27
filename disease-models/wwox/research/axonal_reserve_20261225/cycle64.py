"""Public GSE158684. How often do similarly expressed nuclear transcripts fall at least as far?"""
import gzip,sys
from pathlib import Path
from collections import Counter
import numpy as np
import astrostate,relay
from pv_transfer import save
from tempfile import TemporaryDirectory
out=Path(sys.argv[1])
extra='PROX1 WFS1 GRIK4 DCX SOX11 CALB1 PDGFRA CSPG4 OLIG1 OLIG2 SOX10'.split()
targets='MCU MICU1 TMEM65 SLC8B1 LETM1 MICU2 MICU3 MCUR1 SMDT1 MCUb NPTN SLC16A7 ATP2B1 ATP2B2 ATP2B4 SLC12A5 CKMT1 CKB MPC1 MPC2 SLC25A51 SIRT3 NPTX2'.upper().split()
astrostate.PANEL=sorted(set(astrostate.PANEL+extra+targets))
r,paths,d,x,a=astrostate.read()
def hits(s):return sum((x[g]>0).astype(int) for g in s.split())
keys={**r.CLASSES,'oligo':'OLIG1 OLIG2 SOX10'}
ng=sum((hits(s)>=2).astype(int) for s in keys.values())
features=[]
def data(arm):
    def read(key):return gzip.open(next(p for p in paths if '_'+arm+'_filtered_'+key in p.name),'rt')
    with read('features') as f:names=[line.split('\t')[1].upper().strip() for line in f]
    with read('matrix') as f:
        n,nc,nz=map(int,next(l for l in f if not l.startswith('%')).split())
        feat,cell,u=np.fromstring(f.read(),dtype=np.int32,sep=' ').reshape(-1,3).T
    assert len(u)==nz and len(names)==n
    assert np.array_equal(np.bincount(cell-1,weights=u,minlength=nc),d[a==int(arm=='ko')])
    return names,feat-1,cell-1,u
arrays=[data(label) for label in ('ctrl','ko')]
names=arrays[0][0]
assert arrays[1][0]==names
freq=Counter(names)
unique=np.array([freq[n]==1 and bool(n) for n in names])
rows=[]
for need in [2,3]:
    use=(hits(keys['exc'])>=need)&(ng==1)&(d>=500)
    arm=a[use]
    flags=[x[g][use]>0 for g in keys['exc'].split()]+[hits(s)[use]>0 for s in ['PROX1','WFS1','GRIK4','DCX SOX11','CALB1']]
    level=np.searchsorted(np.quantile(d[use],np.arange(1,10)/10),d[use],side='right')
    k=np.unique(np.column_stack([level,*flags]),axis=0,return_inverse=True)[1].ravel()
    sizes=np.bincount(k*2+arm,minlength=2*(max(k)+1)).reshape(-1,2)
    wt=np.zeros(len(d))
    wt[use]=sizes.min(1)[k]/sizes[k,arm]
    def grouped(i):
        _,g,c,u=arrays[i]
        w=wt[a==i][c]
        cp=1e6*w*u/d[a==i][c]
        return [np.bincount(g,weights=s,minlength=len(names))/sum(wt[a==i]) for s in (cp,w)]
    (v0,f0),(v1,f1)=map(grouped,[0,1])
    mean=(v0+v1)/2
    detect=(f0+f1)/2
    valid=unique&(v0>0)&(v1>0)
    ratio=np.divide(v1,v0,out=np.full_like(v1,np.nan),where=valid)
    candidates=np.where(valid&(~np.isin(names,targets)))[0]
    for g in targets:
        if freq[g]!=1:continue
        j=names.index(g)
        if not valid[j]:continue
        for match in ['mean','both']:
            dist=np.log(mean[candidates]/mean[j])**2
            if match=='both':dist+=np.log(detect[candidates]/detect[j])**2
            order=candidates[np.argsort(dist,kind='stable')]
            for count in [100,300,600]:
                ids=order[:count]
                rows.append([need,g,match,count,v0[j],v1[j],ratio[j],detect[j],np.median(ratio[ids]),int((ratio[ids]<=ratio[j]).sum()),int((ratio[ids]>=ratio[j]).sum()),min(mean[ids])/mean[j],max(mean[ids])/mean[j]])
save(out/'cycle64_neighbors.tsv','hits gene match n wt_cpm ko_cpm ratio avg_detection neighbor_median le ge low_expression_ratio high_expression_ratio',rows)
relay.GENES=targets
relay.REFS=['raw','SYN1 SNAP25 SYT1 MAP2','CS MDH2 OGDH SDHA IDH2','VDAC1 TOMM20 TOMM40 TIMM23 TIMM50']
with TemporaryDirectory(dir=out) as folder:
    relay.tissue(paths,Path(folder))
    (Path(folder)/'relay_tissue.tsv').replace(out/'cycle64_tissue.tsv')
