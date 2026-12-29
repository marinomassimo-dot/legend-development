"""Actual comparison at matched fractional gain. Common support includes all three increments."""
from equal import *
def run_summary(t,blocks=8,out=P):
    trials=[]
    for s in range(blocks):
        v=np.load(t/f'equal_{s}.npz')
        assert v['done']==64 and np.array_equal(v['p'],design(s,6))
        trials.append(v['z'])
    z=np.concatenate(trials)
    rows=[];checks=[]
    for b in range(2):
        v=z[:,b]
        finite=np.isfinite(v).all(axis=-1)
        ok=finite.copy()
        ok[finite]=usable(v[finite])
        cut=ok.all(axis=(1,2))
        for k in ['NaLateAbs','KLateAbs']:cut&=(value(v,k)[:,:,:3]>=.1).all(axis=(1,2))
        def x(k):return value(v,k)[cut]
        n,k,a,f=map(x,['NaLateAbs','KLateAbs','nadir','first_min'])
        assert np.allclose(x('workNa'),x('workNa')[:,:1,:1]) and np.allclose(x('workK'),x('workK')[:,:1,:1])
        ids=np.flatnonzero(cut)//64
        gains=np.minimum(1-n/n[:,:,:1],1-k/k[:,:,:1])
        d1=f[:,:,1]-f[:,:,2]
        d2=gains[:,:,1]-gains[:,:,2]
        pref=d2>0
        early=d1>0
        label=['refill','mixed'][b]
        for j,g in enumerate(factors):
            bestn=n[:,j,1:3].min(axis=1)
            bestk=k[:,j,1:3].min(axis=1)
            besta=a[:,j,1:3].max(axis=1)
            joint=np.minimum(1-n[:,j,3]/bestn,1-k[:,j,3]/bestk)
            add=np.minimum(1-n[:,j,3]/n[:,j,2],1-k[:,j,3]/k[:,j,2])
            alt=np.minimum(1-n[:,j,3]/n[:,j,1],1-k[:,j,3]/k[:,j,1])
            rows.append([label,g,len(cut),cut.sum(),*np.median(f[:,j,1:]-f[:,j,:1],axis=0),
                         np.median(d1[:,j]),early[:,j].sum(),(early[:,j]!=early[:,0]).sum(),
                         *np.median(gains[:,j,1:],axis=0),np.median(d2[:,j]),pref[:,j].sum(),
                         (pref[:,j]!=pref[:,0]).sum(),np.median(add),np.median(alt),np.median(joint),
                         sum(np.median(d1[ids==s,j])>0 for s in range(blocks)),sum(np.median(d2[ids==s,j])<0 for s in range(blocks))])
            for eps in [.05,.1,.2]:
                hit=(gains[:,j,1:]>=eps)&(a[:,j,1:]>=a[:,j,:1]-1e-5)
                aa=a[:,j,3]
                checks.append([label,g,eps,cut.sum(),*hit.sum(axis=0),
                               ((add>=eps)&(aa>=a[:,j,2]-1e-5)).sum(),((alt>=eps)&(aa>=a[:,j,1]-1e-5)).sum(),
                               ((joint>=eps)&(aa>=besta-1e-5)).sum()])
    save(out,'equal','deficit multiplier n eligible min1_store min1_supply min1_pair diff_first earlier_store early_switch late_store late_supply late_pair diff_late late_store_wins late_switch add_store add_supply add_both blocks_store_early blocks_supply_late',rows)
    save(out,'equal_hits','deficit multiplier cut eligible store supply pair add_store add_supply both',checks)
if __name__=='__main__':run_summary(Path(sys.argv[1]))
