"""Exploratory compartment check for TPP availability and client enzymes."""
import argparse
from pathlib import Path
from ascshift import panel,scales
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['cache','out']:p.add_argument(key,type=Path)
    a=p.parse_args()
    panel(a.cache,a.out,Path(__file__))
    pairs=[(g,d) for g in ['TPK1','SLC25A19','SLC19A2','SLC19A3'] for d in ['PDHA1','OGDH','DLAT','DLD','TKT','SDHA','PGD']]
    scales(a.out,'cofactor',pairs)
