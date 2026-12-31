"""Can one fixed two-source curve pass both local read screens? A feasible witness suffices.
Uncertainties are technical sensitivities, with read-independence conditional on covered edges."""
import numpy as np
from scipy.optimize import linprog
from mixture_bound import tags,exact,rows,save
from math import exp
axes='inh/glu SLC32A1/SLC17A7 GAD1/SLC17A7 GAD2/SLC17A7 astro/neuronal GABBR2/GABBR1'.split()
def limits(r,alpha):
    return np.array([[exp(v) for v in exact(int(r['selected_'+k]),int(r['alternative_'+k]),alpha)]for k in tags])
def screen(X,U,V=None):
    a=np.stack((np.ones(len(X)),X),axis=-1)
    def H(L):
        return np.vstack((np.c_[-a,a*L[:,0:1]],np.c_[a,-a*L[:,1:2]]))
    M=H(U)
    if V is not None:M=np.vstack([M,H(V)])
    # Maximize the smallest coefficient. A strictly positive solution avoids zero endpoints.
    A=np.vstack([np.c_[M,np.zeros(len(M))],np.c_[-np.eye(4),np.ones(4)]])
    fit=linprog([0]*4+[-1],A_ub=A,b_ub=np.zeros(len(A)),A_eq=[[1,1,1,1,0]],b_eq=[1],bounds=(0,None),method='highs')
    if not fit.success:
        assert fit.status==2
        return None
    assert (A@fit.x).max()<2e-7
    return fit.x
def main():
    ax={r['axis']:np.array([float(r[k])for k in tags])for r in rows('ordinal_levels.tsv')if r['axis']in axes}
    choice={(r['quality'],r['contrast'].split('_')[-1]):r for r in rows('choices.tsv')if 'SNAP'in r['contrast']}
    grid=np.array(sorted(2.**(np.arange(-60,61)/20),key=lambda x:abs(np.log2(x))))
    ans=[];pred=[]
    for rule in ['exact','Q20']:
        for interval,alpha in [('marginal',.05),('simultaneous',.05/12)]:
            U,V=[limits(choice[rule,q],alpha)for q in ('entry','exit')]
            for name in axes:
                x=ax[name]
                for j,omit in enumerate(['none',*tags]):
                    idx=np.array([i for i in range(6) if i!=j-1])
                    z=x[idx]
                    e=screen(z,U[idx]) is not None
                    v=screen(z,V[idx]) is not None
                    ans0=[name,rule,interval,omit,int(e),int(v)]
                    best=None
                    if e and v:
                        for k in grid:
                            sol=screen(z,U[idx],V[idx]/k)
                            if sol is not None:
                                best=sol
                                break
                    if best is None:
                        ans.append([*ans0,0,*['NA']*8])
                        continue
                    a,b,c,d,t=best
                    y=(a+b*x)/(c+d*x)
                    for suffix,g,Q in [('entry',1.,U),('exit',k,V)]:
                        for i,q in enumerate(g*y):
                            l,h=Q[i]
                            if i in idx:assert l-1e-6<q<h+1e-6
                            pp=lambda a:100*a/(1+a)
                            pred.append([name,rule,interval,omit,suffix,tags[i],pp(l),pp(q),pp(h),int(l-1e-6<q<h+1e-6)])
                    ans.append([*ans0,1,k,a,b,c,d,t,100*a/(a+c),100*b/(b+d)])
    save('mix_fits.tsv','proxy rule interval omit entry exit witness efficiency a b c d mincoef source0_pct source1_pct',ans)
    save('mix_witness.tsv','proxy rule interval omit junction sample lower_pct compatible_pct upper_pct within',pred)
if __name__=='__main__':main()
