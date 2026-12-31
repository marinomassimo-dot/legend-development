"""Sensitivity of the log scale leakage lifetime distribution to model and censoring."""
from tools_vt import *
from slice_check import read
from scipy.special import logsumexp
import numpy as np
def data(d):
    assert sha(d/'modes.xlsx')=='2aabf049962b9f90625c06140c351c5e83822eb34d8cf1e75b7d8675c1c11cd8'
    s,nextd=next(iter(read(d/'modes.xlsx',[11])))
    assert '4i-l' in s
    for label,c,cols in [('pre','A','GHMN'),('post','B','IJOP')]:
        xx=np.array([v for k,v in nextd.items()if k[0]==c and k[1:].isdigit() and isinstance(v,float)])
        yield label,xx,np.array([[nextd[letter+str(i)]for letter in cols]for i in [3,4]])
def fit(x,n):
    # Independent continuous event likelihood on log10 seconds. Illustrative, no known clusters.
    best=-np.inf;rng=np.random.default_rng(1284)
    for r in range(12 if n>1 else 1):
        m=np.quantile(x,np.linspace(.15,.85,n)if r==0 else np.sort(rng.uniform(.02,.98,n)))
        v=np.full(n,x.var()/n);p=np.ones(n)/n
        prev=-np.inf
        for it in range(1500):
            ll=np.log(p)-.5*(np.log(2*np.pi*v)+(x[:,None]-m)**2/v)
            top=ll.max(1);w=np.exp(ll-top[:,None]);s=w.sum(1)
            total=(top+np.log(s)).sum()
            if total-prev<1e-8:break
            prev=total
            w/=s[:,None];z=w.sum(0);m=w.T@x/z
            p=z/z.sum();v=np.maximum((w*(x[:,None]-m)**2).sum(0)/z,.05**2)
        if total>best:
            best=total;t=np.argsort(m)
            result=[-2*best+(3*n-1)*np.log(len(x)),it,*[item for i in t for item in (10**m[i],v[i]**.5,p[i])]]
    return result+[None]*((3-n)*3)
def run(d):
    rows=[];model=[]
    for arm,x,p in data(d):
        s=10**x
        rows.append([arm,len(s),*np.quantile(s,[.25,.5,.75]),*(np.sum(s<=k)for k in [3,6,9,12,15]),*p.ravel()])
        for cut in [0,3,6]:
            t=x[s>=cut]
            for n in (1,2,3):
                model.append([arm,cut,len(t),n,*fit(t,n)])
    write('leak_dist','arm n q25 median q75 s3 s6 s9 s12 s15 fast err1 pfast ep1 slow err2 pslow ep2',rows)
    write('leak_model','arm floor n k BIC iterations med1 logsd1 wt1 med2 logsd2 wt2 med3 logsd3 wt3',model)
if __name__=='__main__':run(Path(sys.argv[1]))
