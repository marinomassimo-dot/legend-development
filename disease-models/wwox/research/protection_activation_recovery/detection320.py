"""Public group summaries only. Run detection320.py OUT. No individual data. Conditional counterexamples only."""
import numpy as np
from pathlib import Path
import sys
from scipy.special import ndtr,gammaincc,gammaln
from scipy.optimize import brentq
from interaction249 import dump
# PMID 34634460, Fig 4 text. Amplitude pA and frequency Hz.
M,S,F=57.3,31.,10.3
N,T,G=27.5,19.4,8.4
def bounds(out):
    p=G/F
    cap=(S/M/(T/N))**2
    assert (T/N)>S/M/np.sqrt(p)
    rows=[]
    for q in [.30,.50,cap,.70,p,1.]:
        rows.append([q,p/q,S/M/np.sqrt(q),T/N,int(S/M/np.sqrt(q)+1e-8>=T/N)])
    dump(out/'bound320.tsv','retained required_true_rate_ratio upper_cv observed_cv allowed_by_bound',rows)
    # Check rounding all one-decimal summaries in the direction most favourable to the model.
    assert (T-.05)/(N+.05)>(S+.05)/(M-.05)/np.sqrt((G-.05)/(F+.05))
    # Exact mixtures with different attenuation factors. Share and pA per component.
    rows=[]
    for x in [10.,15.,20.,25.]:
        m=(M-(1-p)*x)/p
        sd=np.sqrt((S*S-(1-p)/p*(M-x)**2)/p)
        weights=np.array([1-p,p/2,p/2])
        c=np.array([x,m-sd,m+sd]);k=np.array([6.,N-T,N+T])
        assert (np.diff(c)>0).all() and (k<c).all()
        for v,a,s,f in [(c,M,S,F),(k,N,T,G)]:
            use=weights*(v>=7.5);freq=F*use.sum();use=use/use.sum()
            assert np.allclose([freq,use@v,np.sqrt(use@((v-a)**2))],[f,a,s],atol=1e-9,rtol=0.)
        rows.extend([[x,j+1,w,y,z,z/y,7.5]for j,(w,y,z)in enumerate(zip(weights,c,k))])
    dump(out/'mixture320.tsv','case component share control_pA loss_pA scale illustrative_cut',rows)
def moment(family,mean,cv,cut):
    j=np.arange(3)
    if family=='lognormal':
        s=np.sqrt(np.log1p(cv**2));mu=np.log(mean)-s*s/2
        v=np.exp(j*mu+.5*(j*s)**2)*ndtr((mu+j*s*s-np.log(cut))/s)
    else:
        shape=1/(cv**2);scale=mean/shape
        v=np.exp(j*np.log(scale)+gammaln(shape+j)-gammaln(shape))*gammaincc(shape+j,cut/scale)
    observed=v[1]/v[0]; spread=np.sqrt(v[2]/v[0]-observed**2)
    return np.array([v[0],observed,spread,spread/observed])
def curves(out):
    rows=[]
    for fam in ['gamma','lognormal']:
        for cut in [2.,5.,8.,12.,16.,20.]:
            for rel in [.5,.75,1.,1.25]:
                def fit(cv):
                    m=brentq(lambda a:moment(fam,a,cv,cut)[1]-M,1.,M*1.1)
                    return m,moment(fam,m,cv,cut)
                cv=brentq(lambda x:fit(x)[1][3]-S/M,.30,1.)
                m,c=fit(cv)
                t=cut*rel
                b=brentq(lambda a:moment(fam,a,cv,t)[1]-N,.5,N*1.1)
                k=moment(fam,b,cv,t)
                assert np.allclose([c[1],c[2],k[1]],[M,S,N])
                rows.append([fam,cut,t,rel,m,b,cv,c[0],k[0],k[0]/c[0],k[2],k[3],(G/F)/(k[0]/c[0])])
    dump(out/'noise320.tsv','family control_cut loss_cut cut_ratio latent_C latent_K latent_cv detected_C detected_K apparent_rate predicted_sd predicted_cv needed_rate',rows)
if __name__=='__main__':
    out=Path(sys.argv[1]);bounds(out);curves(out)
