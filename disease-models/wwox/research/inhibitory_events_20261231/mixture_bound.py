"""Necessary condition for two fixed transcript sources and a proportional mixing proxy."""
from choices import rows
from ordinals import save
from scipy.stats import beta
from itertools import combinations
from math import log,exp
import sys
tags=['C1','C2','K1','K2','K3','K4']
def logodds(p):
    return log(p/(1-p))
def exact(u,v,alpha):
    assert min(u,v)>0
    return (logodds(beta.ppf(alpha/2,u,v+1)),logodds(beta.ppf(1-alpha/2,u+1,v)))
def fit():
    axes={r['axis']:[log(float(r[k]))for k in tags] for r in rows('ordinal_levels.tsv')if '/'in r['axis']}
    raw=[];stats=[]
    for r in rows('choices.tsv'):
        if 'SNAP' not in r['contrast']:continue
        obs=[(int(r['selected_'+k]),int(r['alternative_'+k]))for k in tags]
        for (disp,al) in [('point',0),('read95',.05),('read_simultaneous',.05/12)]:
            bounds=[exact(u,v,al) if al else [log(u/v)]*2 for u,v in obs]
            for a,x in axes.items():
                pairs=[]
                for i,j in combinations(range(6),2):
                    if x[i]>x[j]:i,j=j,i
                    dx=x[j]-x[i]
                    lo=bounds[j][0]-bounds[i][1]
                    hi=bounds[j][1]-bounds[i][0]
                    # If direction is known, predicted log-odds change in [0,dx] or [-dx,0].
                    up=max(0,lo-dx,-hi)
                    down=max(0,-dx-hi,lo)
                    gap=max(0,lo-dx,-dx-hi)
                    raw.append([r['contrast'],r['quality'],disp,a,tags[i],tags[j],exp(dx),exp(lo),exp(hi),exp(up),exp(down),exp(gap)])
                    pairs.append((up,down,gap,tags[i]+'_'+tags[j],min(i,j)>=2))
                for ko in (0,1):
                    t=[p for p in pairs if not ko or p[4]]
                    g=max(t,key=lambda p:p[2])
                    stats.append([r['contrast'],r['quality'],disp,a,'KO' if ko else 'all',len(t),
                           *[sum(p[i]>1e-10 for p in t)for i in range(3)],g[3] if g[2]>0 else 'NA',exp(g[2]),
                           exp(min(max(p[i] for p in t)for i in [0,1]))])
    save('mix_pairs.tsv','junction rule interval axis lower higher proxy_ratio odds_lo odds_hi rising_excess falling_excess either_excess',raw)
    save('mix_bound.tsv','junction rule interval axis set pairs reject_rise reject_fall reject_either worst_pair worst_factor best_sign_factor',stats)
if __name__=='__main__':fit()
