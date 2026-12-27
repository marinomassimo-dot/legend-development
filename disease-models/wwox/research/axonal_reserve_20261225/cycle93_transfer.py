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
    genes='NMNAT1 NMNAT2 NMNAT3 NAMPT SARM1 SLC29A1 SLC29A2 ADORA1 ADK ADA NT5E ENTPD1 NMRK1 SLC16A7 MPC1 SLC6A8'.split()
    astrostate.PANEL=sorted(set(astrostate.PANEL+genes))
    _,paths,*rest=astrostate.read()
    relay.GENES=genes
    relay.REFS=list(dict.fromkeys(panel.PANELS+['GAD1 GAD2','SYN1 SNAP25 SYT1 MAP2','NAMPT','NMNAT2','NMNAT1','SLC29A2','SARM1','ADORA1']))
    panel.TESTS={'NMNAT2':'NAMPT','SLC29A1':'SLC29A2','SARM1':'NMNAT2','ADK':'ADORA1'}
    with TemporaryDirectory(dir=out) as folder:
        tmp=Path(folder)
        relay.tissue(paths,tmp)
        (tmp/'relay_tissue.tsv').replace(out/'cycle93_bulk.tsv')
        panel.permutations(paths,tmp)
        (tmp/'reserve_randomization.tsv').replace(out/'cycle93_assignments.tsv')
    with (out/'cycle93_bulk.tsv').open() as source:
        tab={(r['study'],r['gene'],r['reference']):r for r in csv.DictReader(source,delimiter='\t')
             if r['control_prefix'] in ('S_Ctrl_','CRTX_S_Ctrl_','cwt')}
    with (out/'cycle93_assignments.tsv').open() as source:
        for r in csv.DictReader(source,delimiter='\t'):
            if r['fold']=='NA':continue
            assert tab[r['study'],r['gene'],r['reference']]['fold']==r['fold']
