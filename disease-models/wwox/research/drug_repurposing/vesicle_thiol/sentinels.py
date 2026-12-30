"""Partial identification of a simple additive contaminating component. No assumed cell purification."""
from tools_vt import *
import numpy as np
from mouse_data import models
def main():
 m={ (v['group'],v['library'],v['feature']):float(v['value']) for v in tsv('coding_sample.tsv')}
 out=[]
 for label,(c,k) in models.items():
    rows=[v for v in tsv('blood.tsv') if v['group']==label]
    j=np.array([v['library'].startswith(k) for v in rows])
    assert sum(j)>=2 and sum(~j)>=2
    for cov in ['sum','GFAP']:
        x=np.array([float(v[cov]) for v in rows])
        for g in ['Prdx2','Srxn1','Slc25a39','Atp6v1a','Slc6a1','Gss']:
            y=np.array([m[label,v['library'],g]for v in rows])
            # Constant relative amount per proxy unit. Non-negative remaining mass in every library.
            dx=x[j].mean()-x[~j].mean();dy=y[j].mean()-y[~j].mean()
            limit=min(y[x>0]/x[x>0]);u=dy/dx if dx else np.nan
            r=dy-limit*dx
            out.append((label,cov,g,min(x[~j]),max(x[~j]),min(x[j]),max(x[j]),dy,u,limit,min(dy,r),max(dy,r),int(0<=u<=limit)))
 write('sentinels','group covariate gene ctrl_min ctrl_max ko_min ko_max gap slope_required max_physical_slope min_residual_gap max_residual_gap null_possible',out)
if __name__=='__main__':main()
