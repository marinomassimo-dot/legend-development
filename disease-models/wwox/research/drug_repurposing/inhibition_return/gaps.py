"""Absolute effects with each specimen prefix equally weighted within shared connections."""
import numpy as np,sys
from synphys import write
from collections import defaultdict
def subset(cache):
    d=np.load(cache)
    a,info=d['samples'],d['info']
    ok=np.isfinite(a[:,:,0]).all(axis=1)&(a[:,:,1]==1).all(axis=1)
    return a[ok],info[ok]
def panels(a,i):
    # Units mV in expected polarity. No rectification or postselection for the sign.
    sign=np.sign(i[:,8].astype(float))[:,None]
    amp=a[:,:,0]*1000*sign
    slope=a[:,:,5]
    peak=a[:,:,4]*1000
    invalid=(a[:,:,12]!=1)|(slope<=0)|(peak < -60)|(peak>80)
    slope=np.where(invalid,np.nan,slope)
    peak=np.where(invalid,np.nan,peak)
    return dict(response=amp,fit=a[:,:,8]*1000*sign,noise=a[:,:,2]*1000*sign,
                slope=slope,peak=peak,latency=(a[:,:,10]-a[:,:,9])*1000,
                base=a[:,:,6]*1000,rin=a[:,:,7]/1e6)
def comparisons(cache):
    x,i=subset(cache)
    g=panels(x,i)
    slope=g['slope'];peak=g['peak']
    direct=(x[:,:,12]==1).all(1) & np.isfinite(peak).all(1) & np.isfinite(slope).all(1)
    stable=direct&(abs(slope[:,8]/slope[:,0]-1)<=.05)&(abs(peak[:,8]-peak[:,0])<=2)
    rows=[];effects=[]
    for group in ('PV-ex','PV-in','ex-PV','sst-ex'):
        for delay in (125,250,500,1000,2000):
            for mode in ('all','direct','stable'):
                select=(i[:,7]==group)&(stable if mode=='stable' else direct if mode=='direct' else True)
                p=i[:,0].astype(int)
                t=i[:,10].astype(int)
                pairs=defaultdict(list)
                for k in np.unique(p[select]):
                    ix=[np.where(select&(p==k)&(t==u))[0] for u in (delay,4000)]
                    if min(map(len,ix))>=3:
                        pairs[int(i[ix[0][0],3])].append(ix)
                if len(pairs)<2:continue
                for metric,y in g.items():
                    vals=[];n=0;counts=np.zeros(2,dtype=int)
                    for ll in pairs.values():
                        a=[]
                        for ix in ll:
                            z=np.stack([y[b].mean(axis=0) for b in ix])
                            if not np.isfinite(z).all():continue
                            a.append(z)
                            counts+=list(map(len,ix));n+=1
                        if a:vals.append(np.mean(a,axis=0))
                    if len(vals)<2:continue
                    v=np.asarray(vals)
                    w=v.mean(axis=0)
                    for j,u in enumerate([delay,4000]):
                        m=w[j]; b=m[1:4].mean();l=m[9:12].mean()
                        rows.append([group,delay,u,mode,metric,len(v),n,int(counts[j]),*map(float,[m[0],b,m[8],l,m[8]-m[0],l-b]),*([float(m[8]/m[0]),float(l/b),float(l/m[0])] if metric in ('response','fit') and m[0]>0 and b>0 else ['NA']*3)])
                    first=v[:,:,8]-v[:,:,0]; late=(v[:,:,9:]-v[:,:,1:4]).mean(axis=2)
                    diff=first[:,1]-first[:,0]
                    did=diff-(late[:,1]-late[:,0])
                    results=[]
                    for z in [diff,late[:,1]-late[:,0],did]:
                        loo=(z.sum()-z)/(len(z)-1)
                        results.extend([float(z.mean()),float(np.median(z)),sum(z>0),float(min(loo)),float(max(loo))])
                    effects.append([group,delay,mode,metric,len(v),n,*results])
    write('absolute','circuit short_ms actual_ms filter metric prefixes pairs n first early return1 return_later delta1 delta_later ratio1 ratio_later later_over_first',rows)
    write('gap_contrast','circuit short_ms filter metric prefixes pairs '+' '.join(k+'_'+q for k in ('first','later','interaction') for q in ('mean','median','positive','omit_min','omit_max')),effects)
if __name__=='__main__':comparisons(sys.argv[1])
