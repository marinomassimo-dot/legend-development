"""VT53. Dwell fits in a different preparation and a dimensionless assembly sensitivity."""
from slice_check import read, student_2
from tools_vt import sha,load,write,Path,sys
import numpy as np
from math import sqrt
from itertools import combinations

def compute(path):
    assert sha(path)=='2aabf049962b9f90625c06140c351c5e83822eb34d8cf1e75b7d8675c1c11cd8'
    sheet,d=next(read(path,[4]))
    assert sheet=='Main Fig. 4' and [d[x] for x in ('N1','N9','N14')]==['Fig. 4e','Fig. 4f','Fig. 4g']
    rows=[]
    for drug,a,b,c,x,n in [('Baf','N','O','O','P',3),('Con','P','Q','Q','R',4),('Diph','R','S','S','T',4),('SidK','T','U','U','V',5)]:
        assert d[b+'2']==d[x+'10']==d[x+'15']==drug and d[a+'2']==d[c+'10']==d[c+'15']=='no '+drug
        A,B=[np.array([d[k+str(i)] for i in range(3,3+n)]) for k in (a,b)]
        z=abs(A.mean()-B.mean())/sqrt((A.var(ddof=1)+B.var(ddof=1))/n)
        on,off,p,q=[d[k+str(i)] for k in (c,x) for i in (11,16)]
        f=on/(on+off)
        g=p/(p+q)
        data=np.r_[A,B]
        diffs=[abs((2*data[list(indices)].sum()-data.sum())/n) for indices in combinations(range(n*2),n)]
        tails=sum(d>=abs(A.mean()-B.mean())-1e-10 for d in diffs)
        rows.append([drug,n,A.mean(),B.mean(),student_2(z,2*n-2),on,off,p,q,f,g,g/f,tails,len(diffs)])
    write('duty','condition n_gradient_before_and_after mean_before mean_after pooled_two_sample_p on_before_s off_before_s on_after_s off_after_s fitted_share_before fitted_share_after share_ratio tails allocations',rows)
    s=load('slice_groups.tsv','measure arm')
    results=[]
    for arm in ['lower','upper']:
        A=s['assembled','challenge']
        B=s['assembled',arm]
        for mode,cols in [('mean',('mean','mean')),('min',('omit_min','omit_max')),('max',('omit_max','omit_min'))]:
            x,y=map(float,(A[cols[0]],B[cols[1]]))
            results.append([arm,mode,x,y,y/x,x/y,100*(1-x/y)])
    write('duty_limit','arm ratio_needed_case reference_fraction_pct test_fraction_pct assembled_ratio other_factors_at_equality percent_decrease_to_cancel',results)
if __name__=='__main__': compute(Path(sys.argv[1]))
