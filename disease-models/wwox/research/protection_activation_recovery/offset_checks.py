"""Secondary checks after inspecting the offset summaries. Run with the same cache and output."""
import csv, sys, math
from pathlib import Path
import numpy as np
import offset

offset.BANDS.append((70,90))
z=np.stack([offset.case(i) for i in range(1,24) if i!=21])
def exact(a,b):
    return min(1.,2*sum(math.comb(a+b,i) for i in range(min(a,b)+1))/2**(a+b))
with (Path(sys.argv[2])/'offset_checks.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('montage criterion event_yes control_yes only_event only_control two_sided_exact'.split())
    for i,lab in enumerate(['full','central']):
        x=z[:,:,i]
        both=(x[:,:,:,:2]>0).all(axis=3)
        for test,mask in [('both_up',both[:,:,0]),
                          ('both_up_early_only',both[:,:,0]&~both[:,:,1]&~both[:,:,2]),
                          ('early_both_above_late',both[:,:,0]&(x[:,:,0,:2]>x[:,:,2,:2]).all(axis=2)),
                          ('gamma_exceeds_high_band',both[:,:,0]&(x[:,:,0,1]>x[:,:,0,4])),
                          ('delta_alone_positive_regardless_gamma',x[:,:,0,0]>0),
                          ('gamma_alone_positive_regardless_delta',x[:,:,0,1]>0)]:
            a,b=mask.T
            u,v=int(sum(a&~b)),int(sum(b&~a))
            w.writerow([lab,test,sum(a),sum(b),u,v,round(exact(u,v),6)])
with (Path(sys.argv[2])/'offset_continuous.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('montage band comparison n median_dB q25 q75 positive negative sign_test_two_sided'.split())
    for i,lab in enumerate(['full','central']):
        e,c=z[:,0,i],z[:,1,i]
        for j,band in enumerate(['delta','gamma','alpha','beta','high']):
            early=e[:,0,j]-c[:,0,j]
            late=e[:,2,j]-c[:,2,j]
            for label,t in [('early_minus_control',early),('late_minus_control',late),
                            ('early_minus_late_net',early-late)]:
                u,v=int(sum(t>0)),int(sum(t<0))
                w.writerow([lab,band,label,len(t),*np.quantile(t,[.5,.25,.75]).round(4),u,v,round(exact(u,v),6)])
