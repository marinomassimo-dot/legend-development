"""Illustrative bath-response interpolation from PMID 18003836 Figures 1B and 2.
No brain exposure prediction. Both fits come from non-thalamic preparations.
"""
from pathlib import Path
from statecell import save
import sys


def run(out):
    rows=[]
    for prep,k,h,cap in [('rat_sensory',6.5,.56,70.2),('human_clone',.00975,.60,69.9)]:
        def response(c):
            return cap/(1+(k/c)**h)
        for low,high in [(1,10),(10,100),(100,500),(400,500)]:
            x,y=response(low),response(high)
            rows.append([prep,k,h,cap,low,high,x,y,y-x])
    save(out/'headroom.tsv','preparation IC50_uM hill max_pct low_uM high_uM low_pct high_pct extra_pp',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
