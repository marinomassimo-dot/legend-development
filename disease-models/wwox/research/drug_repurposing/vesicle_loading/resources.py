"""Supply, coupling and alternative substrate routes. Map only unambiguous features."""
from panels import *
resources='Slc1a1 Slc6a1 Slc38a1 Slc38a2 Gls Glul Gad1 Gad2 Slc32a1 Abat Aldh5a1 Glud1 Oat Got1 Got2 Gpt2 Gls2 Slc25a22 Pdxk Pdxp Pnpo Plpbp Slc16a7 Slc2a3 Hk1 Pgk1 Pkm Mpc1 Mpc2 Pdha1 Pdk2 Ckb Ckmt1 Slc6a8 Sv2a Vamp2 Syt1 Atp6v0a1 Atp6v0c Atp6v1a Clcn3 Clcn4 Dnm1 Synj1'.split()
extra=sorted(set(resources)-set(genes))
if __name__=='__main__':
    import sys,json
    from pathlib import Path
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'axonal_reserve_20261225'))
    from fetch import get
    p=Path(sys.argv[1]);idx=json.loads((p/'index.json').read_text())
    for g in extra:
        if g not in idx:print('absent',g);continue
        get(p,g+'.bin','exprMatrix.bin',idx[g])
