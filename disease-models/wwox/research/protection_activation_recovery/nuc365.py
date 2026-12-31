"""Public P17 matched check, exact earlier coupling.py strata. Run from data checkout, OUT."""
from pathlib import Path
import tempfile,sys
import coupling as c
from coupling import astrostate

def run(out):
    panel='ABCC8 KCNJ11 TRPM4 KCNQ5 KCNB1 WWOX ACAN NPTX2'
    c.SETS[1]=('neural',panel,'','')
    astrostate.PANEL=sorted(set(astrostate.PANEL+panel.split()+'DCX SOX11 CALB1 PROX1 WFS1 GRIK4'.split()))
    r,paths,depth,x,arm=astrostate.read()
    assert all(g in x for g in panel.split())
    with tempfile.TemporaryDirectory()as q:
        c.neurons(r,depth,x,arm,Path(q))
        (out/'nuc365.tsv').write_bytes((Path(q)/'coupling_exc.tsv').read_bytes())
if __name__=='__main__':run(Path(sys.argv[1]))
