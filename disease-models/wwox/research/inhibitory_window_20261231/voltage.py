"""One event row per eligible presynaptic train with target in current clamp.
Amplitude positive = hyperpolarization, mV. Files of sweeps for local checks only.
"""
import numpy as np
from pathlib import Path
import json,csv,sys

def read(folder,begin,end):
    rows=list(csv.DictReader((folder/'draw.tsv').open(),delimiter='\t'))
    for i in range(begin,end+1):
        ep=rows[i]['ext_id']
        audit=folder/(ep+'.json')
        if not audit.exists():continue
        info=json.loads(audit.read_text())
        if 'audit' not in info:continue
        yield from readfile(folder/(ep+'.npz'),i)

def readfile(file_path,i):
    with np.load(file_path) as file:
        data=dict(file)
    if not len(data['meta']):return
    spikes=np.split(data['cs'],np.cumsum(data['ns'])[:-1])
    for (sweep,driver,c,r,gap,prev,drive),p,cs,x,y in zip(data['meta'],data['p'],spikes,data['a'],data['b'],strict=True):
        def m(v,a,b):
            return np.mean(v[int((a+100)*5):int((b+100)*5)],dtype=float)
        ns=np.array([sum((cs>=k)&(cs<k+8)) for k in p])
        clean=np.all(ns[:8]==1) and sum(cs<p[8])==8
        probe=ns[8]==1 and sum(cs>=p[8])==1
        base=m(x,-40,-5)
        local=m(y,-15,-2)
        v=dict(idx=i,sweep=int(sweep),driver=int(driver),arm=int(c),rate=int(r),gap=int(min([125,250,500,1000,2000,4000],key=lambda k:abs(k-gap))),gap_ms=gap,prev=prev,train=int(clean),probe=int(probe),hits=int(sum(ns[:8]>0)),extra=int(len(cs)-sum(ns>0)),target=int(drive))
        v.update(ref=base,shift=base-m(x,-95,-60),sd=np.std(x[300:475]),first=base-m(x,4,16),last=base-m(x,144,156),mid=base-m(x,160,200),late=base-m(x,200,250),far=base-m(x,300,360),offset=base-local,absolute=base-m(y,4,16),relative=local-m(y,4,16))
        yield v,x,y

def dataset(folder,start,end):
    return [v for v,x,y in read(folder,start,end)]

if __name__=='__main__':
    folder=Path(sys.argv[1])
    vv=dataset(folder,int(sys.argv[2]),int(sys.argv[3]))
    with (folder/'opportunities.tsv').open('w')as f:
        out=csv.DictWriter(f,fieldnames=list(vv[0]),delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(vv)
    key='shift first last mid late far offset absolute relative'.split()
    print('signed mV',*key)
    for arm in [1,0,-1]:
        arr=[v for v in vv if v['arm']==arm]
        ok=[v for v in arr if v['train'] and not v['target'] and -65<=v['ref']<=-45]
        if not arr:continue
        print(arm,len(arr),sum(v['train'] for v in arr),len(ok),sum(v['probe'] for v in ok),np.round([np.nanmean([v[k]for v in ok]) for k in key],4))
