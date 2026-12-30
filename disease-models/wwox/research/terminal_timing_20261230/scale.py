"""Linear sensitivity illustrations. No fit to Wwox protein or current measurements."""
from pathlib import Path
from links import read,save
import sys
def run(d,o):
 rows=[]
 for t in read(d/'boundary.tsv'):
    if t['gene']!='Snap25':continue
    u,v=float(t['WT'])/100,float(t['P47T'])/100
    for name,r in [('equal',1),('EPSC_example',80/134),('zero_a',0)]:
        fold=(v+(1-v)*r)/(u+(1-u)*r)
        rows.append([t['metric'],t['order'],t['quality'],name,r,fold,100*(fold-1)])
 save(o/'scale.tsv','boundary order quality model a_over_b ratio change_percent',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
