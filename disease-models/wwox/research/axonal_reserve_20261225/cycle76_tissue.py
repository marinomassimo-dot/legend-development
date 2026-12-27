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
    genes='NNT IDH2 NADK2 GSR GCLC GCLM GSS SLC1A1 SLC25A51 SIRT3 MPC1 SLC6A8 GATM GAMT SLC22A15 AIFM2'.split()
    astrostate.PANEL=sorted(set(astrostate.PANEL+genes))
    _,paths,*rest=astrostate.read()
    relay.GENES=genes
    relay.REFS=panel.PANELS+['GAD1 GAD2','MDH2 OGDH SDHA NDUFS1','CS VDAC1 TOMM20','GSR','SLC1A1']
    panel.TESTS={k:'SYN1 SNAP25 SYT1 MAP2' for k in genes}
    with TemporaryDirectory(dir=out) as folder:
        tmp=Path(folder)
        relay.tissue(paths,tmp)
        (tmp/'relay_tissue.tsv').replace(out/'cycle76_bulk.tsv')
        panel.permutations(paths,tmp)
        (tmp/'reserve_randomization.tsv').replace(out/'cycle76_assignments.tsv')
    with (out/'cycle76_bulk.tsv').open() as source:
        tab={(r['study'],r['gene'],r['reference']):r for r in csv.DictReader(source,delimiter='\t')
             if r['control_prefix'] in ('S_Ctrl_','CRTX_S_Ctrl_','cwt')}
    with (out/'cycle76_assignments.tsv').open() as source:
        for r in csv.DictReader(source,delimiter='\t'):
            assert tab[r['study'],r['gene'],r['reference']]['fold']==r['fold']
