"""One-second K decay vs offset peak. No imposed neuronal compartment."""
from resting import *
settings=[(0,0),(1,0),(2,0),(2,3),(3,0),(3,3)]
def run(t,s):
    p=design(s,6)
    out=np.full((64,2,6,7),np.nan)
    path=t/f'phase_{s}.npz'
    done=0
    if path.exists():
        v=np.load(path)
        assert np.array_equal(p,v['p'])
        done=int(v['done']);out=v['z']
    start=time.monotonic()
    for j in range(done,64):
        for m,(loss,arm) in itertools.product(range(2),settings):
            answer=simulate(p[j],loss,arm,m,common=True,trace=True)
            if answer is None:continue
            val,trace=answer
            if not usable(np.array(val)):continue
            out[j,m,settings.index((loss,arm))]=[*trace[[0,8,16,296,304],1],value(np.asarray(val),'KLateAbs'),value(np.asarray(val),'NaLateAbs')]
        if (j+1)%16==0:
            tmp=path.with_suffix('.partial.npz')
            np.savez(tmp,z=out,p=p,done=j+1)
            tmp.replace(path)
            print(s,j+1,round(time.monotonic()-start,1),flush=True)
def tabulate(t):
    z=np.concatenate([np.load(t/f'phase_{s}.npz')['z'] for s in range(8)])
    rows=[]
    for m,i,pulse,ref in itertools.product(range(2),range(3),[1,10],['own','common']):
        pair=z[:,m,2*i:2*i+2]
        ok=np.all(np.isfinite(pair),axis=(1,2))
        baseline=pair[:,:,0] if ref=='own' else 3.
        offset=1 if pulse==1 else 3
        peak=pair[:,:,offset]-baseline
        residual=pair[:,:,offset+1]-baseline
        ok&=(peak>=.1).all(axis=1)&(pair[:,0,5]>=.1)
        p=peak[ok];r=residual[ok];k=pair[ok,:,5]
        frac=1-r/p
        change=p[:,1]/p[:,0]-1
        faster=frac[:,1]-frac[:,0]
        area=k[:,1]/k[:,0]-1
        high=change>=.1
        low=change<=-.1
        same=abs(faster)<=.05
        fast=faster>=.05
        slow=faster<=-.05
        rows.append([['Na','K'][m],['surface','energy_gain','mixed_gain'][i],pulse,ref,len(p),
                     np.median(change),np.median(faster),np.median(area),high.sum(),(high&same).sum(),
                     low.sum(),fast.sum(),(low&fast).sum(),(low&slow).sum(),(fast&high).sum(),
                     (area<=-.1).sum(),((area<=-.1)&~fast).sum(),(low&(r[:,1]>r[:,0])).sum(),
                     (low&~fast).sum(),(fast&~low).sum()])
    save(P,'phases','mode comparison pulse reference n peak_change decay_delta K_area_change peak_up up_stable peak_down faster down_faster down_slower faster_up area_down area_down_no_fast down_worse_residual down_no_fast faster_no_down',rows)
if __name__=='__main__':
    t=Path(sys.argv[1])
    for s in range(8):run(t,s)
    tabulate(t)
