"""Sensitivity: common covariate support across weak responders and early failures, 100 vs 600 pA."""
from range374 import *
def pairs(a,out):
    groups=[]
    for k,det in enumerate(detectors[:3]):
        e,x,ms,b,p=sample(a,100,600,k)
        ok=np.isfinite(b[:,0])
        i=np.flatnonzero(ok&(e==1));j=np.flatnonzero(ok&(e==0))
        v=np.abs(x[i,None,:]-x[j,:])
        for r in (1.1,1.2,1.5,2):
            for other in (0,1):
                allow=(v[:,:,2]==0)&(v[:,:,0]<=np.log2(r))
                if other:allow&=(v[:,:,1]<=1)&(v[:,:,3]<=1)
                cost=v[:,:,0]+v[:,:,1]+v[:,:,3]
                u,w=linear_sum_assignment(np.where(allow,cost,1e6))
                take=allow[u,w];s=i[u[take]];t=j[w[take]]
                high=(b[:,0]>=3).astype(float)
                trial=high[s]-high[t]
                groups.append([det,r,other,len(i),len(j),len(s),len(np.unique(ms[np.r_[s,t]])),len(set(ms[s])&set(ms[t])),sum(trial>0),sum(trial<0),np.mean(trial)if len(s)else np.nan,*((np.mean(np.abs(x[s]-x[t]),axis=0)*[1,30,1,5,1]).tolist()if len(s)else [np.nan]*5)])
    dump(out/'common374.tsv','detector max_R_ratio age_voltage n_yes n_no pairs mice shared_mice positive negative risk_diff mad_logR mad_age mad_layer mad_v mad_sag',groups)
if __name__=='__main__':pairs(source(*map(Path,sys.argv[1:3])),Path(sys.argv[3]))
