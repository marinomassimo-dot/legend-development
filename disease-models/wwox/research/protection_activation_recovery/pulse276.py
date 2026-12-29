"""PMID 27522071 Table 2. Conditional mean bounds on the published sample.
python3 pulse276.py OUT. No simulation of individual pairs. Use unsigned group magnitude for inhibitory potentials.
"""
from pathlib import Path
import sys
from branch276 import save
# n, first mean, SD, PPR mean, SD, same under adenosine
panels={'EI':(19,2.67,2.01,.94,.27,.96,.78,1.13,.39),
        'EE':(28,1.38,1.21,.92,.12,.66,.70,1.17,.37),
        'IE':(19,2.35,2.06,.84,.13,2.10,1.96,.80,.079),
        'II':(7,1.28,.56,.78,.11,1.33,.50,.72,.076)}
def bounds(a,s,b,t,d,factor):
    # Larger of the two SD conventions uses factor one. Uniformly allow ±0.005 even at three decimals.
    return (a-d)*(b-d)-factor*(s+d)*(t+d),(a+d)*(b+d)+factor*(s+d)*(t+d)
if __name__=='__main__':
    rows=[]
    for group,(n,*vals)in panels.items():
        for d in (0,.005):
            for mult in [1,(n-1)/n,n]:
                ca,cb=bounds(*vals[:4],d,mult)
                da,db=bounds(*vals[4:],d,mult)
                rows.append([group,n,d,mult,ca,cb,da,db,da-cb,db-ca,db/ca if ca>0 else float('nan')])
    save(Path(sys.argv[1]),'pulse','route n precision sd_product ctrl_min ctrl_max ado_min ado_max delta_min delta_max largest_ratio_if_positive',rows)
