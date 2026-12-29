"""Common-support negative controls, same original resting input across all nine arms."""
from mimics import *
def go(t,blocks=8,out=P):
    trials=[]
    params=[]
    for s in range(blocks):
        v=np.load(t/f'mimic_{s}.npz')
        assert v['done']==128 and list(v['ids'])==controls
        assert list(v['cols'])==outputs
        base=np.load(t/f'dyn0_{s}.npz')
        mix=np.load(t/f'rest_{s}.npz')
        p=v['params'];params.append(p)
        assert np.array_equal(p,base['params'][:128]) and np.array_equal(p,mix['params'][:128])
        assert list(mix['cols'])[:len(outputs)]==outputs
        native=np.stack((base['z'][:128,:,2],mix['z'][:128,:,1,:,:len(outputs)]),axis=2)
        trials.append(np.concatenate([native,v['z']],axis=3))
    z=np.concatenate(trials)
    p=np.concatenate(params)
    rows=[];tc=[];joint=[]
    for m,b in itertools.product(range(2),repeat=2):
        v=z[:,m,b]
        finite=np.isfinite(v).all(axis=-1)
        assert np.all(finite|np.isnan(v).all(axis=-1))
        ok=finite.copy()
        ok[finite]=usable(v[finite])
        good=ok.all(axis=1)
        def x(k):return value(v,k)
        n,k,a,s,h,c=map(x,['NaLateAbs','KLateAbs','nadir','workNa','workK','cost_requested'])
        keep=good&(n[:,0]>=.1)&(k[:,0]>=.1)
        ids=np.flatnonzero(keep)//128
        labels=['baseline','reserve','supply','pair']+controls
        assert np.allclose(s[good,:4],s[good,:1]) and np.allclose(h[good,:4],h[good,:1])
        assert np.allclose(h[good,6:8],h[good,:1]) and np.allclose(c[good,6:9],c[good,:1])
        assert np.allclose(h[good,0]-h[good,8],p[good,14]*(s[good,0]-s[good,8])/3)
        dn=1-n[keep]/n[keep,:1]
        dk=1-k[keep]/k[keep,:1]
        da=a[keep]-a[keep,:1]
        base=[['Na','K'][m],['energy','mixed'][b]]
        for cut in [.05,.1,.2]:
            valid=(dn>=cut)&(dk>=cut)&(da>=-1.e-5)
            for i,name in enumerate(labels[1:],1):
                def loss(x):return np.median(1-x[keep,i]/x[keep,0])
                passed=valid[:,i]
                rows.append(base+[cut,name,len(ok),ok[:,i].sum(),good.sum(),keep.sum(),loss(s),loss(h),loss(c),
                            *[np.median(w[:,i]) for w in [dn,dk,da]],
                            (da[:,i]>=-1.e-5).sum(),(dn[:,i]>=cut).sum(),(dk[:,i]>=cut).sum(),
                            ((dn[:,i]>0)&(dk[:,i]<=0)&(da[:,i]>=-1.e-5)).sum(),passed.sum(),
                            (passed&~valid[:,3]).sum(),(~passed&valid[:,3]).sum(),
                            sum(passed[ids==s].sum()>valid[ids==s,3].sum() for s in range(blocks))])
            tc.append(
                      base+[cut,len(ids),(valid[:,8]&~valid[:,6]).sum(),(valid[:,6]&~valid[:,8]).sum(),
                            (valid[:,6]&valid[:,8]).sum(),(valid[:,5]&~valid[:,6]).sum(),(valid[:,8]&~valid[:,3]).sum()])
            singles=(n[keep,1:3].min(axis=1)>=.1)&(k[keep,1:3].min(axis=1)>=.1)
            passed=(n[keep,3]<=(1-cut)*n[keep,1:3].min(axis=1))&(k[keep,3]<=(1-cut)*k[keep,1:3].min(axis=1))&(a[keep,3]>=a[keep,1:3].max(axis=1)-1e-5)
            joint.append(base+[cut,len(ids),singles.sum(),(passed&singles).sum()])
    save(out,'mimics','mode deficit cut arm inputs valid_arm common eligible forgoneNa forgoneK forgoneCost gainNa gainK deltaATP ATPok Naok Kok Na_ATPok_Kworse pass passWithoutPair pairWithoutPass moreBlocks',rows)
    save(out,'mimic_switch','mode deficit cut n newK lostK both globalOnly_vsNa coupledOnly_vsPair',tc)
    save(out,'mimic_single','mode deficit cut n eligible pass_both',joint)
if __name__=='__main__':go(Path(sys.argv[1]))
