"""Simulate unequal post-retrieval time and silent vesicles. All perturbations counterfactual.
No fitting to WWOX. Common random numbers for both cells, both conditions and all readouts.
"""
from observed import *
from pathlib import Path
from math import sqrt
basis={'reference':(0,1,1),'restart':(0,.60,1),'tail':(30,.60,1),'late':(90,.60,1),'both':(0,.60,.7),'on':(0,1,1.4)}
clocks={'optical':(36.3,26.5),'fastE':(25,7),'equal':(25,25)}
tt=np.array([5,10,20,30,60,120,180,300])
# Scenario 1 matched time available. Scenario 2 E has twice as long. Scenario 3 I has twice as long.
# Scenario 4 equal nominal gap, recovery starts only after slower I retrieval. Values are stress settings.
choice={'equal':(1,1,0,0),'earlyI':(1,2,0,0),'earlyE':(2,1,0,0),'slowI':(1,1,18,10)}
times=np.stack([np.maximum(0,(tt[None,:]*np.array([a,b])[:,None]-np.array([di,de])[:,None])) for a,b,di,de in choice.values()])
unique,jj=np.unique(times,return_inverse=True)
jj=jj.reshape(times.shape)
def curve(rng,on,off,label,assoc,n):
    run=0
    # first-order cargo accumulation during ON, first-order relaxation during OFF, with a nonlinear fill readout
    # state is evaluated at terminal time only. Histories have fresh empty cargo even for a pre-existing pump mode.
    threshold,scale,on_scale=np.array(list(basis.values()))[:,:,None].transpose(1,0,2)
    if label=='new_OFF':start=np.zeros(n,dtype=bool)
    elif label=='new_ON':start=np.ones(n,dtype=bool)
    else:start=rng.random(n)<on.mean()/(on.mean()+off.mean())
    tau=np.zeros((len(basis),n))
    i=np.arange(n)
    # Coupling between first and second durations in each pair. The initial stationary residual requires
    # a length-biased marginal, computed separately below with independent future states only.
    ix=np.zeros(n)
    while i.size:
        active=(~start[i] if run%2 else start[i])
        if run%2==0 or assoc=='independent':ix[i]=rng.random(i.size)
        v=1-ix[i] if run%2==1 and assoc=='reverse' else ix[i]
        t=np.where(active,on[np.minimum((v*len(on)).astype(int),len(on)-1)],off[np.minimum((v*len(off)).astype(int),len(off)-1)])
        if run==0 and label=='random':
            assert assoc=='independent'
            t=np.where(active,rng.choice(on,size=i.size,p=on/on.sum()),rng.choice(off,size=i.size,p=off/off.sum()))
        dura=np.where(active,t*on_scale,np.minimum(t,threshold)+scale*np.maximum(t-threshold,0))
        if run==0 and label=='random':dura*=rng.random(i.size)
        yield i,active,dura
        tau[:,i]+=dura
        i=i[tau[:,i].min(axis=0)<unique.max()]
        run+=1
        if run>500:raise RuntimeError('invalid durations')
def batch(rng,on,off,label,assoc,n):
    # Ages are accumulated only until each horizon. Integrate analytically, no time binning.
    base=np.array([36.3,26.5,25.,7.])
    leak=np.array([0.,1/60.,1/15.])
    state=np.zeros((len(basis),4,3,n))
    z=np.zeros((len(basis),n))
    out=np.full((len(basis),4,3,len(unique),n),np.nan)
    for i,active,dura in curve(rng,on,off,label,assoc,n):
        for mode in [True,False]:
            sel=active==mode
            if not sel.any():continue
            groups=i[sel]
            for k in range(len(basis)):
                take=z[k,groups]<unique.max()
                ix=groups[take]
                if not ix.size:continue
                t=z[k,ix]
                end=t+dura[k,sel][take]
                cur=state[k][:,:,ix]
                rate=(1/base[:,None,None] if mode else leak[None,:,None])
                dest=float(mode)
                for j,u in enumerate(unique):
                    hit=(t<=u)&(end>u if u<unique.max()else end>=u)
                    if hit.any():out[k,:,:,j,:][:,:,ix[hit]]=dest+(cur[:,:,hit]-dest)*np.exp(-rate*(u-t[hit]))
                state[k][:,:,ix]=dest+(cur-dest)*np.exp(-rate*(end-t))
                z[k,ix]=end
    assert np.isfinite(out).all() and out.min()>-1e-8 and out.max()<1+1e-8
    # threshold-crossing probability and cargo, including zero events, not post-selection
    return np.stack([out.mean(-1),*((out>=h).mean(-1) for h in (.1,.5,.9))])
def main(path,blocks,n,dest):
    data=list(extract(path));dest.mkdir(exist_ok=True)
    for bnum,arm in enumerate(cols):
        on,off=[np.sort(r[5])for r in data if r[0]==arm and r[2]=='pre']
        for ip,(origin,assoc)in enumerate([('random','independent')]+[(a,b)for a in ('new_OFF','new_ON')for b in ('independent','parallel','reverse')]):
            name=dest/f'{arm}_{origin}_{assoc}.npz'
            seed=38172+bnum*100+ip
            if name.exists():
                h=np.load(name)
                assert h['blocks']==blocks and h['n']==n and h['seed']==seed
                continue
            rng=np.random.default_rng(seed)
            records=[]
            for j in range(blocks):
                records.append(batch(rng,on,off,origin,assoc,n))
            array=np.stack(records)
            np.savez_compressed(name,means=array,seed=seed,blocks=blocks,n=n)
            print(arm,origin,assoc,blocks,n,flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),Path(sys.argv[4]))
