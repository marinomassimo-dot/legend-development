"""Condense mean transfer and sensitivity by prefix. No mechanistic confidence intervals."""
from common import *
import sys
import itertools
from collections import defaultdict
path=Path(sys.argv[1])/('rate_'+sys.argv[2])
def read(k):
    fn=path/(str(k)+'.tsv')
    batch=defaultdict(list)
    for r in csv.DictReader(open(fn),delimiter='\t'):
        batch[r['metric'],r['model']].append(r)
    return batch
rows=[];contrasts=[];wave=[];grid=[]
for k in range(4):
    b=read(k)
    for m in ['response','fit','corrected']:
        for name in ['slow','fast','blend']:
            items=b[m,name]
            r=items[0]
            key=[r[t] for t in 'circuit shortest prefixes pairs sweeps'.split()]+[m]
            n=int(r['prefixes'])
            assert len(items)==n+1+int(sys.argv[2])
            assert all(int(v['draw'])==i for i,v in enumerate(items))
            jitter=[float(i['slow_share']) for i in items[n+1:]]
            rows.append([*key,name,*[r[t] for t in 'tau_fast p_fast tau_slow p_slow slow_share scale train test return1'.split()],*np.quantile(jitter,[.05,.5,.95])])
            for i in range(12):
                wave.append([*key,name,r['d'+str(1+i//4)],9+i%4,r['obs'+str(i)],r['pred'+str(i)]])
        for a,c in [('slow','fast'),('blend','fast'),('blend','slow')]:
            for fld in ['test','return1']:
                d=np.array([float(i[fld])-float(j[fld]) for i,j in zip(b[m,a],b[m,c])])
                loo=d[1:n+1];boot=d[n+1:]
                contrasts.append([*key,a,c,fld,d[0],np.min(loo),np.max(loo),np.sum(loo>0),len(boot),np.mean(boot>0),*np.quantile(boot,[.05,.5,.95])])
    grid.append([k,digest(path/(str(k)+'.tsv')),sys.argv[2]])
header='circuit shortest prefixes pairs sweeps metric '
save('rates.tsv',header+'model tau_fast p_fast tau_slow p_slow slow_share scale train test return1 share05 share50 share95',rows)
save('rate_compare.tsv',header+'model reference eval delta loo_min loo_max loo_above n_draws frac_above q05 q50 q95',contrasts)
save('rate_wave.tsv',header+'model gap_s pulse observed predicted',wave)
save('rate_audit.tsv','block sha256 draws',grid)
