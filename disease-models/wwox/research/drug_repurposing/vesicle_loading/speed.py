"""Cross-preparation conditional limit on a sole slow filling process."""
from common import *
import sys
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'inhibition_return'))
import gaps
x,i=gaps.subset(sys.argv[1])
g=gaps.panels(x,i)
slope=g['slope'];peak=g['peak']
valid=(x[:,:,12]==1).all(1)&np.isfinite(peak).all(1)&np.isfinite(slope).all(1)
stable=valid&(abs(slope[:,8]/slope[:,0]-1)<=.05)&(abs(peak[:,8]-peak[:,0])<=2)
reference=list(csv.DictReader(open('../inhibition_return/absolute.tsv'),delimiter='\t'))
rows=[];diag=[]
def evaluate(z,t):
    # Input: short first, short return, long first, long return
    a,b,c,d=np.moveaxis(z,-1,0)
    with np.errstate(divide='ignore',invalid='ignore'):
        short=b/a;long=d/c
        gain=long-short;fraction=gain/(1-short)
        tau=-t/np.log1p(-fraction)
        cap=-np.expm1(-t/40)
        fast=-np.expm1(-t/3)
        fmin=(fraction-cap)/(1-cap)
        f3=(fraction-cap)/(fast-cap)
        residual=gain-cap*(1-short)
    incl=(a>0)&(c>0)&(short>=0)&(short<1)&(long>=short)&(long<1)
    return np.stack([short,long,gain,cap*(1-short),residual,np.where(incl,fraction,np.nan),np.where(incl,tau,np.nan),np.where(incl,fmin,np.nan),np.where(incl,f3,np.nan)],axis=-1)
p=i[:,0].astype(int);t=i[:,10].astype(int)
for group in ('PV-ex','PV-in','sst-ex'):
 for delay in (125,250,500,1000,2000):
    for mode in ('stable','all'):
        use=(i[:,7]==group)&(stable if mode=='stable' else True)
        pairs=defaultdict(list)
        for k in np.unique(p[use]):
            ix=[np.where(use&(p==k)&(t==u))[0] for u in (delay,4000)]
            if min(map(len,ix))>=3:pairs[int(i[ix[0][0],3])].append(ix)
        if len(pairs)<3:continue
        for metric,y in [('response',g['response']),('fit',g['fit']),('corrected',g['response']-g['noise'])]:
            a=[]
            for ll in pairs.values():
                a.append(np.mean([[y[b][:,[0,8]].mean(0) for b in ix] for ix in ll],axis=0).ravel())
            a=np.array(a);u=a.mean(0)
            if metric!='corrected':
                prior=[r for r in reference if r['circuit']==group and r['filter']==mode and r['metric']==metric and int(r['short_ms'])==delay]
                assert len(prior)==2
                assert np.max(abs(np.array([float(r[k]) for r in prior for k in ('first','return1')])-u))<1e-6
            dt=4-delay/1000
            e=evaluate(u,dt)
            leave=evaluate((a.sum(0)-a)/(len(a)-1),dt)
            rows.append([group,delay,mode,metric,len(a),sum(map(len,pairs.values())),*u,*e,min(leave[:,4]),max(leave[:,4])])
            for tau in (1,3,5,10,20,40,55,100):
                z=lambda v:v[...,2]+np.expm1(-dt/tau)*(1-v[...,0])
                diag.append([group,delay,mode,metric,tau,z(e),np.min(z(leave)),np.max(z(leave))])
save('speed.tsv','circuit short_ms mode target prefixes pairs first_s return_s first_l return_l short long gain ceiling residual fraction implied_tau lower_fast fast_at_three min_omit max_omit',rows)
save('speed_grid.tsv','circuit short_ms mode target tau residual min_omit max_omit',diag)
