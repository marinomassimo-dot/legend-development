"""Cross-model receptor balance with explicit decomposition. No pooling by rows."""
from choices import rows
from ordinals import save
import math,statistics as st
from collections import defaultdict
a,b,c='GABBR2 GABBR1 ADORA1'.split()
bulk=defaultdict(lambda:defaultdict(dict));z=[];ps=[];ns=[]
for v in rows('GB_level.tsv'):
    if v['key']in (a,b,c):bulk[v['study'],v['model']][int(v['loss']),v['label']][v['key']]=float(v['level'])
for (study,model),lib in bulk.items():
    assert all(min(u[k]for k in (a,b,c))>0 for u in lib.values())
    def rr(left,right,exclude=None):
        def gm(m):return st.geometric_mean(r[left]/r[right] for k,r in lib.items()if k[0]==m and k!=exclude)
        return gm(1)/gm(0)
    joint=[]
    for k in lib:
        i,j,h=rr(a,c,k),rr(a,b,k),rr(b,c,k)
        joint.append(i>1 and j>1 and h>1)
    for t,u in [(a,c),(a,b),(b,c)]:
        omit=[rr(t,u,k)for k in lib];l=[sum(k[0]==j for k in lib)for j in [0,1]]
        z.append([study,model,*l,t,u,rr(t,u),min(omit),max(omit),sum(joint)])
    assert abs(rr(a,c)-rr(a,b)*rr(b,c))<1e-6
g=defaultdict(dict)
for v in rows('GB_pool.tsv'):
    if v['gene'] in (a,b,c):g[v['gate'],v['cls'],v['mode'],v['weight']][v['gene']]=v
for key,r in g.items():
    if any(v['fold_positive'] in ('','NA') for v in r.values()):continue
    for t,u in [(a,c),(a,b),(b,c)]:
        x,h,p=[float(r[t]['fold_'+k])/float(r[u]['fold_'+k])for k in ('cpm','hit','positive')]
        assert abs(x-h*p)<.001
        ns.append([*key,t,u,x,h,p,min(int(r[k][v+'_umi'])for k in (t,u) for v in ('ctl','ko'))])
save('transfer_balance.tsv','study model n_ctrl n_loss numerator denominator fold omission_min omission_max joint_high_omissions',z)
save('transfer_nuclei.tsv','gate cls mode weight numerator denominator cpm detection positive min_UMI',ns)
