"""Stress-test transfer of observed plateaus, check equilibrium drift and numerical convergence."""
from substitute import *
from capacity import ion
clamp=[]
for k,h,mix1,mix2 in itertools.product((3.,6.),(1.,1.5,2.),pairs[:2],pairs[2:]):
    for case,n1,n2 in [('reported',8.,12.),('aligned',10.,10.)]:
        # Under constant ATP and equal excess influx relative to equilibrated baselines,
        # ignore other sinks. Infer what relative maximal active capacity would be required.
        d1=ion(mix1,39.,k,h)-ion(mix1,n1,3.,h)
        d2=ion(mix2,24.,k,h)-ion(mix2,n2,3.,h)
        clamp.append([k,h,mix1,mix2,case,d1,d2,d2/d1,ion(mix2,24.,k,h)/ion(mix1,39.,k,h)])
save(P,'plateau','plateau_K hill alpha1 alpha2 start inc1 inc2 max1_max2_increment max1_max2_total',clamp)
rows=[]
for s in range(8):
    for i,r in enumerate(design(s,3)):
        typ=pairs[i%4]
        m,l,a=(s+i)%2,1+2*((s+i//2)%2),3*((s+i//4)%2)
        def run(**kw):return simulate(r,l,a,m,trace=True,common=True,replace=typ,**kw)
        a0=run()
        if a0 is None:continue
        v,ts=a0
        vf,tf=run(tol=3e-8,method='DOP853',delta=.03125)
        zero,z=run(demand=0.)
        drift=np.max(abs(z[:,:4]-z[0,:4]))
        assert drift<1.e-5
        row=[s,i,m,l,a,typ,drift]
        for k in ['NaLateAbs','KLateAbs','nadir','balance']:
            j=outputs.index(k)
            row.append(abs(v[j]-vf[j]))
        rows.append(row)
save(P,'swap_qa','block index mode lesion gain substitute max_drift absNa_error absK_error nadir_error balance_error',rows)
print('Numeric checks',len(rows),np.max(np.array([r[6:] for r in rows]),axis=0))
