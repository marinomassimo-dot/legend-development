"""Look for a comparable transfer constraint in the WWOX datasets."""
from pathlib import Path
import argparse
from ascshift import panel,scales
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['cache','out']:p.add_argument(key,type=Path)
    a=p.parse_args()
    panel(a.cache,a.out,Path(__file__))
    pairs=[(g,d) for g in ['TKT','TALDO1','RPIA','RPE'] for d in ['PGD','SLC2A1','GPI1','GPI','PKM']]
    scales(a.out,'carbon_return',pairs)
