"""A conditional aliasing example. Independent pH exposures are averaged in indicator space.
Parameters from Figs 6 and 3 of PMIDs 31964719 and 34774503, not fitted to mouse data.
"""
from pathlib import Path
import math,sys
from itertools import product
from interaction249 import dump
def calc(out):
    rows=[]
    for base,duration,events,footprint,minimum in product((7,7.3,7.4),(50,400),(15,16),(.01,.1,1.),(5.5,6.5)):
        occ=lambda ph:1/(1+10**(7.11-ph))
        inv=lambda y:7.11+math.log10(y/(1-y))
        frac=duration*events*footprint/39000
        # Find a background value yielding an apparent +0.01 excursion.
        other=(occ(base+.01)-frac*occ(minimum))/(1-frac)
        bg=inv(other) if 0<other<1 else math.nan
        if math.isfinite(bg):assert abs(inv(frac*occ(minimum)+(1-frac)*occ(bg))-base-.01)<1.e-10
        uncorrected=inv(frac*occ(minimum)+(1-frac)*occ(base+.01))-base
        rows.append([base,duration,events,footprint,minimum,frac,bg-base,uncorrected])
    dump(out/'average258.tsv','base pulse_us events_in_39ms active_fraction acid_level effective_fraction background_for_apparent_plus001 apparent_with_background_plus001',rows)
if __name__=='__main__':calc(Path(sys.argv[1]))
