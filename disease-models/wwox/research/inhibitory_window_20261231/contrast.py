"""Aggregate public mouse current-clamp voltage. Time windows defined in voltage.py.
Never treat several sweep responses or control drivers as independent animals.
"""
from pathlib import Path
from collections import Counter,defaultdict
import numpy as np,sys,json,csv
from voltage import dataset
from bulk import save
features=['shift','first','last','mid','late','far','offset','absolute','relative']
probe=['offset','absolute','relative']
limits=['main','all','narrow','stable','prior','pv','three','first_only','second_only','gap250','gap4000']
def valid(v,rule='main',key='first'):
    if not np.isfinite(v[key]):return False
    if rule=='all':return True
    if v['target'] or not v['train'] or not -65<=v['ref']<=-45:return False
    if key in probe and not v['probe']:return False
    if rule=='narrow':return -60<=v['ref']<=-48
    if rule=='stable':return v['sd']<.35 and abs(v['shift'])<.5
    if rule=='prior':return v['prev']>=240
    if rule=='pv':return v['arm']>=0
    if rule.startswith('gap'):return v['gap']==int(rule[3:])
    return True

def match(rows,rule,key):
    by=defaultdict(list)
    for v in rows:
        if valid(v,rule,key):by[v['idx'],v['sweep']].append(v)
    for (i,s),rr in by.items():
        a=[v for v in rr if v['arm']==1]
        b=[v for v in rr if v['arm']<=0]
        if not (a and b):continue
        assert len(a)==1 and all(v['gap']==a[0]['gap']for v in b)
        if rule=='first_only':b=[v for v in b if v['prev']>=1000]
        if rule=='second_only':b=[v for v in b if v['prev']<1000]
        if b:yield i,s,a[0],b
def contrast(rows,rule,key):
    rr=defaultdict(list)
    for i,_,a,b in match(rows,rule,key):
        x=a[key];y=np.mean([v[key] for v in b])
        rr[i].append([x,y,x-y])
    return {i:np.array(x) for i,x in rr.items() if len(x)>=(3 if rule=='three' else 1)}
def stats(y):
    x=np.array(y)
    if not len(x):return ['-']*7
    a,b,c=np.percentile(x,[25,50,75])
    t=[np.median(np.delete(x,j))for j in range(len(x))] if len(x)>1 else [np.nan]
    return [int(sum(x>0)),*[round(float(k),6) if np.isfinite(k) else '-' for k in (a,b,c,np.mean(x),min(t),max(t))]]
def aggregate(folder,out,begin,end,tag):
    folder=Path(folder);out=Path(out)
    rows=dataset(folder,begin,end)
    info=[];flow=[];meas=[];diff=[];acc=[];signs=[]
    assert rows
    selected=list(csv.DictReader((folder/'draw.tsv').open(),delimiter='\t'))[begin:end+1]
    for j,row in enumerate(selected,begin):
        ex=row['ext_id']
        rec=json.loads((folder/(ex+'.json')).read_text())
        audit=rec.get('audit',{})
        assert rec['index']==j
        if 'audit' in rec:assert rec['multipart8'] and audit.get('retained',0)==sum(1 for v in rows if v['idx']==j)
        info.append([j,ex,row['pair_id'],rec.get('size','-'),rec.get('sha256','-'),rec.get('skip') or rec.get('error') or 'pass',*[audit.get(k,0)for k in 'protocol clock short overlap drive nonfinite retained'.split()]])
    for arm in [1,0,-1]:
        raw=[v for v in rows if v['arm']==arm]
        for rule in ['all','main','stable','prior','narrow']:
            t=[v for v in raw if valid(v,rule)]
            flow.append([arm,rule,len(t),len(set(v['idx'] for v in t)),sum(v['train'] for v in t),sum(v['probe'] for v in t),sum(v['target'] for v in t),sum(v['hits'] for v in t),sum(v['extra'] for v in t)])
            for key in features:
                d=defaultdict(list)
                for v in t:
                    if valid(v,rule,key):d[v['idx']].append(v[key])
                acc.append([arm,rule,key,sum(map(len,d.values())),len(d),*stats([np.mean(a) for a in d.values()])])
    for rule in limits:
        for key in features:
            rr=contrast(rows,rule,key)
            for col,s in enumerate(['connected','other','difference']):
                y=[v[:,col].mean() for v in rr.values()]
                meas.append([rule,key,s,sum(map(len,rr.values())),len(rr),*stats(y)])
            if key=='relative':
                by=defaultdict(list)
                for i,_,a,b in match(rows,rule,key):
                    if i not in rr:continue
                    y,z=a['relative'],a['absolute']
                    assert np.isclose(y+a['offset'],z)
                    by[i].append([y,z])
                for thresh in [0,.05,.1]:
                    n=sum(len(v)for v in by.values())
                    y=[np.mean(v,axis=0) for v in by.values()]
                    count=lambda a,b:int(a*b<0 and min(abs(a),abs(b))>thresh)
                    signs.append([rule,thresh,n,sum(count(a,b) for sub in by.values()for a,b in sub),len(y),sum(count(a,b)for a,b in y)])
    for key in features:
        a,b=[contrast(rows,k,key) for k in ['gap250','gap4000']]
        group=sorted(a.keys()&b.keys())
        for col,s in enumerate(['connected','other','difference']):
            z=[a[k][:,col].mean()-b[k][:,col].mean() for k in group]
            diff.append([key,s,len(z),*stats(z)])
    for name,title,values in [
        ('files','draw experiment pair bytes sha256 status protocol clock short overlap drive nonfinite retained',info),
        ('flow','arm rule commands experiments eight_success probe_success target_spike eight_hits extras',flow),
        ('alone','arm rule window commands experiments positive q25 median q75 mean leave_low leave_high',acc),
        ('paired','rule window signal sweeps experiments positive q25 median q75 mean leave_low leave_high',meas),
        ('short_long','window signal experiments positive q25 median q75 mean leave_low leave_high',diff),
        ('opposite','rule minimum sweeps opposite experiments opposite_exp',signs)]:
        save(out/(tag+'_'+name+'.tsv'),title,values)
if __name__=='__main__':aggregate(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5])
