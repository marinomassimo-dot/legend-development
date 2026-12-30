"""Public UCSC processed features and panel definitions for vesicle comparisons."""
import sys,os,hashlib
from pathlib import Path
import numpy as np
root=Path(os.environ.get('LEGEND_ROOT',Path(__file__).resolve().parents[4]))
sys.path.insert(0,str(root/'disease-models/wwox/research/evoked_recovery_20261229'))
import orthogonal as o
pump='Atp6v0a1 Atp6v1a Atp6v1b2 Atp6v0c'.split()
retrieve='Dnm1 Synj1 Sh3gl2 Cltc Ap2m1'.split()
sv='Syp Sv2a Vamp2 Syn1'.split()
genes=['Wwox','Gad1','Gad2','Slc32a1','Nmnat2','Snap25','Syt1']+pump+retrieve+sv
o.targets[:]=genes
import mosaic_contrast as m
def load(d):
    o.download(d)
    p=Path(__file__).with_name('ucsc.sha256')
    if p.exists():
        for l in p.read_text().splitlines():
            h,n=l.split()
            assert hashlib.sha256((d/n).read_bytes()).hexdigest()==h,n
    return m.data(d)
if __name__=='__main__':
    d=Path(sys.argv[1])
    o.download(d)
    with open('ucsc.sha256','w') as f:
        for n in genes:
            q=d/(n+'.bin')
            print(hashlib.sha256(q.read_bytes()).hexdigest(),q.name,file=f)
