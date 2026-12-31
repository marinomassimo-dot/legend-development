"""Estimate local voltage drift before the spike, retain displaced and positive controls in the same slices."""
import sys,os,numpy as np
from pathlib import Path
from collections import defaultdict
from ordinals import save
from choices import rows
def run(out):
    x=list(rows(out/'voltage.tsv'))
    shifts=np.arange(-65,1)
    raw={}
    for e in sorted(set(r['exp']for r in x)):
        with np.load(Path(os.environ['A'])/'quiet'/(e+'.npz'))as q:
            for r in x:
                if r['exp']!=e:continue
                k=r['A'],r['rec'];f=int(float(r['hz'])/1000)
                c=q['_'.join(k)][[0,8],1,:].astype(float)*1e3
                cs=np.pad(c.cumsum(1),((0,0),(1,0)))
                def avg(a,b):return (cs[:,(110+shifts+b)*f]-cs[:,(110+shifts+a)*f])/((b-a)*f)
                v=avg(-10,-2)-avg(3,10)
                assert abs(v[1,-1]-float(r['probe_response_0']))<.002
                slope=[]
                for left in [12,20,40]:
                    t=np.arange(-left*f,-2*f)/f
                    w=(t-t.mean())/np.sum((t-t.mean())**2)
                    slope.append(c[:,(110+shifts[:,None])*f+np.arange(-left*f,-2*f)]@w)
                raw[k]=np.stack([v,*slope])
    data=[];sli=[]
    for cls in ('ex','in'):
        for gap in (0,125,250):
            g=defaultdict(list)
            for x in rows(out/'voltage_pairs.tsv'):
                if x['cap']!='60' or x['cls']!=cls:continue
                if gap and not any(r['rec']==x['short']and int(r['gap'])==gap and r['A']==x['pair']for r in rows(out/'voltage.tsv')):continue
                g[x['slice'],x['target'],x['pair']].append(raw[x['pair'],x['long']]-raw[x['pair'],x['short']])
            if not g:continue
            u=defaultdict(list);s=defaultdict(list)
            for k,v in g.items():u[k[:2]].append(np.mean(v,0))
            for k,v in u.items():s[k[0]].append(np.mean(v,0))
            a=np.stack([np.mean(v,0)for v in s.values()])
            for term,v in zip(['probe','first','difference'],[a[:,:,1],a[:,:,0],a[:,:,1]-a[:,:,0]]):
                for i,w in enumerate([12,20,40],1):
                    corrected=v[:,0]+12.5*v[:,i]
                    z=corrected[:,-1];prior=corrected[:,shifts<=-15]
                    norm=z-np.median(prior,axis=1)
                    data.append([cls,gap,term,w,len(s),np.median(v[:,0,-1]),np.median(-v[:,0,-1]/12.5),np.median(v[:,i,-1]),np.median(z),sum(z>0),np.median(norm),sum(norm>0),sum(np.median(prior,axis=0)>=np.median(z)),sum(abs(np.median(prior,axis=0))>=abs(np.median(z)))])
                    for j,b in enumerate(s):
                        sli.append([cls,gap,term,w,b,v[j,0,-1],v[j,i,-1],z[j],norm[j]])
    save(out/'decay.tsv','cls gap term window n raw slope_required slope_observed corrected positive displaced_centered positive_centered ge_of51 abs_ge_of51',data)
    save(out/'decay_slices.tsv','cls gap term window slice raw slope corrected centered',sli)
if __name__=='__main__':run(Path(sys.argv[1]))
