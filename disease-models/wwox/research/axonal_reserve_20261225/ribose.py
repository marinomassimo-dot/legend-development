"""Availability of routes to NMN and NAD across public WWOX models."""
from pathlib import Path
import argparse
from ascshift import panel,scales
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['cache','out']:p.add_argument(key,type=Path)
    a=p.parse_args()
    panel(a.cache,a.out,Path(__file__))
    pairs=[(g,d) for g in ['RPIA','PRPS1','PRPS2','NAMPT','NMRK1','NMRK2','NMNAT2'] for d in ['PGD','TKT','NAMPT','NMNAT2','SARM1'] if g!=d]
    scales(a.out,'ribose',pairs)
