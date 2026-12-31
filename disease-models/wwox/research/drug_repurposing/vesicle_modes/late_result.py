"""Reconcile OFF-only series and retain four-series decision envelopes."""
from tools_vt import *
import numpy as np
from itertools import product
from collections import defaultdict
def process(root,prior):
    keys='series pool requests_s gap policy stage clock'.split()
    def k(r):return tuple(r[z]for z in keys)
    dat={};rows=[];cases=[];checked=[]
    for f in sorted(root.glob('*_32768.tsv')):
        comp={k(t):t for t in tsv(prior/f.name) if t['change']=='0'}
        diff=np.zeros(4);n=0
        for r in tsv(f):
            key=k(r);a=int(r['change'])
            if a==1:
                diff=np.maximum(diff,[abs(float(r[z])-float(comp[key][z])) for z in ('fusions','baseline','gain','SE')]);n+=1
            q=(key[0],*(int(z)if i!=2 else float(z) for i,z in enumerate(key)if i),a)
            assert q not in dat
            dat[q]={z:float(v)for z,v in r.items()if z!='series'}
        assert n==1920 and diff.max()<1e-8
        checked.append([f.name,n,*diff,sha(f),sha(prior/f.name)])
    assert len(checked)==4
    write('late_audit','source matches deltaFusion deltaCargo deltaChange deltaSE hash prior',checked)
    labs=sorted({x[0]for x in dat})
    for pool,rate,gap,policy,c,a in product([8,24,64],[.1,.3,1.,3.,10.],[2,10,30,120],range(4),[0,2],range(1,5)):
        vals=[]
        for tag in labs:
            v=[]
            for h in [1,2]:
                r,s=[dat[tag,pool,rate,gap,policy,h,clock,a]for clock in (c,c+1)]
                delta=dat[tag,pool,rate,gap,policy,h,c+1,2]['gain']-dat[tag,pool,rate,gap,policy,h,c+1,3]['gain']
                v.append([s['fusions'],min(s['baseline'],r['baseline']),s['gain']-3*s['SE'],r['gain']+3*r['SE'],s['used'],s['retrieved'],s['eligible'],s['requested'],s['gain'],r['gain'],delta-3*s['se_pair']])
            vals.append(v)
        x=np.array(vals);m=x.mean(0)
        low=x[:,:,2].min(0);high=x[:,:,3].max(0)
        ok=x[:,:,0].min()>=.98 and x[:,:,1].min()>=.1
        e=high.max()<=.005;both=ok and e and low.min()>=.02
        rows.append([pool,rate,gap,policy,c,a,int(ok),int(e),int(both),*low,*high,*m[0,4:7],*m[:,7],*m[:,8],*m[:,9],*x[:,:,10].min(0)])
    write('late_cases','pool rate gap policy clock action ok guard both earlyI lateI earlyE lateE used available idle ask1 ask2 I1 I2 E1 E2 extra1 extra2',rows)
    agg=[]
    for a,r in product(range(1,5),[-1,0,1,2,3]):
        x=np.array([v for v in rows if v[5]==a and (r==-1 or v[3]==r)])
        u=x[x[:,6]>0];lo=u[:,9:11]>=.02;safe=u[:,7]>0
        agg.append([a,r,len(x),len(u),*lo.sum(0),lo.all(1).sum(),*lo[safe].sum(0),u[:,8].sum(),*np.median(u[:,13:22],axis=0),*(u[:,22:24]>=.02).sum(0)])
    write('late_counts','action start configs ok early late durable earlySafe lateSafe both medianUsed medianReady medianIdle queried1 queried2 I1 I2 E1 E2 extra1 extra2',agg)
if __name__=='__main__':process(*map(Path,sys.argv[1:]))
