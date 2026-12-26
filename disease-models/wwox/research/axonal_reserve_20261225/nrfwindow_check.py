"""Sensitivity to exclusion of glial and precursor-like profiles in the four H9 libraries."""
from pathlib import Path
import tempfile
import csv
import argparse
import numpy as np
from nrfwindow import h9,stage,PANEL,save

GLIA='GFAP SLC1A3 AQP4 SOX9 HEPACAM ALDH1L1'.split()
PRE='MKI67 PAX6 SOX2 VIM HES1'.split()
NEUR='SNAP25 MAP2 SYN1 SYT1 RBFOX3'.split()
EXTRA='FOS JUN EGR1 ATF3 DDIT3 HSPA1A HSPB1 HIF1A LDHA'.split()


def main(path,out):
    old=stage.GENES,h9.GENES
    try:
        stage.GENES=h9.GENES=sorted(set(stage.GENES+PANEL+GLIA+PRE+NEUR+EXTRA))
        data={i:h9.read(path,i) for i in [1,5]}
        rows=[]
        for option in ('exclude','strict','none'):
            def subset(folder,i):
                x,depth,lib=data[i]
                score=lambda genes:sum(x[g]>0 for g in genes)
                gate=(score(GLIA)<2)&(score(PRE)<2)
                if option=='strict':gate=gate&(score(NEUR)>=3)&(score(GLIA)==0)
                if option=='none':gate=depth>0
                return {g:v[gate] for g,v in x.items()},depth[gate],lib[gate]
            with tempfile.TemporaryDirectory() as tmp:
                stage.contrast(path,Path(tmp),subset,'out.tsv')
                with (Path(tmp)/'out.tsv').open() as f:
                    table=list(csv.DictReader(f,delimiter='\t'))
            for tag in ['GAD','VGLUT']:
                for g in sorted(set(PANEL+EXTRA+NEUR+PRE+GLIA)):
                    sel=[r for r in table if r['gate']==tag and r['method']=='identity' and r['gene']==g]
                    if not sel:continue
                    assert [int(r['library']) for r in sel]==[1,2,3,4]
                    t=[float(r['per_10000']) for r in sel]
                    h=[float(r['detected_weight']) for r in sel]
                    rows.append([option,tag,g,sel[0]['support'],*h,*t,sum(t[:2])/sum(t[2:]) if sum(t[2:]) else 'NA'])
        save(out/'nrfwindow_check.tsv','mode gate gene n_each detect1 detect2 detect3 detect4 early1 early2 late1 late2 early_over_late',rows)
    finally:
        stage.GENES,h9.GENES=old


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('age',type=Path)
    p.add_argument('out',type=Path)
    args=p.parse_args()
    main(args.age,args.out)
