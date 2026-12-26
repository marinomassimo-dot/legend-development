"""Public aggregate RNA sensitivity on uptake, carrier and recycling markers."""
import argparse
import csv
from pathlib import Path
import tempfile
import numpy as np
from pv_transfer import save
import idh1
import idh1_screen
import redox_fork

PINS = Path(__file__).with_suffix('.sha256')
GENES = [s.split()[1][:-4] for s in PINS.read_text().splitlines()]


def summarise(directory,out):
    old=idh1.GENES,idh1_screen.PINS
    base=redox_fork.PANEL
    try:
        idh1.GENES,idh1_screen.PINS = GENES,PINS
        a,m,d,x=idh1.extract(directory)
        rows=[]
        for n,q in [(1,None),(5,None),(10,None),(5,'num_genes'),(5,'guideUMIs')]:
            _,_,w=idh1.weights(a,m,d,n,q)
            act=w>0
            k=np.unique(m['lit'][act],return_inverse=True)[1].ravel()*3+a[act]
            def total(v):
                return np.bincount(k,weights=(w*v)[act],minlength=3*len(set(m['lit'][act]))).reshape(-1,3)
            def fold(r):
                return np.divide(r[...,0:1],r[...,1:],out=np.full_like(r[...,1:],np.nan),where=r[...,1:]>0)
            for i,g in enumerate(GENES):
                r=total(x[:,i]*1e4/d)
                z=r.sum(0)
                om=fold(z-r)
                metrics=[*fold(z),*om.min(0),*om.max(0),*fold(total(x[:,i]>0).sum(0))]
                nraw=[int(x[act&(a==j),i].sum()) for j in range(3)]
                rows.append([n,q or 'depth',g,int(round(sum(w[a==0]))),len(r),*nraw,
                             *[v if np.isfinite(v) else 'NA' for v in metrics]])
        save(out/'vitamin-ce_mosaic.tsv','bins condition gene weight litters guide_umi NT_umi safe_umi fold_NT fold_safe min_NT min_safe max_NT max_safe detect_NT detect_safe',rows)
        with tempfile.TemporaryDirectory() as tmp:
            t=Path(tmp)
            redox_fork.PANEL=[g.upper() for g in GENES]+['GPX4','LDHA']
            redox_fork.line(t)
            redox_fork.mouse(t)
            rows=[]
            with (t/'redox_fork_line.tsv').open() as f:
                for r in csv.DictReader(f,delimiter='\t'):
                    if r['denominator'] in ('CPM','syn'):
                        rows.append(['GSE156243','bulk',r['denominator'],r['gene'],r['fold'],r['omit_min'],r['omit_max'],'NA','NA'])
            with (t/'redox_fork_mouse.tsv').open() as f:
                for r in csv.DictReader(f,delimiter='\t'):
                    rows.append(['GSE158684',r['class'],r['mode'],r['gene'],r['fold'],'NA','NA',
                                 r['ctrl_UMI_support'],r['ko_UMI_support']])
            save(out/'vitamin-ce_transfer.tsv','source class reference gene fold min max ctrl_umi ko_umi',rows)
    finally:
        idh1.GENES,idh1_screen.PINS=old
        redox_fork.PANEL=base


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mosaic',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    summarise(args.mosaic,args.out)
