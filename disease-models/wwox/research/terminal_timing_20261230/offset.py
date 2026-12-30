"""Group-mean voltage scale, Bretón et al. Table 1. No individual gaps or spike prediction."""
from pathlib import Path
from links import save
import sys
data=[('WT',13,5,-79.25,-43.77,102.88,1.18,0.96),
      ('HT',15,6,-75.51,-40.30,143.26,2.04,1.24),
      ('KO',40,15,-73.62,-41.32,143.03,2.57,1.86)]
def main(o):
 z=[]
 for arm,c,n,v,t,r,s,b in data:
    z.append([arm,c,n,v,t,r,s,b,v+b,t-v,t-v-b,b/(t-v)])
 save(o/'offset.tsv','arm cells animals rest threshold input_resistance sag rebound rest_plus_rebound resting_gap offset_gap closure_fraction',z)
if __name__=='__main__':main(Path(sys.argv[1]))
