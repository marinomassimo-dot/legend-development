"""One-sided minimum share outside a fixed stock of unchanged reference detections.
No assumption of common sampling weights is verified in the underlying figure.
"""
from pathlib import Path
from links import read,save
from itertools import product
import sys
def main(d,o):
 cdf=read(d/'cdf.tsv')
 rows=[]
 for t in cdf:
    a,b=map(float,(t['ctrl_small'],t['ko_small']))
    for q in (0.25,0.35,0.45,0.50,0.60,0.70,0.80,8.4/10.3,0.90,1.00):
        def minimum(x,y):return max(0,y-x/q)
        limits=[minimum((int(t['ctrl_ymax'])+2-u)/(v-u),(int(t['ko_ymin'])-2-u)/(v-u))for u,v in product((503,507),(640,644))]
        rows.append([t['level'],t['x'],t['magnitude_pA'],q,a,b,minimum(a,b),min(limits)])
 save(o/'bounds.tsv','level x magnitude_pA q ref_small loss_small changed_min wide_min',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
