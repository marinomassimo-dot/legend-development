"""Cross-check selected mechanisms in the same three public tissue series as review 25."""
import sys
import csv
from pathlib import Path
from tempfile import TemporaryDirectory
import reserve_panel as panel
import astrostate
import relay

if __name__=='__main__':
    out=Path(sys.argv[1])
    genes='GPX1 GPX4 GCLC GCLM GSS GSR GLRX2 TXNRD2 SOD2 PRDX3 SLC25A39 SLC25A40 CKB CKMT1 CKMT1A CKMT1B SLC12A5 SLC12A2 ATP1A3 GPHN GABRG2 NETO2 WNK1 OXSR1 STK39 SLC1A1 SLC7A11 NFE2L2 HMOX1 NQO1 KEAP1'.split()
    astrostate.PANEL=sorted(set(astrostate.PANEL+genes))
    _,paths,*rest=astrostate.read()
    relay.GENES=genes
    relay.REFS=panel.PANELS+['SOD2','PRDX3','GPX4','SLC12A5']
    panel.TESTS={k:'SYN1 SNAP25 SYT1 MAP2' for k in genes}
    with TemporaryDirectory(dir=out) as folder:
        tmp=Path(folder)
        relay.tissue(paths,tmp)
        (tmp/'relay_tissue.tsv').replace(out/'bridge_bulk.tsv')
        panel.permutations(paths,tmp)
        (tmp/'reserve_randomization.tsv').replace(out/'bridge_assignments.tsv')
    with (out/'bridge_bulk.tsv').open() as source:
        tab={(r['study'],r['gene'],r['reference']):r for r in csv.DictReader(source,delimiter='\t')
             if r['control_prefix'] in ('S_Ctrl_','CRTX_S_Ctrl_','cwt')}
    with (out/'bridge_assignments.tsv').open() as source:
        for r in csv.DictReader(source,delimiter='\t'):
            assert tab[r['study'],r['gene'],r['reference']]['fold']==r['fold']
