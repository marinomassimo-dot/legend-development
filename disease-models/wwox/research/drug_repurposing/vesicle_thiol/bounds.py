"""Accounting ceiling, conditional on capturing an inhibitory C532-linked state."""
from tools_vt import *
def main():
 rows=[]
 for x in tsv('v1a_placement.tsv'):
    if x['site']!='532' or x['among']!='all':continue
    for f in (1,.5,.25,.1,.05,.025,.01):
        for recovery in (1,.5,.1):
            p=float(x['percent'])/100
            ceiling=min(1.,p/f/recovery)
            rows.append([x['age'],p,f,recovery,ceiling,min(1.,3*ceiling),min(1.,1.5*ceiling)])
 write('bounds','age measured_fraction fraction_of_A_copies detection_fraction modified_relevant_A_ceiling at_least_one_per_pump_ceiling at_least_two_per_pump_ceiling',rows)
if __name__=='__main__':main()
