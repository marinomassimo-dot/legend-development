"""Sensitivity of a proposed homogeneous gain plus detection model.
Input is PMC8609180.1/gr4.jpg. No pixel or event-level significance tests.
"""
import numpy as np
from pathlib import Path
import math,sys,hashlib,subprocess
from synphys import write

M0,M1,S0,S1=57.3,27.5,31.,19.4
r=8.4/10.3


def read(path):
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()=='384ee6a8f13cc04a1f60bd243abecf7d90065ebeb5d5dbc4f7bddd3aec99f1b5'
    raw=subprocess.check_output(['convert',path,'-depth','8','rgb:-'])
    a=np.frombuffer(raw,np.uint8).reshape((675,708,3)).astype(float)
    rr,gg,bb=np.moveaxis(a,-1,0)
    x=np.arange(a.shape[1])
    curves=[]
    for mask,wt in [((rr<180)&(np.maximum(abs(rr-gg),abs(rr-bb))<25),255-(rr+gg+bb)/3),
                    ((rr-gg>65)&(gg<190),rr-gg)]:
        rows=[]
        for y in range(510,640):
            i=(x>=406)&(x<=502)&mask[y]
            if 582<=y<=594:i&=~((x>=439)&(x<=454))
            if not i.any():continue
            assert np.ptp(x[i])<=15,(y,x[i])
            rows.append([y,np.average(x[i],weights=wt[y,i])])
        curves.append(np.array(rows))
    return curves


def graphic(path):
    ctrl,loss=read(path)
    def amp(curve,p,dx=0.,dy=0.,origin=505.):
        # y=642 and y=505 correspond to 0 and 1, x=401 and x=505 to -150 and 0 pA.
        y=642-p*137+dy
        assert min(y)>=curve[0,0] and max(y)<=curve[-1,0]
        return (origin-np.interp(y,*curve.T)-dx)*150/104
    table=[];bounds=[]
    for frac in [1.,r]:
        p=np.arange(2,19)/20
        c=amp(ctrl,frac*p);k=amp(loss,p)
        for q,a,b in zip(p,c,k):
            table.append([float(frac),float(q),float(a),float(b),float(b/a)])
        for first in [.1,.2]:
            ok=(p>=first)&(p<=1-first)
            g=(c[ok]@k[ok])/(c[ok]@c[ok])
            rms=np.mean((k[ok]-g*c[ok])**2)**.5
            for e in [0.,1.,2.]:
                for origin in [504.,505.,506.]:
                    def band(curve,x):
                        v=np.stack([amp(curve,x,dx,dy,origin) for dx in [-e,e] for dy in np.linspace(-e,e,9)])
                        return np.min(v,0),np.max(v,0)
                    clo,chi=band(ctrl,frac*p)
                    klo,khi=band(loss,p)
                    lo=max((klo/chi)[ok]);hi=min((khi/clo)[ok])
                    bounds.append([float(frac),first,int(ok.sum()),float(g),float(rms),e,origin,float(lo),float(hi),int(lo<=hi)])
    write('censor_curve','retention top_fraction control_pA loss_pA gain',table)
    write('censor_bounds','retention lower_tail n gain_nominal rms_pA_nominal pixel_band zero_x min_gain max_gain feasible',bounds)


def stats(mu,sig,t):
    # Probability and first two conditional moments above t under a lognormal.
    z=(math.log(t)-mu)/sig
    def q(t):return .5*math.erfc(t/math.sqrt(2))
    rate=q(z)
    mean=math.exp(mu+.5*sig**2)*q(z-sig)/rate
    second=math.exp(2*mu+2*sig**2)*q(z-2*sig)/rate
    return rate,mean,math.sqrt(max(0,second-mean*mean))


def solve(target,sig,t):
    lo,hi=math.log(target)-10*sig,math.log(target)+2*sig
    assert stats(lo,sig,t)[1]<target<stats(hi,sig,t)[1]
    for _ in range(56):
        x=(lo+hi)/2
        if stats(x,sig,t)[1]<target:lo=x
        else:hi=x
    return x,stats(x,sig,t)


def fit():
    out=[]
    for t in (5,10,15,20):
        for ratio in (1,.75,M1/M0):
            def compare(sig):
                m,a=solve(M0,sig,t)
                n,b=solve(M1,sig,t*ratio)
                return b[0]/a[0],math.exp(n-m),a[2],b[2]
            for aim in ['ctrl_sd','retention']:
                def score(sig):
                    z=compare(sig)
                    return z[2]-S0 if aim=='ctrl_sd' else r-z[0]
                lo,hi=.2,1.45
                if score(lo)*score(hi)>0:
                    out.append([t,ratio,aim]+['NA']*6)
                    continue
                for _ in range(50):
                    s=(lo+hi)/2
                    if score(s)>0:hi=s
                    else:lo=s
                frac,gain,s0,s1=compare(s)
                out.append([t,ratio,aim,s,frac,gain,s0,s1,r/frac])
    write('censor_model','cut_pA relative_cut fit log_sd retained gain control_sd loss_sd implied_latent_rate_ratio',out)
    print('Minimum control CV if pure truncation',math.sqrt(r)*S1/M1,'vs',S0/M0,'required retention at most',(S0/M0*M1/S1)**2)
    print('Near proportional scaling. Inferred independent gain CV if moments comparable',math.sqrt((1+(S1/M1)**2)/(1+(S0/M0)**2)-1))


if __name__=='__main__':
    graphic(sys.argv[1])
    fit()
