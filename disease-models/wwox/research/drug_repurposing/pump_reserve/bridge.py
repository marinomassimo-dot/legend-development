"""Diagnostic upper contrast. Holding supply deficient, compare native capacity restoration to energy gains."""
from rest_compare import load_design, value, save, P, np, sys, Path
r,n,p,ex,q=load_design(Path(sys.argv[1]),8)
rows=[]
for mode in (0,1):
    states=[n[:,mode,1,0],n[:,mode,1,3],r[:,mode,2,0],r[:,mode,2,3],r[:,mode,0,0]]
    from summarize import usable
    ok=q[:,mode,1,0]&q[:,mode,1,3]
    for v in states[2:]:ok&=usable(v)
    def x(v):return np.array([value(v,k) for k in ('NaLateAbs','KLateAbs')]).T
    ok&=(x(states[0])>=.1).all(axis=1)&(x(states[4])>=.1).all(axis=1)
    def restore(v):
        return ((x(v)<=.9*x(states[0])).all(axis=1),
                (x(v)<=1.10*x(states[4])).all(axis=1),
                value(v,'nadir')>=value(states[4],'nadir')-.05)
    a,b,c=map(restore,states[1:4])
    cap=1-p[:,5]*(1-p[:,7])
    for gate,sel in [('all',ok),('below_0.7',ok&(cap<.7)),('at_least_0.7',ok&(cap>=.7))]:
        for label,(gain,norm,energy),v in zip(['reserve_and_supply','restore_max','both'],(a,b,c),states[1:4]):
            joint=sel&gain
            extra=sel&energy&~norm
            rows.append([['Na','K'][mode],gate,label,sel.sum(),joint.sum(),(sel&norm).sum(),(sel&energy).sum(),
                         extra.sum(),(sel&energy&norm).sum(),(sel&gain&~b[0]).sum(),*np.median(1-x(v)[sel]/x(states[0])[sel],axis=0)])
save(P,'bridge','mode gate correction n lower10 within10 ATPfloor ATPonly within_both lower10_where_max_fails gainNa gainK',rows)
