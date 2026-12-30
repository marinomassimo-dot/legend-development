"""Stress-test an omission-only model on Bretón Fig 4H1, source image not redistributed.
Requires ImageMagick 6 'convert' and numpy. Input is a published plotted CDF, not raw records.
"""
from pathlib import Path
from statistics import median
import csv,hashlib,math,sys,itertools,subprocess
import numpy as np
def save(path,k,rows):
 with open(path,'w')as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(k.split())
    for row in rows:w.writerow([format(a,'.8g')if isinstance(a,float)else a for a in row])
def moment(a,b,sa,sb,rate_a,rate_b):
 q=rate_b/rate_a
 rem=(a-q*b)/(1-q)
 # Required variance equals within-retained and between-class terms, omitted uniform.
 sd=(q*sb**2 + q/(1-q)*(a-b)**2)**.5
 v=sa**2+sb**2+(a-b)**2
 ceiling=2*sa**2/(v+math.sqrt(v**2-4*sa**2*sb**2))
 return q,rem,sd,ceiling,sa**2/(sa**2+(a-b)**2),rate_a*ceiling
def check(root,out):
 vals=(57.3,27.5,31.,19.4,10.3,8.4)
 nearby=list(zip(*(moment(*row)for row in itertools.product(*[(x-.05,x+.05)for x in vals]))))
 save(out/'omission.tsv','assumption q lost_mean_pA minimum_control_sd_pA max_q max_q_ignoring_KO_sd max_rate_hz',[[name,*r]for name,r in [('as_printed',moment(*vals)),('component_min',[min(q) for q in nearby]),('component_max',[max(q)for q in nearby])]])
 image=root/'gr4.jpg'
 assert hashlib.sha256(image.read_bytes()).hexdigest()=='384ee6a8f13cc04a1f60bd243abecf7d90065ebeb5d5dbc4f7bddd3aec99f1b5'
 raw=subprocess.check_output(['convert',image,'-depth','8','rgb:-'])
 x=np.frombuffer(raw,dtype=np.uint8).reshape(675,708,3).astype(int)
 r,g,b=x.transpose(2,0,1)
 rows=[];qs=[]
 for level in (100,145,185):
    black=(r<level)&(g<level)&(b<level)
    red=((r-g)>64)&(g<level)
    for i in range(479,486):
        # Same x within each comparison. Select columns away from labels and crossings.
        a,c=[np.where(mask[510:636,i])[0]+510 for mask in (black,red)]
        assert len(a)>0 and len(c)>0 and np.ptp(a)<14 and np.ptp(c)<14
        # The smaller-current share is the complement of the CDF of negative currents.
        small_a=(median(a)-505)/137
        small_c=(median(c)-505)/137
        upper=max((max(a)+2-top)/(min(c)-2-top) for top in (503,507))
        rows.append((level,i,(502-i)*150/101.5,min(a),max(a),min(c),max(c),small_a,small_c,small_a/small_c,upper))
    for j in [519,532,546,560,574,587,601,615,628]:
        # Exclude two significance symbols at left of the mid-curve.
        start=457 if 580<=j<=594 else 410
        ia,ic=[np.where(mask[j,start:502])[0]+start for mask in (black,red)]
        if len(ia)==0 or len(ic)==0:continue
        assert np.ptp(ia)<9 and np.ptp(ic)<9
        ca,cb=median(ia),median(ic)
        qs.append((level,j,(j-505)/137,ca,cb,(502-ca)*150/101.5,(502-cb)*150/101.5,(502-cb)/(502-ca)))
 save(out/'cdf.tsv','level x magnitude_pA ctrl_ymin ctrl_ymax ko_ymin ko_ymax ctrl_small ko_small q_upper q_upper_wide',rows)
 save(out/'quantiles.tsv','level y quantile ctrl_x ko_x ctrl_pA ko_pA scale',qs)
 print('wide ceiling range',min(q[-1] for q in rows),max(q[-1]for q in rows))
if __name__=='__main__':check(*map(Path,sys.argv[1:]))
