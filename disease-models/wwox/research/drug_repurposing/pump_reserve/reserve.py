"""Probe alpha1 across nested exclusions. No biological inferences from UMI abundance."""
from nuclei import *
hold=['Atp1a3','Rbfox3','Snap25','Syt1','Dcx']
f.st.test=sorted(set(f.st.test+hold))
arms=f.st.prepare(F)
rows=[]
for policy in ('full','clean'):
    z,weights=data(arms,policy)
    gates=[f.gate(*a,'astro',policy)[0] for a in arms]
    def get(g):
        return np.concatenate([((m[g] if g in m else h[g])[i]) for (_,m,h),i in zip(arms,gates)])
    a=(get('ex')+get('inh'))==0
    b=a&(z['Atp1a3']==0)
    c=b&(sum(get(g)>0 for g in hold)==0)
    definitions={'native':np.ones_like(a),'no_EI':a,'no_A3':b,'no_neural':c,'no_neural_Ttr':c&(get('Ttr')==0)}
    for key,m in definitions.items():
        rematch=data(arms,policy,m)[1]
        for sel in ['raw','s1.0.0','s2.0.0','s1.0.1','new-s1.0.0','new-s2.0.0','new-s1.0.1']:
            v=rematch[sel[4:]] if sel.startswith('new-') else weights[sel]*m[None,:]
            # Exclusion after weighting may unbalance cells: retain raw n and re-evaluate folds only descriptively.
            if min(v.sum(axis=1))<=0:continue
            def ratio(g,k):
                p=v@g
                den=v@k
                if min(den)<=0 or p[0]<=0:return 'NA'
                return round((p[1]/den[1])/(p[0]/den[0]),5)
            def hits(g,b):
                return [int(np.sum((g>0)&(b>0)&(wt>0))) for wt in v]
            a1,a2,b1,b2=[z['Atp1'+g] for g in ('a1','a2','b1','b2')]
            rows.append([policy,key,sel,*map(int,(v>0).sum(axis=1)),*map(int,(v>0)@a1),*hits(a1,a1),*hits(a1,a2),*hits(a1,b1),*hits(a1,b2),*hits(a1,z['Ckb']),ratio(a1,z['depth']),ratio(a2,z['depth']),ratio(a1,a2),ratio(b1,b2)])
with (P/'alpha1.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('gate exclude weights nC nL A1_UMI_C A1_UMI_L posC posL both_alphaC both_alphaL beta1C beta1L beta2C beta2L CkbC CkbL a1 a2 a1_a2 b1_b2'.split())
    w.writerows(rows)
