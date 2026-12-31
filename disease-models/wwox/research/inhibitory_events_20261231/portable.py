"""Offline cross-checks on public aggregates. Standard Python 3, no downloads or writes."""
from pathlib import Path
import csv,json,hashlib,statistics as st,math
from collections import Counter
p=Path(__file__).resolve().parent
def read(n):
    with (p/(n+'.tsv')).open()as f:return list(csv.DictReader(f,delimiter='\t'))
def check(x,y):
    if not math.isclose(x,float(y),rel_tol=1e-5,abs_tol=1e-4):raise ValueError((x,y))
def selected(n,**filters):
    return [v for v in read(n)if all(v[k]==a for k,a in filters.items())]
def one(n,**filters):
    a,=selected(n,**filters)
    return a
def vector(row):
    return [int(row[k])for k in 'C1 C2 K1 K2 K3 K4'.split()]
def ratio(a,b,t):
    v=[n/d for n,d in zip(a,b)]
    def f(i):
        return st.geometric_mean(v[j]for j in range(2,6)if i!=j)/st.geometric_mean(v[j]for j in range(2)if i!=j)
    omit=list(map(f,range(6)))
    for k,i in zip(('fold','omit_min','omit_max'),(f(-1),min(omit),max(omit))):check(i,t[k])
    return f(-1)
assert sum(int(x['reads'])for x in read('link_audit'))==252931601
assert [(r['run'],r['reads'],r['bases'])for r in read('link_audit')]==[(r['run'],r['reads'],r['bases'])for r in read('iso_libraries')]
for q in ('exact','Q20'):
    def v(k):return vector(one('link_counts',site=k,quality=q))
    a,b,c=map(v,['spliceA','B','spliceC'])
    f=ratio(a,b,one('link_folds',site='spliceA',quality=q,ref='B'))
    ratio([x+y for x,y in zip(a,c)],b,one('link_folds',site='AplusC',quality=q,ref='B'))
    def y(k):return vector(one('iso_sites',site=k,quality=q))
    z=ratio(y('GABBR2'),y('GABBR1'),one('iso_genes',target='GABBR2',quality=q,ref='GABBR1'))
    print(q,'linked A/B',round(f,4),'B2/B1',round(z,4))
for cls in ['in','ex']:
    for test in ('all','same_command','peak2'):
        h=selected('train_slices',design='paired',cls=cls,sub=test)
        if not h:continue
        values=[float(v['p9'])-st.mean(float(v[f'p{i}'])for i in range(1,9)) for v in h]
        z=one('train',design='paired',cls=cls,sub=test,measure='voltage')
        check(st.median(values),z['adjusted'])
        check(sum(v>0 for v in values),z['positive'])
        check(len({r['slice']for r in h}),z['slices'])
assert len(read('relay_paths'))==12 and len(selected('relay_paths',direct_type='in'))==10
assert {r['sync']for r in read('latepath')}-{r['sync']for r in read('relayvolt')}=={'212167'}
a=read('portfolio')
assert len(a)==len({r['id']for r in a})==90 and len(selected('portfolio',recovery='Gap'))==81
cards=[json.loads(i.read_bytes())for i in p.glob('*.finding.json')]
for card in cards:
    b=(p/card['source']).read_bytes()
    assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==card['source_blob']
    assert b.splitlines()[card['line']-1] and card['limits'] and card['show_limits']
print(len(cards),'source anchors valid. Train, relay and inventory cross-checks passed.')
a=[r for r in selected('local_overlap',quality='exact')if {r['observed'],r['check']}=={'spliceA','spliceAout'}]
assert len(a)==12 and sum(int(r['n'])-int(r['both'])for r in a)==105 and sum(int(r['outside'])for r in a)==99
for m in ['hip_S','hip_N','hip_global','ctx_S']:
    a=selected('kinase_tpm',model=m)
    def center(v):
        return st.geometric_mean(float(r['S'])/float(r['L']) for r in a if ('KO'in r['library'])==v)
    check(center(True)/center(False),one('kinase_balance',model=m,variable='S_L')['fold'])
r=selected('kinase_human',quality='Q20')
assert len(r)==6 and sum(int(v['L_join'])==0 for v in r)==1 and all(v['S_L_fold']=='NA' for v in r)
for v in read('tonic'):
    check(float(v['next'])/float(v['first']),v['ratio'])
assert len(read('evidence_overlap'))==2*len(cards)-1
print('Adjacent junction support, Adk denominators, response geometry and internal links verified.')
total=uncapped=0
for table in p.glob('*.tsv'):
    with table.open()as f:
        q=csv.reader(f,delimiter='\t')
        h=next(q)
        assert len(h)==len(set(h))
        n=0
        for line in q:
            assert len(line)==len(h)
            if set(line).intersection({'NaN','nan','inf','-inf'}):
                assert [(k,x)for k,x in zip(h,line)if x in ('NaN','nan','inf','-inf')]==[('cap','inf')]
                uncapped+=1
            n+=1
        assert n>0
        total+=n
assert total==231281 and uncapped==230
print(total,'data rows checked. Unbounded pairing windows:',uncapped)
