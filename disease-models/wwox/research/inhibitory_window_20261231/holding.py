"""Waveform-level reanalysis, command denominator under voltage clamp. Currents in pA."""
import json,sys
from contrast import stats
from bulk import save
import numpy as np
from pathlib import Path
from collections import defaultdict
from current import choose
def observations(folder,begin,end):
    meta=[];rows=[]
    for i,(r,q55,q70) in choose(folder).items():
        if not begin<=i<=end:continue
        ex=r['ext_id']
        rec=json.loads((folder/'current'/(ex+'.json')).read_text())
        audit=rec.get('audit',{})
        assert rec['index']==i
        original=json.loads((folder/(ex+'.json')).read_text())
        meta.append([i,ex,q55,q70,rec.get('skip') or rec.get('error') or 'pass',*[audit.get(k,0)for k in 'protocol clock short overlap drive nonfinite retained unknown'.split()]])
        if 'audit' not in rec:continue
        assert rec['multipart8'] and rec['sha256']==original['sha256']
        with np.load(folder/'current'/(ex+'.npz'))as f:
            if len(f['meta'])==0:continue
            assert len(f['meta'])==audit['retained']
            for (s,d,c,rate,gap,own,other,on,h,ph,t),x,y in zip(f['meta'],f['a'],f['b'],strict=True):
                def mean(a,b,k=x):
                    return float(np.mean(k[(a+100)*5:(b+100)*5],dtype=float))
                base=mean(-40,-5)
                local=mean(-15,-2,y)
                data=dict(idx=i,sweep=int(s),arm=int(c),rate=int(rate),own=own,onset=on,h=h,ph=ph,t=int(t),both=q55 and q70,pass55=q55,valid=bool(t and abs(ph-t)<=5),base=base,sd=np.std(x[300:475]),shift=mean(-95,-60)-base)
                for pos,k in zip(['first','last'],[0,350]):
                    data[pos]=mean(k+4,k+16)-base
                    data[pos+'6']=mean(k+6,k+16)-base
                    data[pos+'20']=mean(k+20,k+40)-base
                data.update(late=mean(410,460)-base,far=mean(510,570)-base,offset=local-base,rel=mean(4,16,y)-local,abs=mean(4,16,y)-base)
                rows.append((data,x,y))
    return meta,rows
def vc_pass(v,rule):
    if not v['t']:return False
    if rule=='both':return v['both']
    if rule=='pass55':return v['pass55']
    if rule=='stable':return v['sd']<=10 and abs(v['shift'])<=5
    if rule=='prior':return v['own']>=500
    if rule=='pv':return v['arm']>=0
    if rule=='driver':return v['valid']
    return True
def vc_match(data,rule,blank=False):
    by=defaultdict(list)
    for v,x,y in data:
        if vc_pass(v,rule):by[v['idx'],v['sweep'],v['t']].append((v,x,y))
    for (i,s,t),rr in by.items():
        a=[r for r in rr if r[0]['arm']==1]
        b=sorted([r for r in rr if r[0]['arm']!=1],key=lambda r:r[0]['onset'])
        if blank:a,b=b[:1],b[1:]
        if not(a and b):continue
        assert len(a)==1
        yield i,s,t,a[0],b

def vc_by(data,rule,blank=False):
    features='shift first first6 first20 last last6 last20 late far offset rel abs'.split()
    by=defaultdict(list)
    for i,s,t,(a,_,_),b in vc_match(data,rule,blank):
        by[i,t].append([a[k]-np.mean([z[0][k]for z in b])for k in features])
    return features,{k:np.array(x)for k,x in by.items()if rule!='three' or len(x)>=3}

def calc(folder,out,begin,end,tag):
    meta,data=observations(folder,begin,end)
    summary=[];flow=[]
    for arm in [1,0,-1]:
        for t in [-55,-70,0]:
            a=[v for v,x,y in data if v['arm']==arm and v['t']==t]
            if not a:continue
            flow.append([arm,t,len(a),sum(v['valid'] for v in a),len(set(v['idx']for v in a)),sum(vc_pass(v,'stable')for v in a)])
    for rule in ['all','stable','driver','both','pass55','prior','pv','three','blank','blank_stable']:
        keys,by=vc_by(data,'stable'if rule=='blank_stable' else rule,rule.startswith('blank'))
        a={i for i,t in by if t==-55};b={i for i,t in by if t==-70}
        for mode,group in [('h55',a),('h70',b),('paired55',a&b),('paired70',a&b),('difference',a&b)]:
            if not group:continue
            x=[(by[i,-55].mean(0)-by[i,-70].mean(0)) if mode=='difference' else by[i,-55 if '55'in mode else -70].mean(0) for i in sorted(group)]
            for j,k in enumerate(keys):
                summary.append([rule,mode,k,len(group),sum(len(by.get((i,-55),[])) for i in group),sum(len(by.get((i,-70),[])) for i in group),*stats(np.array(x)[:,j])])
    save(out/(tag+'_vc.tsv'),'rule contrast measure experiments n55 n70 positive q25 median q75 mean leave_low leave_high',summary)
    save(out/(tag+'_vcflow.tsv'),'arm holding commands driver_matched experiments stable',flow)
    save(out/(tag+'_vcfiles.tsv'),'draw experiment qc55 qc70 status protocol clock short overlap drive nonfinite retained unknown',meta)
if __name__=='__main__':calc(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5])
