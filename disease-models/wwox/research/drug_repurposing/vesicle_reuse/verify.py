"""Offline cross-table checks on committed summaries only. Does not recompute the inputs."""
from pathlib import Path
import csv, json, hashlib, subprocess, re
from collections import Counter
home=Path(__file__).resolve().parent
def read(n):
    with open(home/(n+'.tsv'))as f:
        v=list(csv.DictReader(f,delimiter='\t'))
        assert v and all(None not in x and None not in x.values() for x in v),n
        return v
def count(rows,**filters):
    return sum(all(t[k]==str(v)for k,v in filters.items()) for t in rows)
def active(n,**filters):
    return [t for t in read(n)if all(t[k]==str(v)for k,v in filters.items())]
def check():
    f=read('first_check')
    assert len(f)==81 and len(read('first'))==324
    assert min(float(r['low'])for r in f)>.005
    assert len({(r['age'],int(r['policy'])%2,r['clock'],r['action'])for r in f})==29
    for name,n in zip(('original','coat','mix','both'),(16,48,48,144)):
        assert len(read('contrast_'+name))==n*2
    for tag,n in [('mix',27),('both',67)]:
        rows=active('feasible_'+tag,floor='0.1',allowSE=0)
        assert count(rows,possible=1)==n and count(rows,shared=1)==0
    assert count(read('sv_transfer'),peers=1625,atOrBelow=767)>0
    q=read('joint')
    assert count(q,oracle=0,split=0)==320
    assert count(q,oracle=0,split=0,ok=1)==2
    assert count(q,oracle=0,split=0,ok=1,matched=1)==0
    assert count(q,oracle=1,split=0,ok=1)==0
    assert count(q,oracle=0,split=1,ok=1)==244
    assert count(q,oracle=1,split=1,ok=1)==264
    u=active('synchronous',split=0)
    assert len(u)==50 and count(u,ok=1)==2 and count(u,simpleOK=1)==1
    t=read('sync_timing')
    assert len(t)==225 and count(t,rule='refit',ok=1)==2
    assert all(r['weight']=='0'for r in t if r['ok']=='1')
    b=read('mixture')
    assert len(b)==24 and count(b,early=1,feasible=1)==0
    assert count(b,early=0,mode='equal',rule='relaxed',feasible=1)==2
    boxes=read('frontier')
    for s in set(t['seed']for t in boxes):
        points=[float(t['lower'])for t in boxes if t['seed']==s]
        assert min(y-x for x,y in zip(points,points[1:]))>-1e-6 and 25<points[-1]<26
    c=read('combined')
    assert len(c)==len(set(t['id']for t in c))==90
    assert count(c,mechanism='NA',delivery='NA',tier='H')==50
    assert all(all(x[t]for t in 'protection activation endurance recovery stability'.split())for x in c)
    a=read('individual')
    assert Counter(t['goal']for t in a)==dict(crisi=116,sviluppo=116)
    assert count(a,qualified='no',shift=0)==232
    print('First use, paired clocks, RNA specificity, history, synchronous windows, mixtures and order coverage OK')
    a=read('moment_policy')
    assert len(a)==1280 and count(a,ok=1)==510
    for s,expected in [(0,[0,0]),(1,[140,28])]:
        u=active('moment_policy',split=s,oracle=0)
        assert [sum(min(float(t[k+'fit']),float(t[k+'test']))>=0 for t in u)for k in ('half','full')]==expected
    t=read('separable')
    assert len(t)==1800
    assert count(t,rule='refit',ok=1)==11
    assert all(t['weight']=='0'for t in t if t['ok']=='1')
    assert count(t,lag=0,exclusion=15,rule='refit',ok=1)==2
    assert count(t,lag=15,exclusion=0,rule='refit',ok=1)==0
    u=read('recent')
    assert len(u)==175 and count(u,commonOK=1)==8
    assert count(u,I=0,commonOK=1)==8 and count(u,I=0,E=0,commonOK=1)==2
    early=read('early')
    assert len(early)==8 and all(float(t['halfFit'])<0 and float(t['halfTest'])<0 for t in early)
    assert max(max(float(t['weight1']),float(t['weight2']))for t in early)<.42
    u=read('preserve')
    assert len(u)==300 and count(u,lag=0,split=0,ok=1)==0
    assert count(u,lag=15,split=0,action='both',ok=1)==2
    assert min(float(t['bestCost'])for t in active('preserve',lag=0,action='0.6'))>.0079
    print('Duration, separation, scheduling and precise pause-only tables OK')
    a=read('spread')
    assert len(a)==450 and count(a,rule='refit',ok=1)==4
    assert min(float(r['work']) for r in a)>.9991
    assert all(r['weight']=='0'for r in a if r['ok']=='1')
    b=read('preserve_time')
    assert len(b)==450
    for act,n in [('both',[2,1,0]),('0.8',[2,1,0]),('0.6',[4,4,1])]:
        assert [count(b,split=0,action=act,weight=w,ok=1)for w in (0,.5,1)]==n
    f=read('fixed')
    assert len(f)==count(f,ok=1)==12 and count(f,binding='I')==9
    for n in ('48','64'):
        assert len({r['rule']for r in f if r['i']==n})==1
    print('Variable delays, pure OFF timing and fixed stream checks OK')
    a=read('matched')
    assert len(a)==108 and len({(x['i'],x['seed'],x['on'],x['weight'])for x in a})==108
    for r in active('matched',on=1,weight=0):
        prior,=active('fixed',i=r['i'],seed=r['seed'])
        assert int(r['joint'])==int(prior['ok'])
        assert abs(float(r['floor'])-float(prior['floor']))<1e-8
    for k in ['48','64']:
        assert len({x['seed']for x in active('matched',i=k)})==6
    print('Frozen matched histories OK')
    a=read('reverse')
    assert len(a)==2*6*4*3
    for i,x in [(48,0),(64,30)]:
        assert sum(int(t['passOnOther'])for t in active('reverse',i=i,fitOn=0.7,target=1))==x
        assert max(float(t['margin'])for t in active('reverse',i=i,fitOn=0.6))<0
    assert len(list(home.glob('*.tsv')))==77
    assert len(list(home.glob('VR*.md')))==34
    print('Reverse fits and export coverage OK')
def graph():
    rows=[json.loads(p.read_text())for p in home.glob('*.finding.json')]
    assert len(rows)==len(set(t['id']for t in rows))==40
    for t in rows:
        path=home/t['source']
        assert t['source_blob']==subprocess.check_output(['git','hash-object',str(path)],text=True).strip()
        assert path.read_text().splitlines()[t['line']-1].strip()
    for path in [*home.glob('VR*.md'),home/'README.md',home/'reproduction.md']:
        for link in re.findall(r'\]\(([^ )]+)\)',path.read_text()):
            if '://' not in link:assert (home/link.split('#')[0]).is_file(),(path,link)
    print('Graph record sources and local note links OK')
if __name__=='__main__':
    check()
    graph()
