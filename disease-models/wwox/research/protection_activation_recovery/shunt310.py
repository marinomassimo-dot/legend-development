"""Illustrative threshold occupancy on a passive membrane. Run shunt310.py OUT.
This is a sanity check on polarity, not an estimate of spiking or an intervention response.
"""
from pathlib import Path
from itertools import product
import sys
import numpy as np
from scipy.special import ndtr
from interaction249 import dump

def main(out):
    rows=[]
    for i,e,s,r in product([0.,.25,.5,.75],[.33,.6,.8,1.05],[.3,.5],[0.,.5,1.]):
        for g in [0.,.1,.25,.5,1.,2.,4.,8.]:
            # r = correlation time / (correlation time + unshunted membrane time).
            mu=(i+e*g)/(1+g)
            sd=s/np.sqrt((1+g)*(1+r*g))
            h=(mu-1)/sd
            np.testing.assert_allclose(h,(i-1+(e-1)*g)*np.sqrt((1+r*g)/(1+g))/s,atol=1e-12)
            slope=(e-1+(1-i)*(1-r)/2)/s
            prob=ndtr(h)
            rows.append([i,e,s,r,g,mu,sd,prob,prob-ndtr((i-1)/s),slope])
    dump(out/'shunt310.tsv','drive reversal noise correlation conductance mean sd occupancy delta_occupancy initial_z_slope',rows)
if __name__=='__main__':main(Path(sys.argv[1]))
