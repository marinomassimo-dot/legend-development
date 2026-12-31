"""Counterexample using reference opportunities alone. No Salmon refit.
Expected perfect strand-independent windows, each Gabbr1 cDNA start equally sampled."""
from rel116 import *
import numpy as np
from scipy.optimize import minimize
from statistics import geometric_mean as gm
from scipy.special import xlogy
def match(old,new,n):
    t=list(sorted(old))
    a=t.index('ENSMUST00000025338.15');b=t.index('ENSMUST00000172792.7')
    own=sets(old,n)
    longer=new['ENSMUST00000172792.9']
    assert longer.startswith(old[t[b]])
    def hits(w):
        return Counter(tuple(sorted(own[w[i:i+n]]))for i in range(len(w)-n+1))
    sample=[hits(old[k])for k in t]
    extra=hits(longer)-sample[b]
    assert set(extra)=={(),(t[a],)} and extra[t[a],]==763 and extra[()]==1306
    cols=sorted(set.union(*(set(c)for c in sample)))
    table=np.array([[c[k] for c in sample]for k in cols],float)
    assert np.linalg.matrix_rank(table)==len(t)
    channel=cols.index((t[a],))
    return t,a,b,table,channel
def solve(M,y,init):
    def f(x):
        m=M@x
        return np.sum(m-xlogy(y,m)),M.T@(1-y/np.maximum(m,1e-25))
    result=minimize(f,init,method='L-BFGS-B',jac=True,bounds=[(1e-12,None)]*len(init),options={'ftol':1e-14,'gtol':1e-8,'maxiter':600})
    if not result.success:raise RuntimeError(result.message)
    return result.x
def run(ref,other):
    old,l=reference(ref);new,m=reference(other,True)
    obs={}
    for accession in ['GSE158681','GSE158682']:
        valid={x['label']for x in rows('GB_inputs.tsv') if x['source']==accession}
        with gzip.open(next(ref.glob(accession+'*gz')),'rt')as f:
            obs.update({(k,r['Name']):float(v)for r in csv.DictReader(f,delimiter='\t') if r['Name']in old for k,v in r.items()if k in valid})
    records=[];details=[]
    for n in [31,50,75]:
        t,a,b,M,chan=match(old,new,n)
        J=[i for i,k in enumerate(t) if l[k]==687]
        for group,ctrl,ko,region in [('hip_S','S_Ctrl_','S_KO_','81'),('hip_N','N_Ctrl_','N_KO_','81'),('hip_global','WT_','KO_','81'),('ctx_S','CRTX_S_Ctrl_','CRTX_S_KO_','82')]:
            c,d=[[r['label'] for r in rows('GB_inputs.tsv')if r['unit']=='TPM'and r['source'].endswith(region)and r['label'].startswith(p)]for p in [ctrl,ko]]
            ratio=lambda keys:gm(obs[k,t[a]]/obs[k,t[b]] for k in keys)
            r0,r1=map(ratio,(c,d))
            # Anchor common true A/B to observed KO A/B. Hold all source amounts fixed.
            x=np.mean([[obs[k,g]for g in t]for k in d],axis=0);x=x/x[b];x[a]=r1
            base=M@x
            def est(p,init=x):
                y=base.copy();y[chan]+=763*p
                z=solve(M,y,init)
                return z[a]/z[b],z[J].sum()/z[a],z
            l0,j0,_=est(0.,np.ones(len(t)))
            assert abs(l0-r1)<2e-6
            lo,hi=0,.5
            assert est(hi)[0]>r0>est(lo)[0]
            for _ in range(24):
                mid=(lo+hi)/2
                if est(mid)[0]<r0:lo=mid
                else:hi=mid
            assigned,j1,z=est(hi)
            z2=est(hi,np.ones(len(t)))[2]
            mask=np.arange(len(M))!=chan
            reduced=M[mask];recovered=solve(reduced,base[mask],np.ones(len(t)))
            records.append([group,n,r0,r1,r1/r0,100*(r0-r1)*M[chan,a]/763,100*hi,l0/assigned,
                 j0/j1,abs((z2[a]/z2[b])-assigned),np.linalg.matrix_rank(reduced),recovered[a]/recovered[b]])
            for pct in [0,.5,1,2,3,4,5,10]:
                v,j,_=est(pct/100)
                details.append([group,n,pct,r1,v,l0/v,j0/j])
    save('GB_scenario.tsv','group length observed_ctrl observed_loss observed_fold simple_pct joint_pct modeled_fold modeled_JA start_gap reduced_rank reduced_AB',records)
    save('GB_curve.tsv','group length extended_control_pct fixed_true_AB apparent_control_AB apparent_fold apparent_JA_fold',details)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
