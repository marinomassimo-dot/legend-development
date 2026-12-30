"""Within-library analyses. No inference from exchange of technical runs as animals."""
from statistics import mean,median
from itertools import combinations,product
from pathlib import Path
from collections import defaultdict
from links import save,read
import sys,math
def record(k,t,s):
 ctrl=[i for i in range(10)if t[i]['label']=='WT']
 loss=[i for i in range(10)if t[i]['label']=='P47T']
 group=lambda members:[s[j] for j in members]
 a,b=group(ctrl),group(loss)
 delta=mean(b)-mean(a)
 omitted=[mean([s[j]for j in loss if j!=z])-mean([s[j]for j in ctrl if j!=z]) for z in range(10)]
 def sex(i):return [j for j in range(10)if t[j]['sex']==i]
 def by(I,X):return mean([s[j]for j in I if j in X])-mean([s[j]for j in I if j not in X])
 m,f=sex('M'),sex('F')
 assert len(m)==len(f)==5 and len(set(loss)&set(m))==2
 dm,df=by(m,loss),by(f,loss)
 eq=(dm+df)/2
 mm=[by(m,x)for x in combinations(m,2)]
 ff=[by(f,y)for y in combinations(f,3)]
 ge=sum(abs((x+y)/2)>=abs(eq)-1e-10 for x,y in product(mm,ff))
 return [*k,mean(a),mean(b),delta,min(omitted),max(omitted),median(b)-median(a),dm,df,eq,ge]
def comp(d,o):
 meta=read(d/'qc.tsv')
 full=len(meta)==20
 assert len(meta) in (10,20)
 assert len({r['srr']for r in meta})==len(meta)
 tab=read(d/'observed.tsv')
 groups={k:sorted([r for r in meta if r['run_order']==k],key=lambda t:t['gsm'])for k in ('1','2')}
 units=groups['1']
 assert len(units)==10 and len(set(x['gsm']for x in units))==10
 if full:
    assert {r['gsm']for r in groups['2']}=={r['gsm']for r in units}
    assert [r['label']for r in units]==[r['label']for r in groups['2']]
 common=['1','2','sum']if full else ['1']
 nreads={r['srr']:int(r['reads'])for r in meta}
 obs=defaultdict(dict)
 for x in tab:
    assert x['role']not in obs[x['srr'],x['gene']]
    obs[x['srr'],x['gene']][x['role']]=x
 raw=[];stats=[];keep={};pairs=[]
 for order,quality in product(common,['n','high']):
    for g in sorted(set(x['gene']for x in tab)):
        cols=defaultdict(list)
        for i,u in enumerate(units):
            sel=[groups[j][i]['srr']for j in (('1','2')if order=='sum' else [order])]
            denom=sum(nreads[z]for z in sel)
            sets=[set(obs[z,g])for z in sel]
            val={a:sum(int(obs[z,g][a][quality])for z in sel)for a in set.intersection(*sets)}
            E,S,L=[val[a]for a in ('enter','skip','leave')]
            B=S+val.get('alt_enter',0)+val.get('short_entry',0)
            A=E
            def prop(n,b):return 100*n/(n+b)if n+b>0 else None
            def add(name,v):cols[name].append(v)
            add('enter',prop(A,B))
            add('skip_only',prop(E,S))
            # Snap25 'skip' is entry to exon 5a. It never counts as an exit.
            # Atp2b2 here compares the 127-base exit with skipping only.
            competing={'Snap25':['alt_leave'],'Atp6v0a1':['alt_leave','skip'],
                       'Gabrg2':['skip'],'Nptn':['skip'],'Atp2b2':['skip']}
            add('leave',prop(L,sum(val[v]for v in competing[g])))
            if g=='Atp2b2':
                I,T,U=[val[x]for x in ('inner','short_exit','short_entry')]
                add('inner_skip',prop(I,S));add('direct_skip',prop(T,S))
                add('inner_given_172',prop(I,T))
                if order=='2':
                    add('second_end',prop(L+val['exit55']+val['exit58'],T))
            if g=='Nptn':add('alt',prop(E,S+val['alt1']+val['alt2']))
            if g=='Atp6v0a1':
                add('alt',prop(E,B+val['other']))
                add('length',prop(E/79,S/82+val['alt_enter']/79))
            for r,c in val.items():add(r+'_rpm',c*1e6/denom)
            raw.append([order,quality,g,u['gsm'],u['label'],u['sex'],denom,A,B,prop(A,B)if A+B else 'NA'])
        for name,v in sorted(cols.items()):
            assert len(v)==10
            if None in v:continue
            k=(order,quality,g,name)
            keep[k]=v
            stats.append(record(k,units,v))
 if full:
    for (order,q,g,name),v in keep.items():
        if order!='1' or ('2',q,g,name) not in keep:continue
        w=keep['2',q,g,name]
        diff=[abs(x-y)for x,y in zip(v,w)]
        pairs.append([q,g,name,mean(diff),median(diff),max(diff),units[diff.index(max(diff))]['gsm']])
 save(o/'adult_by_label.tsv','order quality gene gsm label sex reads includes other share_pp',raw)
 save(o/'adult.tsv','order quality gene metric WT P47T change low high median_change male female equal extreme_of100',stats)
 save(o/'stability.tsv','quality gene metric mean_absolute median_absolute maximum_absolute largest_at',pairs)
if __name__=='__main__':comp(*map(Path,sys.argv[1:]))
