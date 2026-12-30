"""Rescale IR6 to the magnitude of IR3. No native-chloride data inferred."""
import sys
import numpy as np
from gaps import subset,panels
from synphys import write


def sample(path):
    x,i=subset(path)
    data=panels(x,i)
    slope,peak=data['slope'],data['peak']
    ok=(i[:,7]=='PV-ex')&(x[:,:,12]==1).all(1)&np.isfinite(peak).all(1)&np.isfinite(slope).all(1)
    ok&=(abs(slope[:,8]/slope[:,0]-1)<=.05)&(abs(peak[:,8]-peak[:,0])<=2)
    p,t=i[:,0].astype(int),i[:,10].astype(int)
    out=[]
    for k in np.unique(p[ok]):
        ii=[np.where(ok&(p==k)&(t==u))[0] for u in (250,4000)]
        if min(map(len,ii))<3:continue
        ix=ii[0]
        out.append([int(i[ix[0],3]),len(ix),*[v[ix,8].mean() for v in data.values()][:3]])
    z=np.array(out)
    groups=np.unique(z[:,0])
    assert len(groups)==22 and len(z)==41 and sum(z[:,1])==225
    return z,np.stack([z[z[:,0]==g].mean(0) for g in groups])


def main(path):
    pairs,prefix=sample(path)
    assert abs(prefix[:,2].mean()-.291217)<1e-6
    pre=-67.013877
    hold=-53.2
    states=dict(a=pre,b=hold+.61*(pre-hold),c=-62.375231)
    beta={k:(e+76)/(hold-e) for k,e in states.items()}
    rows=[]
    for name,q in [('prefix',prefix),('pair',pairs)]:
        for j,metric in [(2,'reconvolved'),(3,'raw_fit')]:
            for a,b in [('a','b'),('a','c'),('b','c')]:
                # Positive magnitude at first voltage required. Count failures in denominator.
                positive=q[:,j]>0
                sep=q[:,j]*abs(beta[a]-beta[b])
                for e in (.01,.025,.05,.1,.25):
                    second=positive&(sep>2*e)
                    both=positive&(sep>(2+beta[a]+beta[b])*e)
                    rows.append([name,metric,a,b,e,len(q),int(positive.sum()),int(second.sum()),int(both.sum()),
                         *[float(v) for v in (q[:,j].mean(),q[:,j].mean()*beta[a],q[:,j].mean()*beta[b],np.median(abs(q[:,4]))) ]])
    write('small_signal','group measure one two error_mV units correct_sign separate_second separate_both mean_mag mean_second_one mean_second_two median_abs_baseline',rows)


if __name__=='__main__':main(sys.argv[1])
