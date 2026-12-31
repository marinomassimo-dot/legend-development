"""Successive inputs to the same target. Descriptive paired contrasts only.
Units are microvolts (IC, inverted) and picoamperes (VC). Independent outcomes within a
sweep are never assumed. Unassigned gaps are excluded.
"""
from sequence import *
import numpy as np
meas=('signal','background','net','raw','rawbg','rawnet')
def scores(rr):
    if not rr or not all(finite(rr[z])for z in [11,14,16,17]):return np.full(6,np.nan)
    m=-1e6 if rr[5]=='ic'else 1e12
    a,b,c,d=[m*rr[z] for z in [16,17,11,14]]
    return np.array([a,b,a-b,c,d,c-d])
def flatten(keys,x):return dict(zip(keys,x))
def assemble(r,t,n):
    # Every later condition and every negative control has the same selected sweeps.
    if r['body']!=0:return
    if r['strict']:
        ans=dict(test='self',A=r['pair'],B=r['pair'],cls=r['cls'],slice=r['slice'],target=r['target'],rec=r['rec'],
                t=r['elapsed'],hold=1000*t[0][6],mode=r['mode'],gap=r['gap'],own=int(r['own']>0),other=int(r['other']>0),
                partner=int(r['converging']>0),preOwn=int(r['pre_own']>0),pv=r['pv'])
        for name,record in [('first',t[0]),('eight',t[7]),('probe',t[8])]:
            ans.update(flatten([name+'_'+k for k in meas],scores(record)))
        yield ans
    if not n or not n['prev_strict']:return
    init=n['initial']
    ans=dict(test='next',A=n['neighbor'],B=r['pair'],cls=r['cls'],slice=r['slice'],target=r['target'],rec=r['rec'],
            t=r['elapsed'],hold=1000*t[0][6],mode=r['mode'],gap=n['neighbor_gap'],own=r['pre_own'],preOwn=int(r['pre_own']>0),
            pv=n['bothPV'],prev=n['preceding'],lag=n['last_bin'],ms=n['last'],init=n['early_ok'])
    for name,value in [('first',scores(init)if n['early_ok']else np.full(6,np.nan)),('prev',np.mean([scores(a)for a in n['block']],axis=0)),('probe',scores(t[0]))]:
        ans.update(flatten([name+'_'+k for k in meas],value))
    yield ans
def select_task(g,query):
    for r in g:
        gap=r['gap']
        if query.startswith('own_'):
            if gap not in [125,250,500,1000,2000,4000]:continue
            if gap<=250:
                if query.endswith('quiet') and r['other']:continue
                if query.endswith('noSelf') and r['own']:continue
                yield r,'ref'
                continue
            if query=='own_long' and gap>=1000:yield r,'alt'
            if query=='own_longSelf' and gap>=1000 and r['own']:yield r,'alt'
            if query=='own_longnoSelf' and gap>=1000 and not r['own']:yield r,'alt'
            if query=='own_longquiet' and gap>=1000 and not r['other']:yield r,'alt'
            if query=='own_'+str(int(gap)):yield r,'alt'
        else:
            if r['lag']!=int(query.split('_')[1]):continue
            if query.endswith('init') and not r['init']:continue
            if query.endswith('short'):
                if r['prev']=='four' and gap in [125,250,500]:
                    yield r,'ref' if gap in [125,250] else 'alt'
                continue
            yield r,'ref' if r['prev']=='four' else 'alt'
def contrast(rows,test):
    queries=(['own_long','own_longSelf','own_longnoSelf','own_longquiet','own_500','own_1000','own_2000','own_4000'] if test=='self' else
            ['prev_'+str(ms)+q for ms in [250,150]for q in ('','_init','_short')])
    fields=['t','hold','preOwn']+[s+'_'+m for s in ('first','eight'if test=='self'else 'prev','probe')for m in meas]
    for query in queries:
        samples=defaultdict(list)
        for r,arm in select_task(rows,query):samples[route(r),arm].append([r[k]for k in fields])
        routes=sorted({id for id,a in samples})
        for minimum in [1,3]:
            h=defaultdict(list)
            for key in routes:
                group=[samples[key,a] for a in ('ref','alt')]
                if min(map(len,group))<minimum:continue
                c,sl,y,a,b,mode=key
                x,z=[np.mean(v,axis=0) for v in group]
                h[c,mode,sl,y].append((np.array([x,z,z-x]),len(group[0]),len(group[1])))
            u=defaultdict(list)
            for (c,m,sl,y),z in h.items():
                u[c,m,sl].append((np.mean([v[0]for v in z],axis=0),sum(v[1]for v in z),sum(v[2]for v in z),len(z)))
            for (c,m,sl),g in u.items():
                x=np.mean([v[0]for v in g],axis=0)
                record=dict(test=query,minimum=minimum,cls=c,mode=m,slice=sl,targets=len(g),routes=sum(v[3]for v in g),nref=sum(v[1] for v in g),nalt=sum(v[2]for v in g))
                for name,p in zip(('ref','alt','diff'),x):record.update(flatten([name+'_'+k for k in fields],p))
                yield record
def serialize(r):
    return {k:(round(float(v),6)if finite(v)else '') if isinstance(v,(float,np.floating)) else v for k,v in r.items()}
def summarize(data):
    groups=defaultdict(list)
    for r in data:groups[r['test'],r['minimum'],r['cls'],r['mode']].append(r)
    for (q,a,c,m),z in groups.items():
        t=dict(test=q,minimum=a,cls=c,mode=m,slices=len(z),**{field:sum(r[field]for r in z)for field in ('targets','routes','nref','nalt')})
        for feature in ['probe_signal','probe_background','probe_net','probe_rawnet','first_net','eight_net'if q.startswith('own')else 'prev_net','hold','t','preOwn']:
            dim='preceding' if feature in ['prev_net','eight_net'] else feature
            x=np.array([r['diff_'+feature]for r in z])
            t[dim+'_median']=np.median(x);t[dim+'_up']=int((x>0).sum()) if np.isfinite(x).all()else ''
            if feature=='probe_net':
                for arm in ['ref','alt']:t[arm+'_median']=median(r[arm+'_'+feature]for r in z)
                t['probe_mean']=np.mean(x)
                t['probe_loo_low']=min(median(np.delete(x,j))for j in range(len(x)))if len(x)>1 else ''
                t['probe_loo_high']=max(median(np.delete(x,j))for j in range(len(x)))if len(x)>1 else ''
        yield t
if __name__=='__main__':
    out=Path(sys.argv[1])
    g=[x for r,t,n in allruns(len(sys.argv)>2) for x in assemble(r,t,n)]
    for test in ('self','next'):
        z=select(g,test=test);h=list(contrast(z,test))
        if z:dump(out/('rec_'+test+'.tsv'),[serialize(r)for r in z])
        if h:dump(out/('slice_'+test+'.tsv'),[serialize(r) for r in h])
        if h:dump(out/('summary_'+test+'.tsv'),[serialize(r) for r in summarize(h)])
