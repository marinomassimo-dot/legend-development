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
            if a==1 and r['stage']!='3':
                diff=np.maximum(diff,[abs(float(r[z])-float(comp[key][z])) for z in ('fusions','baseline','gain','SE')]);n+=1
            q=(key[0],*(int(z)if i!=2 else float(z) for i,z in enumerate(key)if i),a)
            assert q not in dat
            dat[q]={z:float(v)for z,v in r.items()if z!='series'}
        assert n==2880 and diff.max()<1e-8
        checked.append([f.name,n,*diff,sha(f),sha(prior/f.name)])
    assert len(checked)==4
    write('joint_audit','source matches deltaFusion deltaCargo deltaChange deltaSE hash prior',checked)
    lookup=sorted({x[0]for x in dat})
    for pool,rate,gap,policy,c,a in product([8,24,64],[.1,.3,1.,3.,10.],[2,10,30,120],range(4),[0,2],range(1,5)):
        vals=[];eff=[]
        for tag in lookup:
            b=[[dat[tag,pool,rate,gap,policy,h,clock,a]for h in range(4)]for clock in (c,c+1)]
            y,z=b
            def lo(r):return r['gain']-3*r['SE']
            def hi(r):return r['gain']+3*r['SE']
            common=min(t['fusions']for t in y)
            floor=min(t['baseline']for t in y+z)
            vals.append([common,floor,lo(z[2]),hi(z[2]),max(map(hi,y[:3])),lo(z[3]),hi(y[3]),z[2]['gain'],y[2]['gain']])
            r=z[3]
            req=rate*80;v=r['base_time'];w=r['new_time'];i=r['baseline']*req;j=i+r['gain']*req
            assert min(v,w)>=0 and min(i,j)>0
            if v==0 or w==0:
                eff.append([v,w,*([np.nan]*8)])
                continue
            eff.append([v,w,r['base_tail']/v,r['new_tail']/w,w/v-1,(j/i-1),(w/j)/(v/i)-1,(w-r['new_tail'])-(v-r['base_tail']),w-v-3*r['se_time'],w-v+3*r['se_time']])
        u=np.array(vals);d=np.array(eff)
        eligible=u[:,0].min()>=.98 and u[:,1].min()>=.10
        inc=u[:,2].min()>=.02
        protect=u[:,4].max()<=.005
        pos=inc and protect and eligible
        total=(u[:,5].min()>=.02 and u[:,6].max()<=.005)
        id=[pool,rate,gap,policy,c,a]
        cases.append(id+[int(eligible),int(inc),int(protect),int(pos),int(total and eligible),int(u[:,3].max()<0),u[:,2].min(),u[:,4].max(),u[:,5].min(),u[:,6].max(),u[:,7].mean(),u[:,8].mean()])
        if not np.isfinite(d).all():
            assert not eligible
            rows.append(id+[int(eligible),int(inc),*d.mean(0)[:2],*([None]*12)])
            continue
        rows.append(id+[int(eligible),int(inc),*d.mean(0)[:7],int(d[:,8].min()>0),int(d[:,9].max()<0),int(d[:,6].min()>0),int(d[:,6].max()<0),int(np.all(np.sign(d[:,7])!=np.sign(d[:,1]-d[:,0]))),d[:,6].min(),d[:,6].max()])
    cols='pool rate gap policy clock action '
    write('joint_benefit',cols+'eligible gainI passE both full negativeI lowI highE totalI totalE avgI avgE',cases)
    write('joint_cost',cols+'eligible gainI before after tailBefore tailAfter onChange Ichange perCargo more less worse better tailFlip low high',rows)
    agg=[]
    for a,r in product(range(1,5),[-1,0,1,2,3]):
        mask=[i for i,l in enumerate(cases) if l[5]==a and (r==-1 or l[3]==r)]
        x=np.array(cases)[mask];y=np.array(rows,dtype=float)[mask]
        flag=x[:,6]>0;g=flag&(x[:,7]>0)
        agg.append([a,r,len(mask),int(sum(flag)),int(sum(g)),int(sum(flag&(x[:,11]>0))),int(x[:,9].sum()),int(x[:,10].sum()),np.median(x[flag,16]),np.median(x[flag,17]),*np.sum(y[flag,15:20],axis=0),*np.sum(y[g,15:20],axis=0),np.median(y[flag,10])])
    write('joint_totals','action start configs passedWork Iwin Inegative selective whole medianI medianE more less worse better tailFlip moreGain lessGain worseGain betterGain flipGain medianTail',agg)
if __name__=='__main__':process(*map(Path,sys.argv[1:]))
