"""Complete within-background assignments, same columns permuted together.
Global sharp-null diagnostic only, exploratory after RA26. Independent heads assumed only across pools.
"""
from tools_vt import *
import numpy as np
from itertools import combinations
from traces import mapping
from assign import sample,groups
from traces import exact,H
from substrate import panel
def rearrangements(v,indices):
    a,b=indices
    assert len(a)==len(b)==5
    i=np.r_[a,b]
    assert len(set(i))==10
    z=v[i]
    pp=np.full((252,10),.2)
    for it,h in enumerate(combinations(range(10),5)):pp[it,list(h)]=-.2
    effect=pp@z
    assert np.allclose(effect[0],v[b].mean(0)-v[a].mean(0))
    return effect

def joint(a,b):
    return np.maximum(0,np.maximum(np.minimum(a,b),np.minimum(-a,-b)))

def run(d,cache):
    samples=sample(d)
    terms=load('ion_controls.tsv','mode tag')
    results=[];omits=[];extremes=[]
    for mode in ['neg','pos']:
        with np.load(cache/(mode+'.npz'))as c:
            mz,t,tag=c['mz'],c['center'],c['tags']
        files=sorted(k for k in mapping(d,mode)if 'Exp'in k)
        data=[]
        for name in files:
            with np.load(cache/(mode+'_'+name+'.npz'))as v:data.append(v['area'])
        ix=[i for i,k in enumerate(tag)if (mode,k)in terms]
        tags=tag[ix];times=t[ix]
        labs=[samples[n]for n in files]
        cells=[groups(labs,p,b) for p,b in [('KD','LacZ'),('KD','AB42'),('gain','LacZ'),('gain','AB42')]]
        assert len(set(np.concatenate([np.r_[a,b]for a,b in cells])))==40
        mass=exact(panel['GSH'])+(H if mode=='pos' else -H)
        k,=np.flatnonzero((abs(mz[ix]/mass-1)<5e-6)&(abs(times-710)<8))
        raw=np.log2(np.array(data)[:,ix])
        assert np.isfinite(raw).all()
        same=abs(times-times[k])<=30
        for norm in ['raw','global','local']:
            z=raw.copy()
            if norm!='raw':
                for i in range(len(ix)):
                    mask=np.arange(len(ix))!=i
                    if norm=='local':mask&=abs(times-times[i])<=30
                    if sum(mask)<3:mask=np.arange(len(ix))!=i
                    v=raw[:,mask]
                    z[:,i]-=np.median(v-np.median(v,axis=0),axis=1)
            a,b,c,e=[rearrangements(z,x)for x in cells]
            x,y=a[0,k],b[0,k]
            assert x>0 and y>0
            test=joint(x,y)
            for family,cols in [('global',np.arange(len(ix))),('local',np.flatnonzero(same))]:
                ac=a[:,cols];bc=b[:,cols]
                scores=joint(ac[:,None,:],bc[None,:,:])
                kd=joint(ac[0],bc[0])
                count=lambda u,d:int((u>=d-1e-10).sum())
                results.append([mode,tags[k],norm,family,len(cols),x,y,c[0,k],e[0,k],count(abs(a[:,k]),x),count(abs(b[:,k]),y),
                     count(abs(ac).max(1),x),count(abs(bc).max(1),y),
                     count(joint(a[:,k,None],b[None,:,k]),test),count(scores.max(2),test),count(kd,test)])
                del scores
                if family=='global':
                    for r in np.argsort(-kd,kind='stable')[:5]:
                        extremes.append([mode,norm,tags[r],mz[ix[r]],times[r],a[0,r],b[0,r],kd[r]])
            for j,(f,g) in enumerate(cells):
                u=[np.mean(z[np.delete(g,h),k])-np.mean(z[np.delete(f,i),k])for i in range(len(f))for h in range(len(g))]
                omits.append([mode,norm,j,len(u),min(u),max(u)])
    write('ion_search','mode label norm family eligible logKD_LacZ logKD_AB42 logGain_LacZ logGain_AB42 singleA252 singleB252 panelA252 panelB252 joint63504 max63504 observed_ge',results)
    write('ion_omissions','mode norm contrast n min_log max_log',omits)
    write('ion_extremes','mode norm tag mz apex LacZ AB42 minimum_same_sign',extremes)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
