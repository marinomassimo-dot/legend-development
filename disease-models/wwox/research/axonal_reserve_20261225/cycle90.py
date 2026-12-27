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
    genes='P2RX7 P2RX4 PANX1 ABCC1 GPX1 SLC7A11 TXNRD1 GSR GCLM GCLC GSS AIF1 C1QA P2RY12 CX3CR1 TMEM119 SLC1A2 GJA1 ATP1A2'.split()
    astrostate.PANEL=sorted(set(astrostate.PANEL+genes))
    _,paths,*rest=astrostate.read()
    relay.GENES=genes
    relay.REFS=list(dict.fromkeys(panel.PANELS+['GAD1 GAD2','SYN1 SNAP25 SYT1 MAP2','P2RX4','GSR','SLC7A11','AIF1 C1QA','CX3CR1 P2RY12 TMEM119','SLC1A2','GCLC','ABCC1','AQP4 ALDH1L1 SOX9 HEPACAM']))
    panel.TESTS={'PANX1':'SYN1 SNAP25 SYT1 MAP2','ABCC1':'SYN1 SNAP25 SYT1 MAP2','P2RX7':'P2RX4','P2RX4':'AIF1 C1QA','SLC7A11':'GSR','TXNRD1':'GSR','GPX1':'GSR'}
    with TemporaryDirectory(dir=out) as folder:
        tmp=Path(folder)
        relay.tissue(paths,tmp)
        (tmp/'relay_tissue.tsv').replace(out/'cycle90_bulk.tsv')
        panel.permutations(paths,tmp)
        (tmp/'reserve_randomization.tsv').replace(out/'cycle90_assignments.tsv')
    with (out/'cycle90_bulk.tsv').open() as source:
        tab={(r['study'],r['gene'],r['reference']):r for r in csv.DictReader(source,delimiter='\t')
             if r['control_prefix'] in ('S_Ctrl_','CRTX_S_Ctrl_','cwt')}
    with (out/'cycle90_assignments.tsv').open() as source:
        for r in csv.DictReader(source,delimiter='\t'):
            if r['fold']=='NA':continue
            assert tab[r['study'],r['gene'],r['reference']]['fold']==r['fold']
