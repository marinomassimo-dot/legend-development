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
    genes='GPX1 GPX4 SELENOW SELENOH SELENOP SELENOM SELENOF SELENOK SELENOS SELENOT SELENOO TXNRD1 TXNRD2 PSTK SEPSECS SECISBP2 EEFSEC SEPHS2 SCLY LRP8 ACSL4 LPCAT3 AIFM2 GSR GCLC GCLM PRDX1 PRDX2 PRDX3 PRDX6 CAT CKB SLC12A5'.split()
    astrostate.PANEL=sorted(set(astrostate.PANEL+genes))
    _,paths,*rest=astrostate.read()
    relay.GENES=genes
    relay.REFS=panel.PANELS+['SOD2','PRDX3','GPX4','SLC12A5']
    panel.TESTS={k:'SYN1 SNAP25 SYT1 MAP2' for k in genes}
    with TemporaryDirectory(dir=out) as folder:
        tmp=Path(folder)
        relay.tissue(paths,tmp)
        (tmp/'relay_tissue.tsv').replace(out/'selenium_bulk.tsv')
        panel.permutations(paths,tmp)
        (tmp/'reserve_randomization.tsv').replace(out/'selenium_assignments.tsv')
    with (out/'selenium_bulk.tsv').open() as source:
        tab={(r['study'],r['gene'],r['reference']):r for r in csv.DictReader(source,delimiter='\t')
             if r['control_prefix'] in ('S_Ctrl_','CRTX_S_Ctrl_','cwt')}
    with (out/'selenium_assignments.tsv').open() as source:
        for r in csv.DictReader(source,delimiter='\t'):
            assert tab[r['study'],r['gene'],r['reference']]['fold']==r['fold']
