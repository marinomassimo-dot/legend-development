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
    genes='TIMP1 TIMP2 MMP2 MMP9 ADAMTSL3 ACAN BCAN HAPLN1 HAPLN4 HAS3 TNR PVALB GAD1 GAD2 GCLC GCLM GSS GPX1 SLC23A2 PGK1 SLC2A1 SLC2A3 SLC16A7 GPHN'.split()
    astrostate.PANEL=sorted(set(astrostate.PANEL+genes))
    _,paths,*rest=astrostate.read()
    relay.GENES=genes
    relay.REFS=panel.PANELS+['GAD1 GAD2','ACAN','BCAN','PVALB']
    panel.TESTS={k:'SYN1 SNAP25 SYT1 MAP2' for k in genes}
    with TemporaryDirectory(dir=out) as folder:
        tmp=Path(folder)
        relay.tissue(paths,tmp)
        (tmp/'relay_tissue.tsv').replace(out/'cycle56_bulk.tsv')
        panel.permutations(paths,tmp)
        (tmp/'reserve_randomization.tsv').replace(out/'cycle56_assignments.tsv')
    with (out/'cycle56_bulk.tsv').open() as source:
        tab={(r['study'],r['gene'],r['reference']):r for r in csv.DictReader(source,delimiter='\t')
             if r['control_prefix'] in ('S_Ctrl_','CRTX_S_Ctrl_','cwt')}
    with (out/'cycle56_assignments.tsv').open() as source:
        for r in csv.DictReader(source,delimiter='\t'):
            assert tab[r['study'],r['gene'],r['reference']]['fold']==r['fold']
