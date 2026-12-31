"""Finite Monte Carlo precision conditional on chosen margins, not biological uncertainty."""
from opportunity import *
from tools_vt import tsv
from collections import defaultdict
def run(folder):
    examples=[];checks=[];stash=defaultdict(list);counts=defaultdict(list)
    base={(r['baseline'],r['scenario'],r['start']):r for r in tsv('renewal_30.tsv')if r['method']=='raw'}
    for path in sorted(folder.glob('*.npz')):
        raw=np.load(path);v=raw['means'];n=len(v)
        arm,a=path.stem.split('_',1);origin,assoc=a.rsplit('_',1)
        if origin=='random':origin='fixed_mix'
        if assoc=='independent':
            for j,name in enumerate(basis):
                if name in ('reference','tail','late','on'):continue
                for c in range(2):
                    g=base[arm,name,origin]
                    y=v[:,0,j,c,0,list(unique).index(30)]-v[:,0,0,c,0,list(unique).index(30)]
                    ref=float(g[['I_diff','E_diff'][c]])
                    checks.append([arm,origin,name,'IE'[c],ref,y.mean(),y.std(ddof=1)/sqrt(n),y.mean()-ref])
        for ck,(i,e) in enumerate([(0,1),(2,3),(2,2)]):
            for h,op in enumerate(choice):
                def metric(c,q):
                    a=v[:,:,:,c]
                    delta=np.take(a[:,:,1:]-a[:,:,:1],jj[h,q],axis=-1)
                    return delta.mean(0),delta.std(0,ddof=1)/sqrt(n)
                I,U=metric(i,0);E,V=metric(e,1)
                for (j,m,b,k) in np.ndindex(I.shape):
                    tt0=tt[k];clock=list(clocks)[ck];scenario=list(basis)[1+m]
                    head=[scenario,clock,op,('continuous','above10','above50','above90')[j],('retained','60s','15s')[b]]
                    value=I[j,m,b,k];ex=E[j,m,b,k];si=U[j,m,b,k];se=V[j,m,b,k]
                    pass0=value>=.02 and ex<=.005
                    stable=value-3*si>=.02 and ex+3*se<=.005
                    adverse=ex-3*se>.005
                    z=[value,ex,si,se,int(pass0),int(stable),int(adverse)]
                    key=(scenario,clock,op,head[3],head[4],tt0)
                    stash[key].append(z)
                    counts[key[:4]].append(z)
                    if origin=='new_OFF' and assoc=='independent' and clock=='optical' and j==0 and b==0 and op in ['equal','slowI'] and scenario in ['restart','tail','late']:
                        examples.append([arm,*head,tt0,*z])
    assert len(checks)==48 and max(abs(r[-1])for r in checks)<0.002
    def brief(records):
        for k,r in sorted(records.items()):
            v=np.array(r)
            yield [*k,len(r),*v[:,4:].sum(0).astype(int),*np.median(v[:,:2],axis=0),*v[:,:2].max(0),*v[:,2:4].max(0)]
    lead='scenario clock opportunity signal'
    vars='n relaxed stable adverse median_I median_E max_I max_E largest_MC_SE_I largest_MC_SE_E'
    write('opp_totals',lead+' '+vars,list(brief(counts)))
    write('opp_strata',lead+' retention seconds '+vars,list(brief(stash)))
    write('opp_check','arm start scenario group exact model mc_se error',checks)
    write('opp_illustration','arm '+lead+' retention seconds I E mc_SE_I mc_SE_E relaxed stable adverse',examples)
if __name__=='__main__':run(Path(sys.argv[1]))
