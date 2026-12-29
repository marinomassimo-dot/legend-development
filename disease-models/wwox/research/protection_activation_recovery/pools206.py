"""One pool per group, no cell-level hypothesis testing. Run from repository root.
python3 path/to/pools206.py OUTPUT
"""
from subunit204 import *
import glial201 as nuclei
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
genes='Pank1 Pank2 Pank3 Pcca Pccb Mccc1 Mccc2 Hlcs Slc5a6 Btd Wwox'.upper().split()
if __name__=='__main__':
    nuclei.targets=genes
    nuclei.save=save
    nuclei.compare(*nuclei.extract(),Path(sys.argv[1]))
