"""Offline cross-table checks. Run with Python 3.12 without -O from this directory."""
from pathlib import Path
import csv,sys,json,hashlib,subprocess,re
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")
def rows(n):
    with open(n+'.tsv') as f:return list(csv.DictReader(f,delimiter='\t'))
def subset(n,**filters):
    return [r for r in rows(n)if all(r[k]==str(v)for k,v in filters.items())]
def one(n,**filters):
    row,=subset(n,**filters)
    return row
def digest(b):return hashlib.sha256(b).hexdigest()
tabs=sorted(Path('.').glob('*.tsv'))
assert len(tabs)==352
lines=0
for t in tabs:
    with t.open() as f:
        rd=csv.reader(f,delimiter='\t')
        h=next(rd)
        assert len(h)==len(set(h)),t
        for row in rd:
            assert len(row)==len(h),t
            lines+=1
    if len(sys.argv)>1:assert t.read_bytes()==(Path(sys.argv[1])/t).read_bytes(),t
print(len(tabs),"tables",lines,"records", "compared" if len(sys.argv)>1 else "local")
for sym in ('WWOX','V0','V1','energy','ves','RAVE'):
    def raw(g):return one('tian_raw',rule='all',guide=g,lane=0,feature=sym)
    c=raw('control')
    for col in ['profiles','UMI','hits']:
        assert int(raw('both')[col])==sum(int(raw(g)[col]) for g in ['WWOX_i3','WWOX_i4'])
        assert int(c[col])==sum(int(r[col]) for r in subset('tian_raw',rule='all',lane=0,feature=sym) if r['guide'].startswith('non-targeting'))
    for g in ['WWOX_i3','WWOX_i4']:
        a=raw(g);f=int(a['hits'])*int(c['UMI'])/(int(a['UMI'])*int(c['hits']))
        assert abs(f-float(one('tian_effects',guide=g,rule='all',method='pseudobulk',feature=sym)['fold']))<1e-8
assert raw('both')['profiles']=='93' and c['profiles']=='437'
assert one('c381_inputs')['mismatch']=='0'
assert .394<float(one('c381_screen',symbol='WWOX')['BH_recomputed'])<.396
for act,n in enumerate([166,91,56,16],start=1):
    a=subset('joint_benefit',eligible=1,action=act)
    assert len(a)==347 and sum(float(v['lowI'])>=.02 for v in a)==n
    assert not any(float(v['lowI'])>=.02 and float(v['highE'])<=.005 for v in a)
    assert all(int(v['both'])==0 for v in a)
g=subset('state_grid',eligible=1,action='23',window='course',limit=0)
assert len(g)==157
sel=lambda r:tuple(r[v] for v in ['pool','rate','gap','policy','clock'])
base={sel(a)for a in g if int(a['extremes'])}
assert len(base)==24
w=subset('window_cases',rule='separate',bonus=0)
passed=lambda n:{sel(a)for a in w if int(a['bouts'])==n and int(a['pass'])}
assert len(passed(16))==5 and passed(16)<=passed(4)<=base
assert not subset('window_cases',**{'pass':1},bonus=.001)
assert [int(r['pass'])for r in subset('retention_summary',bouts=16)]==[5,5,5,5,4,1,0]
assert [int(r['eligible'])for r in subset('retention_summary',bouts=16)]==[5]*7
for g,n in [(1,0),(4,66),(8,123)]:
    z=one('converge_summary',width=g,separate=0,I='linear',E='hundredth')
    assert int(z['tolerant'])==int(z['hiddenPoint'])==n
    p=subset('converge_bounds',width=g,separate=0)
    assert sum(float(r['lowI_linear'])>=.02 and float(r['upperE_hundredth'])<=.005 and float(r['peakE_linear'])>.005 for r in p)==n
assert all(r['strict']==r['nominalStrict']=='0'for r in rows('converge_summary'))
for s,n in [('Baf',347),('Con',345),('Diph',347),('SidK',305)]:
    q=subset('empirical_load_cases',series=s,**{'class':'I'})
    assert len(q)==347
    assert sum(float(r['d_late_post'])+3*float(r['se_late_post'])<0 for r in q)==n
    if s=='Baf':assert sum(float(r['d_late_off'])-3*float(r['se_late_off'])>0 for r in q)==117
for f in Path('.').glob('*.md'):
    for path in re.findall(r'\]\(([^ )#]+)',f.read_text()):
        if ':' not in path:assert Path(path).exists(),(f,path)
nodes={}
for f in Path('.').glob('*.finding.json'):
    d=json.loads(f.read_text());name=d['id'];assert name not in nodes;nodes[name]=d
    data=Path(d['source']).read_bytes()
    assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==d['source_blob'],name
    assert re.match(r'[1-4]\. ',data.decode().splitlines()[d['line']-1]),name
todo=['vesicle-modes-decision'];seen=set()
while todo:
    item=todo.pop()
    if item in seen:continue
    seen.add(item)
    todo.extend(x.split(':',1)[1]for x in nodes[item]['related'] if x.startswith('finding:vesicle-modes-'))
assert set(nodes)==seen,sorted(set(nodes)-seen)
assert len(rows('portfolio_pairs'))==88 and len(rows('portfolio_single'))==232
print('Reachable findings',len(nodes),'declared relations',sum(len(r['related']) for r in nodes.values()))
print('Contrasts, thresholds, numerator and denominator checks passed')
# Sensitivity after the primary VM91 choice. Preserve every fixed work gate.
for a in range(1,5):
    q=subset('joint_benefit',action=a,eligible=1)
    assert len({tuple(r[k] for k in ['pool','rate','gap','policy','clock'])for r in q})==347
    for floor in (.005,.01,.02,.03):
        x=[float(r['highE']) for r in q if float(r['lowI'])>=floor]
        print('ON scale',[1,.7,.6,.4][a-1],floor,len(x),min(x,default=None),*[sum(t<=m for t in x)for m in (0,.005,.01,.02)])
