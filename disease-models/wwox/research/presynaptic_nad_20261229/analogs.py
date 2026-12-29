"""Paired source audit of the published screen. No synergy estimation or new ranking.
Pass paths to 41467_2024_50354_MOESM4_ESM.xlsx and 41467_2024_50354_MOESM7_ESM.xlsx.
"""
import hashlib,sys,statistics as st
from collections import defaultdict, Counter
from sheet import sheets, Path
from fraction_tables import emit

def book(i,sha):
    b=Path(sys.argv[i]).read_bytes()
    assert hashlib.sha256(b).hexdigest()==sha
    return dict(sheets(b))
d=book(1,'5fed304e64c8d4800e9422b068b9ba7199a4e6cbb74aa943eea68fb7e71192b2')['Sheet2']
src=book(2,'3cabf11284c419642c0ae16a0082356dbf147d27adfedf1ba17e5e0b3f18ca2c')
assert d['B3']=='Nicotinamide' and d['B59']=='55'
nam=float(d['C3'])
assert all(float(d[c+'3'])==nam for c in 'CFIL')
assert all(d[c+'13']==d[c+'14'] for c in 'ABCDEFGHIJKLMN')
pub={d['B'+str(i)]:i for i in range(60,3,-1)}
cols=['CD','FG','IJ','LM']
tags=[('5','0'),('5','1'),('50','0'),('50','1')]
def unroll(key,cols):
    a=src[key]
    for j in sorted(int(k[1:]) for k in a if k.startswith('A')and k!='A1'):
        yield j,tuple(a.get(c+str(j))for c in cols)
def calc(x,y):
    return min(y-max(x,nam),y-(x+nam-1),y-x*nam)
observed=defaultdict(list)
indices=defaultdict(list)
for j,(k,v,c,m) in unroll('SuppFig6','ABCD'):
    observed[k,c,m].append(float(v))
    indices[k,c,m].append(j)
sub=defaultdict(list)
for j,(k,v,c) in unroll('Fig7D','ABC'):
    sub[k,c].append(float(v))
assert set(k for k,c,m in observed if k.isdigit())=={str(i)for i in range(1,57)}
assert {'24'}==set(k for k,c,m in observed if k.isdigit())-set(pub)
pooled=[e for (k,c,m),v in observed.items() if k=='NAM'for e in v]
assert len(pooled)==166 and abs(st.mean(pooled)-nam)<1e-8
res=[];cases=defaultdict(dict);match=Counter();seen=[]
for k in ['EGCG']+list(map(str,range(1,57))):
    i=pub.get(k)
    a=[];b=[];agree=0
    for (c,m),(u,w) in zip(tags,cols):
        ys=observed[k,c,m]
        assert ys
        z=st.mean(ys)
        b.append(z)
        if i:
            x,n=float(d[u+str(i)]),float(d[w+str(i)])
            a.append(x)
            agree+=abs(z-x)<=0.00501 and n==len(ys)
            flag=int(abs(z-x)>0.00501 or n!=len(ys))
            if k!='EGCG':match[('L' if c=='5'else 'H')+m]+=flag
        else:x=n=flag='NA'
        res.append([k,i or 'NA','L' if c=='5'else 'H',m,x,n,round(z,6),len(ys),flag,','.join(map(str,indices[k,c,m]))])
    if k=='EGCG':continue
    if i:cases['summary'][k]=a
    cases['supp6'][k]=b
    if agree==4:cases['confirmed'][k]=b
    xx=Counter(sub[k,'5']);yy=Counter(observed[k,'5','0'])
    seen.append((k,sum(xx.values()),sum(yy.values()),sum((xx&yy).values())))
print('mismatches',match)
print('Fig7D lower singles',list(map(sum,zip(*(r[1:]for r in seen)))))
emit('analog_overlap','id n_7D n_S6 exact_intersection',seen)
emit('analog_means','compound summary_row level NAM summary n_summary source_mean n_source mismatch rows_SuppFig6',res)
sets=[];deltas=[]
for label,values in cases.items():
    for k,(a,b,c,e) in values.items():
        deltas.append([label,k,*[round(x,6)for x in [a,b,b-a,calc(a,b),c,e,e-c,calc(c,e)]]])
    for bound in (0,1.1,1.2,1.3,1.4):
        pool=[(k,v)for k,v in values.items() if min(v[0],v[2])>bound]
        for name,pred in [
            ('above_each',lambda x,y:y>max(x,nam)),
            ('above_both_models',lambda x,y:calc(x,y)>0),
            ('margin_005',lambda x,y:calc(x,y)>0.05)]:
            p,q,z=([k for k,v in pool if all(pred(*v[i:i+2])for i in idx)]for idx in [[0],[2],[0,2]])
            sets.append([label,len(values),bound,len(pool),name,len(p),len(q),len(z),','.join(z)or '-'])
emit('analog_deltas','version id xL pairL deltaL marginL xH pairH deltaH marginH',deltas)
emit('analog_counts','version total strict_bound eligible reference pass_L pass_H pass_both ids',sets)
# Remove one read independently in each arm. These extremes are diagnostic.
# Also test the largest multiplicative NAM reference consistent with an increment.
rows=[]
for k in ('39','55','48','53'):
    for c in ('5','50'):
        x,y=[observed[k,c,j]for j in ('0','1')]
        def loo(x):return [(sum(x)-v)/(len(x)-1)for v in x]
        a=[calc(m,n)for m in loo(x)for n in loo(y)]
        rows.append([k,'L' if c=='5'else 'H',len(x),len(y),len(a),*[
            round(u,6)for u in (st.mean(y)/st.mean(x),min(a),max(a))],sum(t>0 for t in a)])
emit('analog_omission','id arm n m pairs multiplicative_reference_limit min_margin max_margin positive_pairs',rows)
