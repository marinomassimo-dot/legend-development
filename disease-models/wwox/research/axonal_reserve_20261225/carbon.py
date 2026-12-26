"""Small-range extension of the astrocyte study. Requires the shared sfn_blocks reader."""
from pathlib import Path
import argparse, tempfile, shutil
import sfn_blocks as s
import sfn

GENES=('Pgd G6pdx Gsr Slc7a11 Nqo1 Ppia Tbp Rplp0 '
       'Tkt Taldo1 Rpia Rpe Gpi1 Pfkl Pfkp Fbp1 Fbp2 Slc2a1 Slc2a3 '
       'Slc25a19 Tpk1 Slc19a2 Slc19a3 Pdp1 Pdk2 Mpc1 Txnrd1 Gsto1 Gsto2').split()


def read(cache,out,chip):
    before=s.GENES
    try:
        s.GENES=GENES
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp)
            s.run(cache,tmp,chip)
            for x in tmp.glob('sfn_*.tsv'):
                shutil.copyfile(x,out/x.name.replace('sfn_','carbon_'))
    finally:
        s.GENES=before


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cache',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('--chip',action='store_true')
    a=p.parse_args()
    read(a.cache,a.out,a.chip)
