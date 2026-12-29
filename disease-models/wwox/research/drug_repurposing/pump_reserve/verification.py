"""Numerical checks on a prespecified sparse grid, no use of group outcome for selection."""
from dynamics import *
import csv
rows=[]
for s in range(8):
    for pos,row in enumerate(design(s,2)):
        mode,loss,arm=(s+pos)%2,pos,(pos+s//2)%4
        unit=simulate(row,loss,arm,mode)
        ref=simulate(row,loss,arm,mode,tol=3e-8,method='DOP853',delta=.03125)
        zero=np.array(simulate(row,loss,arm,mode,demand=0.))
        def get(a,b):return a[outputs.index(b)]
        err=np.array([max(abs(get(unit,k)-get(ref,k)) for k in group.split()) for group in ('n1 k1','n10 k10','nadir p_end','end_n10 end_k10','Na45 K45','NaLateAbs KLateAbs','NaRecoveryAbs KRecoveryAbs')])
        drift=max(abs(get(zero,k)) for k in 'n1 k1 n10 k10 end_n10 end_k10 Na45 K45'.split())
        rows.append([s,pos,mode,loss,arm,*err,drift,abs(1-get(zero,'A45')),abs(1-get(zero,'P45'))])
with (P/'verification.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('scramble point load lesion arm early late nadir_or_P_end end_ions residual45 late_abs residual_abs zero_ions zero_ATP zero_PCr'.split())
    w.writerows(rows)
print('maximum differences',np.max(np.asarray(rows)[:,5:],axis=0))
