"""Descriptive post-selection stress test. See selection_plan.md before interpretation."""
from itertools import combinations,product
from statistics import mean
from math import sqrt
from pathlib import Path
from links import read,save
import sys
def omissions(ids):
    return {'all':None,'omit_F4':'GSM6636878',**{'omit_'+k:k for k in sorted(ids)if k!='GSM6636878'}}
def run(d):
 rows=read(d/'adult_by_label.tsv')
 reference=read(d/'adult.tsv')
 genes=sorted(set(t['gene']for t in rows))
 assert len(genes)==5
 meta={t['gsm']:(t['label'],t['sex'])for t in rows}
 assert len(meta)==10 and all((t['label'],t['sex'])==meta[t['gsm']]for t in rows)
 target=('Gabrg2','Snap25')
 stats=[];pair=[];co=[]
 for q in ('n','high'):
    val={(t['gene'],t['order'],t['gsm']):100*int(t['includes'])/(int(t['includes'])+int(t['other'])) for t in rows if t['quality']==q}
    assert len(val)==150
    for omit,removed in omissions(meta).items():
        keys=sorted(k for k in meta if k!=removed)
        sex=[[k for k in keys if meta[k][1]==s]for s in ('M','F')]
        real=frozenset(k for k in keys if meta[k][0]=='P47T')
        assignments=[frozenset(i+j) for i,j in product(*(combinations(arm,len(real.intersection(arm)))for arm in sex))]
        assert len(set(assignments))==len(assignments)
        assert len(assignments)==(100 if omit=='all'else (40 if meta[removed]in [('WT','F'),('P47T','M')] else 60))
        r=assignments.index(real)
        def delta(g,o,kset):
            def diff(arm):
                return mean(val[g,o,k]for k in arm if k in kset)-mean(val[g,o,k]for k in arm if k not in kset)
            return mean(diff(s)for s in sex)
        def at_least(a,b):return sum(x>=b-1e-10 for x in a)
        scores={}
        for g in genes:
            cols=[]
            for o in ('1','2'):
                col=[delta(g,o,ass)for ass in assignments]
                assert abs(mean(col))<1e-8
                if omit=='all':
                    expected=next(t for t in reference if (t['gene'],t['quality'],t['order'],t['metric'])==(g,q,o,'enter'))
                    assert abs(float(expected['equal'])-col[r])<1e-5
                cols.append(col)
            a,b=cols
            u,v=[sqrt(mean(z*z for z in col))for col in cols]
            s=[min(abs(x/u),abs(y/v))if x*y>0 else 0 for x,y in zip(a,b)]
            stats.append([q,omit,g,len(s),a[r],b[r],u,v,s[r],at_least(s,s[r])])
            scores[g]=s
        t=[min(x,y) for x,y in zip(*(scores[g]for g in target))]
        best=[sorted(x)[-2]for x in zip(*scores.values())]
        assert all(y>=x-1e-10 for x,y in zip(t,best))
        pair.append([q,omit,len(t),t[r],best[r],at_least(t,t[r]),at_least(best,t[r])])
        def both(u,v,o):
            return val[target[0],o,u]>val[target[0],o,v] and val[target[1],o,u]<val[target[1],o,v]
        for s,arm in zip(('M','F','all'),(sex[0],sex[1],keys)):
            pairs=[(u,v)for u in arm for v in arm if u in real and v not in real and meta[u][1]==meta[v][1]]
            for cond,orders in [('1',['1']),('2',['2']),('sum',['sum']),('repeat',['1','2'])]:
                hits={(u,v)for u,v in pairs if all(both(u,v,o)for o in orders)}
                drops=[sum(k not in h for h in hits)/sum(k not in p for p in pairs)for k in arm if any(k not in p for p in pairs)]
                co.append([q,omit,s,cond,len(pairs),len(hits),len(hits)/len(pairs),min(drops),max(drops),len(drops)])
 save(d/'choice_genes.tsv','quality labels gene assignments first_pp second_pp scale1 scale2 score at_least',stats)
 save(d/'choice_pair.tsv','quality labels assignments pair_score best_score fixed_count any_pair_count',pair)
 save(d/'coincidence.tsv','quality labels sex criterion pairs both fraction omit_min omit_max omissions_evaluable',co)
if __name__=='__main__':run(Path(sys.argv[1]))
