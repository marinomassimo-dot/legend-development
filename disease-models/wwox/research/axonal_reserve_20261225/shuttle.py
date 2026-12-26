"""Exploratory transport and redox contrast on the same public models as downstream.py."""
from pathlib import Path
import argparse
import downstream
from pv_transfer import save

PANELS = {
    'mas': 'SLC25A12 SLC25A11 GOT1 GOT2 MDH1 MDH2',
    'companion': 'SLC25A13 LDHA LDHB GPD1 GPD2',
    'fuel': 'MPC1 MPC2 PDHA1 SLC16A1 SLC16A3 SLC16A7 BSG EMB',
    'nad': 'NAMPT NMNAT2 SLC25A51 SIRT3 SARM1',
    'mito': 'SDHA VDAC1 TOMM20 NDUFS1',
    'neuronal': 'SYN1 SNAP25 SYT1 MAP2'
}

def main(out):
    original=downstream.SECTIONS
    try:
        downstream.SECTIONS=PANELS
        data=downstream.collect()
    finally:
        downstream.SECTIONS=original
    save(out/'shuttle.tsv','source gene symbol fold center mitochondrial_ref neuronal_ref ctrl_umi loss_umi',data)
    rows=[]
    for src in sorted({r[0] for r in data}):
        section={r[1]:r for r in data if r[0]==src}
        genes=PANELS['mas'].split()
        def relative(g,h):
            return section[g][3]/section[h][3] if g in section and h in section else 'NA'
        observed=[section[g][5] for g in genes if g in section and section[g][5]!='NA']
        rows.append([src,len(observed),downstream.gm(observed) if len(observed)==6 else 'NA',
                     sum(x<1 for x in observed),relative('MPC1','SLC25A12'),relative('MPC1','MPC2'),
                     relative('LDHB','LDHA'),relative('GPD2','GPD1')])
    save(out/'shuttle_pairs.tsv','source mas_detected mas_relative_to_mito mas_below_mito MPC1_over_SLC25A12 MPC1_over_MPC2 LDHB_over_LDHA GPD2_over_GPD1',rows)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out',type=Path)
    main(parser.parse_args().out)
