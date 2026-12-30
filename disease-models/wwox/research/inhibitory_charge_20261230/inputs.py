"""Public UCSC processed study. Download only named features. python3 inputs.py CACHE > mosaic.sha256"""
from pathlib import Path
import sys
src=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(src/'evoked_recovery_20261229'))
import orthogonal
genes='Wwox Nptn Bsg Atp2b1 Atp2b2 Atp2b3 Atp2b4 Slc12a5 Slc12a2 Gabra1 Gabra2 Gabrg2 Gphn Kcnc1 Kcnc2 Gabbr1 Gabbr2 Kctd12 Kctd16 Nlgn2 Wnk1 Oxsr1 Stk39 Syt1 Snap25 Gria1 Gria2 Grin1'.split()
if __name__=='__main__':
    d=Path(sys.argv[1])
    orthogonal.targets=genes
    orthogonal.download(d)
    for k in ('guideUMIs','num_guides'):orthogonal.get(d,k+'.gz','metaFields/'+k+'.bin.gz')
