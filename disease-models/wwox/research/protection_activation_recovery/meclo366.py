"""Exploratory cross-cohort contrasts from PMID 40574972, Results for Figs 1-3, SD from captions.
Run OUT. Four independent groups and common comparability are assumptions."""
import sys
import numpy as np
from scipy.stats import t
from pathlib import Path
from interaction249 import dump
def run(out):
    n=np.array([9.,8.,8.,9.])
    rows=[]
    for name,y,s in [
        ('electrographic_min',[14.92,18.38,25.64,17.57],[7.06,10.73,14.3,4.89]),
        ('behavior_min',[34.59,51.28,30.46,21.72],[7.09,14.22,14.54,9.13]),
        ('minutes_in_seizure',[34.46,18.18,19.87,22.74],[16.27,13.10,10.71,7.38]),
        ('count',[25.88,22.25,14,20],[10.03,16.83,4.37,7.01])]:
        a,b=np.diff(np.asarray(y).reshape(2,2),axis=1).ravel()
        v=np.square(s)/n
        err=np.sqrt(v.sum())
        df=v.sum()**2/np.sum(v*v/(n-1))
        half=t.ppf(.975,df)*err
        rows.append([name,a,b,a-b,err,df,a-b-half,a-b+half])
    dump(out/'meclo366.tsv','measure drug_minus_saline_wt drug_minus_saline_ko WT_minus_KO SE df lo95 hi95',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
