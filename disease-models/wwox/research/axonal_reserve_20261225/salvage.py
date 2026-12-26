"""Use the existing public P17 contrasts to challenge precursor routing."""
from pathlib import Path
import tempfile
import argparse
import pv_transfer

GENES=('NAMPT NMNAT2 NMNAT1 NMNAT3 NMRK1 NMRK2 PNP SLC29A1 SLC29A2 SLC29A3 '
       'SLC25A51 SIRT3 MPC1 MPC2 SLC16A7 NADK2 CD38 CKB CKMT1 GPD2 NAPRT QPRT NADSYN1').split()


def main(out):
    original=pv_transfer.PANEL
    try:
        pv_transfer.PANEL=GENES
        with tempfile.TemporaryDirectory() as work:
            folder=Path(work)
            pv_transfer.main(folder)
            for name in ['bulk','nuclei']:
                (out/('salvage_'+name+'.tsv')).write_bytes((folder/('pv_'+name+'.tsv')).read_bytes())
    finally:
        pv_transfer.PANEL=original


if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('out',type=Path)
    main(args.parse_args().out)
