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
    genes='SLC23A2 SLC2A1 SLC2A3 SLC1A2 SLC1A3 SLC1A1 SLC16A7 MPC1 ATP1A3 ATP1A2 GSR GCLC GCLM GSS GLRX TXNRD1 G6PD G6PDX PGD'.split()
    astrostate.PANEL=sorted(set(astrostate.PANEL+genes))
    _,paths,*rest=astrostate.read()
    relay.GENES=genes
    relay.REFS=panel.PANELS+['GAD1 GAD2','MDH2 OGDH SDHA NDUFS1','CS VDAC1 TOMM20','GSR','SLC1A1','SLC2A1 SLC2A3','SLC2A3','SLC2A1','ATP1A2','SLC1A2','GCLC','G6PDX','G6PD']
    panel.TESTS={'SLC23A2':'SLC2A1 SLC2A3','GCLM':'GCLC','SLC1A2':'ATP1A2','GSR':'GCLC','TXNRD1':'GSR'}
    with TemporaryDirectory(dir=out) as folder:
        tmp=Path(folder)
        relay.tissue(paths,tmp)
        (tmp/'relay_tissue.tsv').replace(out/'cycle80_bulk.tsv')
        panel.permutations(paths,tmp)
        (tmp/'reserve_randomization.tsv').replace(out/'cycle80_assignments.tsv')
    with (out/'cycle80_bulk.tsv').open() as source:
        tab={(r['study'],r['gene'],r['reference']):r for r in csv.DictReader(source,delimiter='\t')
             if r['control_prefix'] in ('S_Ctrl_','CRTX_S_Ctrl_','cwt')}
    with (out/'cycle80_assignments.tsv').open() as source:
        for r in csv.DictReader(source,delimiter='\t'):
            assert tab[r['study'],r['gene'],r['reference']]['fold']==r['fold']
