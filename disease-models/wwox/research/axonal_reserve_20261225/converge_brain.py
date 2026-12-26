"""Brain of a Nadk2 mutant. Check the specificity of a proposed compensatory Nnt rise."""
from pathlib import Path
import argparse
from pv_transfer import save
import alternative

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['external','out']:
        p.add_argument(key,type=Path)
    a=p.parse_args()
    meta,archive,*_=alternative.inputs(a.external)
    alternative.NAMES='NNT NADK2 NADK IDH2 SLC25A51 SIRT3 GCLC GCLM GSS GSR RPIA PRPS1 PRPS2 NAMPT NMRK1 NMNAT2 PGD MECR LIAS DLAT PDHA1 NDUFS1 SDHA TOMM20'.split()
    data=list(alternative.animal(meta,archive))
    save(a.out/'converge_brain.tsv','series arm reference mutant_n ref_n unit gene mutant control fold min max',data)
