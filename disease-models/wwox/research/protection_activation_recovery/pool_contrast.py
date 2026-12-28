"""Descriptive decomposition of previously reported visual read-offs only."""
import math,sys
from pathlib import Path
from itertools import product
from activity import save

def run(out):
    arms={'sham':(28,.08),'injury':(8.2,.28),'NAC':(21.5,.19),'SFN':(18.1,.23),'joint':(27.4,.15)}
    def share(g,o,p,q):
        return math.log(g/p)/(math.log(g/p)+math.log(q/o))
    g,o=arms['joint']
    rows=[]
    for arm,(p,q) in arms.items():
        s=[share(g+a,o+b,p+c,q+d) for a,b,c,d in product([-.5,.5],[-.01,.01],[-.5,.5],[-.01,.01])] if arm not in ('joint','sham') else []
        rows.append([arm,p,q,p+2*q,2*q/(p+2*q),q/p,share(g,o,p,q) if s else 'NA',min(s,default='NA'),max(s,default='NA')])
    save(out/'pool_contrast.tsv','arm reduced disulfide equivalents oxidized_fraction ratio share_from_reduced low high',rows)

if __name__=='__main__':
    run(Path(sys.argv[1]))
