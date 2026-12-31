"""Timing of the observed contrast over earlier slots. Paired, descriptive and no p-value."""
import numpy as np
from pathlib import Path
from collections import defaultdict
from ordinals import save
from choices import rows
import sys,os
def measure(out):
    t=np.arange(-100,9)
    use=list(rows(out/'voltage.tsv'));arr={}
    for exp in sorted({v['exp']for v in use}):
        with np.load(Path(os.environ['A'])/'quiet'/(exp+'.npz'))as z:
            for v in use:
                if v['exp']!=exp:continue
                q=(v['A'],v['rec']);f=round(float(v['hz'])/1000)
                data=z['_'.join(q)][[0,8]]
                assert data.shape[-1]==f*129
                # In microvolts. Check both channels are command-free in the full sham region.
                j=f*110
                a=np.ptp(data[:,3,:j+18*f],axis=1)
                b=np.ptp(data[:,2,:j-3*f],axis=1)
                c=data[:,1].astype(float)*1e3
                cs=np.pad(c.cumsum(1),((0,0),(1,0)))
                def avg(x,y):
                    return (cs[:,j+(t+y)*f]-cs[:,j+(t+x)*f])/(f*(y-x))
                response=avg(-10,-2)-avg(3,10)
                assert abs(response[1,100]-float(v['probe_response_0']))<.002
                arr[q]=dict(obs=response,pv=int(v['pv']),clamp=max(a.max(),b.max()),
                            peak=float(v['minimum_peak']),prior=float(v['hold']))
    panel=[];tab=[];sli=[]
    pairs=[v for v in rows(out/'voltage_pairs.tsv')if v['cap']=='60']
    for cls in ('ex','in'):
        for sub in ('any','pv','no_negative','hold1'):
            h=defaultdict(list);m=0;bad=0
            for v in pairs:
                if v['cls']!=cls:continue
                x,y=[arr[v['pair'],v[k]]for k in ('long','short')]
                if sub=='pv' and not x['pv']:continue
                if sub=='no_negative' and min(x['peak'],y['peak'])<0:continue
                if sub=='hold1' and abs(x['prior']-y['prior'])>1:continue
                bad+=int(max(x['clamp'],y['clamp'])>0)
                m+=1
                h[v['slice'],v['target'],v['pair']].append(x['obs']-y['obs'])
            a=defaultdict(list);d=defaultdict(list)
            for k,w in h.items():a[k[:2]].append(np.mean(w,0))
            for (s,k),w in a.items():d[s].append(np.mean(w,0))
            if not d:continue
            u=np.array([np.mean(w,0)for w in d.values()])
            for term,v in [('first',u[:,0]),('probe',u[:,1]),('adj',u[:,1]-u[:,0])]:
                # Last sham ends one ms before the spike flag. Also report a conservative -15 cut.
                for cut in (-11,-15):
                    prior=t<=cut;med=np.median(v,axis=0);raw=med[100]
                    centered=v[:,100]-np.median(v[:,prior],axis=1)
                    meanref=v[:,100]-v[:,prior].mean(1)
                    tab.append([cls,sub,term,cut,m,len(d),bad,prior.sum(),raw,(v[:,100]>0).sum(),
                                med[prior].min(),med[prior].max(),(med[prior]>=raw).sum(),
                                (np.abs(med[prior])>=abs(raw)).sum(),np.median(centered),(centered>0).sum(),np.median(meanref)])
                    if cut==-15:
                        for s,w,b in zip(d,v,centered):sli.append([cls,sub,term,s,w[100],np.median(w[prior]),b])
                for i,at in enumerate(t):
                    panel.append([cls,sub,term,at,len(d),np.median(v[:,i]),np.mean(v[:,i]),sum(v[:,i]>0)])
    save(out/'timeaxis.tsv','cls sub term shift n median mean positive',panel)
    save(out/'axis_slice.tsv','cls sub term slice observed prior_median centered',sli)
    save(out/'axis_summary.tsv','cls sub term cut matches n commands earlier observed positive min_pre max_pre earlier_ge earlier_abs_ge centered positive_centered center_by_mean',tab)
if __name__=='__main__':measure(Path(sys.argv[1]))
