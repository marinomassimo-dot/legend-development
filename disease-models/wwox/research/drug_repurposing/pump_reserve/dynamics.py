"""One local astrocyte domain. Stress test, not a reconstruction of WWOX fluxes.
Units are mM, seconds, mmol per litre accessible astrocyte water per s.
Run with directory, scramble, exponent, optional law and optional prefix.
"""
from pathlib import Path
import math,sys,time,itertools
import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import qmc
P=Path(__file__).parent
# Designs vary the relative K/Na pulses at fixed activity within a stratum.
names='Na0 ATP0 KmATP K_hill Vpump alpha2 beta2 S2 refill refill_loss PCr_ratio kCK K_sink Na_sink ratio ATP_demand K_feed load costGain storeGain K_bias Na_scale'.split()
bounds=np.array([(7,18),(.7,1.5),(.05,2.71),(1.,2.),(.32,1.5),(.4,.95),(.2,1.),(.25,.8),(.06,.68),(.15,.55),(.4,2.2),(.6,9.),(.12,.48),(.013,.079),(.6,1.5),(.04,.44),(0.,.26),(.6,1.4),(1.2,2.0),(1.4,2.5),(.8,1.2),(.8,1.2)])
losses='intact surface energy mixed'.split()
arms='base store refill pair'.split()
outputs='n1 k1 a1 p1 end_n1 end_k1 first_min first_max n10 k10 a10 p10 end_n10 end_k10 nadir peak p_end excess_pump early_pump late_pump minNa maxNa minK maxK Na45 K45 A45 P45 workNa workK cost gain CK minPCr maxPCr balance NaLateAbs KLateAbs NaRecoveryAbs KRecoveryAbs first_P last_A NaAtPeak KAtPeak late_min late_P cost_requested'.split()
def design(scramble,m):
    points=qmc.Sobol(len(bounds),scramble=True,seed=82750+scramble).random_base2(m)
    a=bounds[:,0]+points*np.diff(bounds,axis=1).T
    for j in (2,8,11):a[:,j]=bounds[j,0]*(bounds[j,1]/bounds[j,0])**points[:,j]
    return a
def simulate(row,loss,arm,mode=0,law=0,tol=3e-6,demand=1.,method='LSODA',delta=.125,trace=False,no_charge=False,retest=None,common=False,replace=None):
    n0,a0,km,h,v,u,b,s,g,f,r,ck,dk,dn,br,c,feed,load,rg,sg,kbias,nsc=map(float,row)
    k0=3.
    aSum=1.30*a0
    p0=a0*r*(sg if arm%2 else 1.)
    pSum=1.6*p0
    eq=(aSum-a0)*p0/a0/(pSum-p0)
    # Weaker surface capacity affects alpha2 only. Alpha1 contributes independently.
    v1=v*(1-u)
    v2=v*u*(s if loss%2 else 1.)
    rate=g*(f if loss>=2 else 1.)*(rg if arm>=2 else 1.)
    # Na-rich and K-rich bouts. No prescription of imposed Na from RNA.
    Na,K=[(1.40,2.0),(.46,3.8)][mode]
    Na*=load*demand*nsc
    K*=load*demand*kbias
    other=c*load*demand
    if law==1:km=1.02
    swapped=v*u-v2 if replace else 0.
    if replace:
        from capacity import iso
        ms,bs,ws=iso[replace]
    def pump(n,k,a,maximum=v2,addition=swapped):
        if n<=0 or k<=0 or a<=0:return 0.
        v11=v1/(1+(11./n)**2.63)/(1+(.25/k)**h)
        v21=maximum*(1-b)/(1+(10.6/n)**2.39)/(1+(.91/k)**h)
        v22=maximum*b/(1+(6.8/n)**1.55)/(1+(3.6/k)**h)
        aa=a/(a+km)
        if law==2:
            # Alternative tissue ATP dependence. Cortex alpha2/3 normalized two-site fit.
            aa=(1.17*a/(a+.01)+1.88*a/(a+2.71))/3.05
        extra=addition/(1+(ms/n)**bs)/(1+(ws/k)**h) if addition else 0.
        return (v11+v21+v22+extra)*aa
    j0=pump(n0,k0,a0,v*u if common else v2,0.)
    def rhs(t,y):
        n,k,a,p=map(float,y[:4])
        j=pump(n,k,a)-j0
        # Stimulated ATP production relaxes as the adenylate pool fills.
        deficit=max(0.,a0-a)
        stim=max(k-k0,0.)
        extra=(rate*deficit/(.18*a0+deficit)+feed*stim/(3.6+stim)*min(1.,rate/g))*max(0.,min(1.,(aSum-a)/(.30*a0)))
        supply=extra-.65*max(0.,a-a0)
        # Reversible CK, no creation of reducing power or phosphate.
        transfer=ck*((aSum-a)*p-eq*a*(pSum-p))
        if no_charge and ix>=20:transfer=max(transfer,0.)
        loadcost=expense*max(0.,min(1.,a/(.15*a0)))
        return (inNa-3*j-dn*(n-n0), inK-2*br*j-dk*(k-k0), supply+transfer-j-loadcost, -transfer, j, loadcost, supply)
    state=[n0,k0,a0,p0,0.,0.,0.]
    if common:
        # Keep the intact reference influx and resting ATP cost offset j0.
        # With less alpha2 the equilibrium excess current is nonpositive.
        from scipy.optimize import brentq
        def at_rest(j):
            n=n0-3*j/dn
            k=k0-2*br*j/dk
            gk=feed*(k-k0)/(3.6+k-k0)*min(1.,rate/g)
            a=(a0+(gk-j)/(.65+gk/(.30*a0))) if j<=0 else a0-.18*a0*j/(rate-j)
            p=eq*a*pSum/(aSum-a+eq*a)
            return n,k,a,p
        def residual(j):
            n,k,a,p=at_rest(j)
            return pump(n,k,a)-j0-j
        lo=max(-j0,-.65*.30*a0)
        if residual(lo)<-1e-10:return None
        root=brentq(residual,lo,0.,xtol=1e-13) if residual(0.) < -1e-14 else 0.
        if residual(0.)>1e-14:
            hi=min(rate/1.18,n0*dn/3.,k0*dk/(2*br))*(1-1.e-10)
            if residual(hi)>0:return None
            root=brentq(residual,0.,hi,xtol=1e-13)
        n,k,a,p=at_rest(root)
        state=[n,k,a,p,0.,0.,0.]
        ix=-1
        inNa=inK=expense=0.
        assert max(abs(u0) for u0 in rhs(0.,state)[:4])<1e-9
        if n>40 or k>16 or n<3 or k<1 or a<=0 or a>=aSum or p>=pSum:return None
    trajectory=[state]
    stride=int(round(1/delta))
    for ix in range(21 if retest is None else 23):
        on=ix%2==0 and ix<20
        if ix==21:on=True
        inNa,inK,expense=(Na,K,other) if on else (0.,0.,0.)
        duration=1 if on else (3 if ix<20 else 45)
        if ix==20 and retest is not None:duration=int(retest)
        if ix==22:duration=3
        ts=np.arange(1,duration*stride+1)*delta
        sol=solve_ivp(rhs,[0.,duration],state,method=method,rtol=tol,atol=tol*.03,t_eval=ts)
        if not sol.success:raise RuntimeError(sol.message)
        state=sol.y[:,-1];trajectory.extend(sol.y.T)
    z=np.stack(trajectory)
    if retest is not None:return z
    n,k,a,p,j,work,sup=z.T
    i=4*stride
    last=10*i
    def integral(t,sec):
        return np.trapezoid(np.maximum(t[sec],0),dx=delta)
    def bout(sec):
        return [integral(n-n0,sec),integral(k-k0,sec),integral(a0-a,sec),integral(p0-p,sec),n[sec][-1]-n0,k[sec][-1]-k0]
    early=slice(0,i+1);late=slice(8*i,last+1)
    balance=np.max(abs((a+p-a[0]-p[0])-(sup-j-work)))
    data=[*bout(early),min(a[early])/a0,max(a[early])/a0,*bout(late),min(a)/a0,max(a)/a0,p[last]/p0,j[last],j[i],j[last]-j[8*i],min(n),max(n),min(k),max(k),n[-1]-n0,k[-1]-k0,a[-1]/a0,p[-1]/p0,Na*10,K*10,work[last],sup[last],p0-p[last],min(p)/p0,max(p)/p0,balance]
    data.extend([integral(abs(n-n0),late),integral(abs(k-k0),late),
                 integral(abs(n-n0),slice(last,None)),integral(abs(k-k0),slice(last,None)),
                 p[i]/p0,a[last]/a0,n[stride]-n0,k[stride]-k0,min(a[late])/a0,min(p[late])/p0,other*10])
    assert len(data)==len(outputs) and max(a)<=aSum+1e-4 and min(p)>-1e-4 and max(p)<pSum+1e-4
    if trace:return data,z
    return data
def run():
    T=Path(sys.argv[1]);s,m=map(int,sys.argv[2:4]);law=int(sys.argv[4]) if len(sys.argv)>4 else 0
    prefix=sys.argv[5] if len(sys.argv)>5 else 'dyn'
    params=design(s,m)
    out=np.full((len(params),2,4,4,len(outputs)),np.nan)
    start=time.monotonic()
    for i,row in enumerate(params):
        for mode,loss,arm in itertools.product(range(2),range(4),range(4)):
            out[i,mode,loss,arm]=simulate(row,loss,arm,mode,law)
        if i==0 or (i+1)%32==0 or i+1==len(params):
            print(s,m,law,i+1,round(time.monotonic()-start,1),flush=True)
            np.savez(T/(prefix+str(law)+'_'+str(s)+'.npz'),params=params,z=out,cols=outputs)
if __name__=='__main__':run()
