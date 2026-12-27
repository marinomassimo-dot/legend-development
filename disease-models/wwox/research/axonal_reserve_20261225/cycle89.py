"""Evaluate transfer to regional P47T and separate seizure datasets. Same inputs as cycle 60."""
from pathlib import Path
import numpy as np
from pv_transfer import save
import transition
import sys,hashlib
p1,p2,out=map(Path,sys.argv[1:4])
for s in Path(__file__).with_name('transition.sha256').read_text().splitlines():
    sha,name=s.split()
    root=p1 if name.startswith('GSE215425') else p2
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==sha
transition.PANEL='P2rx7 P2rx4 Panx1 Gsr Txnrd1 Gpx1 Gclm Gclc Gss Slc1a1 Slc1a2 Slc7a11 Atp1a2 Gja1 Abcc1 Cx3cr1 P2ry12 Tmem119 C1qa Aif1 Mbp Mog Plp1 Selenop Lrp8 Gad1 Gad2 Pvalb Syn1 Snap25 Syt1 Map2 Slc16a7 Mpc1 Ckb Nampt'.split()
ids={}
rows=[]
for series in ['GSE215425','GSE241219','GSE319769']:
    for time,y,loss,lookup,sex in transition.read(p1 if series=='GSE215425' else p2,series,ids):
        l=np.log2(y[y.min(1)>0])
        offset=np.log2(np.median(2**(l-l.mean(1,keepdims=True)),axis=0))
        v={g:np.log2(y[i])-offset for g,i in lookup.items() if y[i].min()>0}
        for g in ['P2rx7','Panx1','Abcc1','Gpx1','Txnrd1','Slc7a11']:
            for ref in ['Cx3cr1 P2ry12 Tmem119','Mbp Mog Plp1','Aif1 C1qa','Syn1 Snap25 Syt1 Map2','Gsr','P2rx4']:
                if g in v and all(x in v for x in ref.split()):
                    v[g+'_over_'+ref.replace(' ','_')]=v[g]-np.mean([v[x] for x in ref.split()],axis=0)
        for g,x in v.items():
            def estimate(mask):
                sets=[mask]
                if series=='GSE215425':
                    sets=[mask&(sex==s) for s in ['M','F']]
                if any(not (a&loss).any() or not (a&~loss).any() for a in sets):return np.nan
                return 2**np.mean([x[a&loss].mean()-x[a&~loss].mean() for a in sets])
            ratios=[estimate(np.arange(len(x))!=i) for i in range(len(x))]
            rows.append([series,time,g,sum(~loss),sum(loss),estimate(np.ones_like(loss)),sum(np.isfinite(ratios)),np.nanmin(ratios),np.nanmax(ratios)])
save(out/'cycle89_regions.tsv','series time gene n_baseline n_challenge ratio n_finite omit_min omit_max',rows)
