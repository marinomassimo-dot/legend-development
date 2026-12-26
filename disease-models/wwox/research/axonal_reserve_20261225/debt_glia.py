"""Targeted cross-check of NAD consumption and intercellular support in the existing glial SFN source."""
import argparse
from pathlib import Path
import tempfile
import shutil
import carbon
import carbon_check

GENES=('Nadk Nadk2 Nnt Nampt Cd38 Parp1 Sarm1 Nmnat2 Gja1 Sirt3 Slc25a51 Slc16a1 '
       'Hk1 Hk2 Hk3 Pfkfb3 Slc2a1 Slc2a3 Gclc Gclm Pgd Slc7a11 Gsr Nqo1 Ppia Tbp Rplp0 G6pdx Tkt Taldo1 Rpe Rpia').split()

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['cache','out']:
        p.add_argument(key,type=Path)
    a=p.parse_args()
    carbon.GENES=carbon_check.GENES=GENES
    with tempfile.TemporaryDirectory() as work:
        tmp=Path(work)
        for chip in [False,True]:
            carbon.read(a.cache,tmp,chip)
        carbon_check.analyse(a.cache,tmp)
        for f in sorted(tmp.glob('carbon_*.tsv')):
            shutil.copyfile(f,a.out/f.name.replace('carbon_','debt_glia_'))
