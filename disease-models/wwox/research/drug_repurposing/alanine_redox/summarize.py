"""Count feasible settings under arbitrary peak limits, never likelihoods."""
from reserve import *
d=np.genfromtxt(P/'peaks.tsv',names=True,delimiter='\t')
assert len(d)==2048
finite=lambda arm:np.isfinite(d[arm])
assert [sum(finite(a)) for a in ('base','flex','flex_noox','fix','fix_pyr')]==[128,1808,128,1504,176]
assert np.all(d['flex']<=d['base']+1e-6) and np.all(d['flex']<=d['fix']+1e-6)
with (P/'limits.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow(['ceiling',*arms,'only_fix_ala','only_fix_pyr','only_flex_ala','only_flex_pyr'])
 for peak in (1.5,2,2.1,2.15,2.18,2.2,2.21,2.22,2.25,2.3,2.4,2.5,3,3.5,4,5,6,10):
    ok={a:d[a]<=peak+1e-6 for a in arms}
    w.writerow([peak,*[int(sum(z)) for z in ok.values()],*[int(sum(ok[u]&~ok[v])) for a in ('fix','flex') for u,v in [(a,a+'_pyr'),(a+'_pyr',a)]]])
with (P/'joint.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('first second jointly_feasible first_lower tied first_higher min_delta median_delta max_delta'.split())
 for u,v in [('fix','fix_pyr'),('flex','flex_pyr'),('flex','base'),('fix','fix_low'),('fix','fix_nadhfree'),('flex','flex_noox')]:
    valid=finite(u)&finite(v)
    delta=d[u][valid]-d[v][valid]
    w.writerow([u,v,len(delta),sum(delta< -1e-6),sum(abs(delta)<=1e-6),sum(delta>1e-6),*np.round(np.percentile(delta,[0,50,100]),5)])
