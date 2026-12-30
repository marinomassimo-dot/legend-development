"""Public somatic delays and conditional timing sensitivity. Keep delay selection separate from evaluation."""
from pathlib import Path
import sys
import numpy as np
from gaps import subset,panels
from synphys import write
from timing_summary import table

def observed(path):
    x,i=subset(path)
    g=panels(x,i)
    slope,peak=g['slope'],g['peak']
    ok=(i[:,7]=='PV-ex')&(x[:,:,12]==1).all(1)&np.isfinite(peak).all(1)&np.isfinite(slope).all(1)
    ok&=(abs(slope[:,8]/slope[:,0]-1)<=.05)&(abs(peak[:,8]-peak[:,0])<=2)
    p,t=i[:,0].astype(int),i[:,10].astype(int)
    out=[]
    for k in np.unique(p[ok]):
        ii=[np.where(ok&(p==k)&(t==u))[0] for u in (250,4000)]
        if min(map(len,ii))<3:continue
        for delay,ix in zip([250,4000],ii):
            v=g['latency'][ix].mean(0)
            out.append([int(i[ix[0],3]),delay,len(ix),v[0],v[8],v[1:4].mean(),v[9:12].mean()])
    z=np.array(out)
    groups=np.unique(z[:,0])
    assert len(groups)==22 and len(z)==82 and np.isfinite(z).all()
    results=[]
    for delay,num in [(250,225),(4000,200)]:
        a=z[z[:,1]==delay]
        assert a[:,2].sum()==num
        v=np.stack([a[a[:,0]==g].mean(0) for g in groups])
        for pos,col in [('first',3),('later',5)]:
            delta=v[:,col+1]-v[:,col]
            omit=(delta.sum()-delta)/(len(groups)-1)
            results.append([delay,pos,len(groups),len(a),num,*v[:,col:col+2].mean(0),delta.mean(),
                            np.median(delta),np.median(abs(delta)),abs(delta).max(),omit.min(),omit.max(),
                            (delta>0).sum(),(abs(delta)>=.5).sum(),(abs(a[:,col+1]-a[:,col])>=.5).sum()])
    write('latency','gap_ms slot prefixes pairs sweeps start_ms return_ms change_ms median_ms median_abs_ms max_abs_ms omit_min_ms omit_max_ms positive absolute_ge_half pairs_ge_half',results)

    rows=[]
    for limit in (.05,.1):
        narrow=ok&(abs(g['latency'][:,8]-g['latency'][:,0])<=limit+1e-7)
        for t0 in (250,4000):
            for gate,sel in [('same pairs',ok),('restricted',narrow)]:
                pairs=[]
                for k in np.unique(p[narrow]):
                    if min((narrow&(p==k)&(t==u)).sum() for u in (250,4000))<3:continue
                    sub=sel&(p==k)&(t==t0)
                    vals=[y[sub][:,[0,8]].mean(0) for y in [g['latency'],g['response'],g['fit'],g['noise']]]
                    pairs.append([int(i[sub,3][0]),sub.sum(),*np.ravel(vals)])
                if not pairs:continue
                pairs=np.array(pairs)
                levels=np.unique(pairs[:,0])
                v=np.stack([pairs[pairs[:,0]==q].mean(0) for q in levels])
                change=v[:,5]-v[:,4]
                rows.append([limit,t0,gate,len(levels),len(pairs),int(pairs[:,1].sum()),*v[:,2:].mean(0),
                             int((change<0).sum()),change.mean()])
    write('lag_match','ms gap_ms sample prefixes pairs sweeps pre_ms post_ms pre_mV post_mV pre_fit_mV post_fit_mV pre_noise_mV post_noise_mV lower delta_mV',rows)

def choose(b,s):
    # One no-inhibition estimate per profile across candidate timings.
    good=s[...,1]>=.8
    v=b[:,None,0]-s[...,0]
    pick=np.where(good,v,-np.inf).argmax(1)
    passed=good.any(1)&(v[np.arange(len(v)),pick]>=.1)
    return pick,good.any(1),passed

def selection(b,x,b2,x2):
    rows=[]
    audit=[]
    rng=np.random.default_rng(4114)
    for k,rev in enumerate([-85,-68,-53,-40]):
        p,q=b[:192,k],x[:192,:,3,k]
        ref,rep=b2[:,k],x2[:,:,3,k]
        for n in (32768,20,100,1000):
            if n==32768:
                a,z,r,w=p,q,ref,rep
            else:
                r,w=np.tile(ref,(1000,1)),np.tile(rep,(1000,1,1))
                a,z=rng.binomial(n,r)/n,rng.binomial(n,w)/n
            pick,some,yes=choose(a,z)
            ix=np.arange(len(a))
            ev=w[ix,pick]
            held=(ev[:,1]>=.8)&(r[:,0]-ev[:,0]>=.1)
            valid=choose(r,w)[2]
            # Reverse the sample choice only at the criterion, never retune the selected lag.
            rows.append([rev,n,len(a),np.sum(~some),np.sum(yes),np.sum(yes&held),np.sum(yes&~held),np.sum(valid),
                         np.sum(valid&~yes),np.sum(yes&(ev[:,1]<.8)),np.sum(yes&(r[:,0]-ev[:,0]<.1))])
            for mode in ('selected','fixed -3','fixed 0','fixed 3'):
                pick2=pick if mode=='selected' else np.full(len(a),['fixed -3','fixed 0','fixed 3'].index(mode))
                est=z[ix,pick2]
                truth=w[ix,pick2]
                raw=(est[:,1]>=.8)&(a[:,0]-est[:,0]>=.1)
                ok=(est[:,1]>=.8-1e-7)&(a[:,0]-est[:,0]>=.1-1e-7)
                actual=(truth[:,1]>=.8-1e-7)&(r[:,0]-truth[:,0]>=.1-1e-7)
                audit.append([rev,n,mode,len(a),raw.sum(),ok.sum(),(ok&actual).sum(),(ok&~actual).sum(),
                              (ok&~actual).mean(),(ok&actual).mean()])
    write('lag_same_draw','rev_mV trials clock total strict tolerance_pass retained unsupported unsupported_fraction retained_fraction',audit)
    write('lag_choice','rev_mV trials grid_draws no_guard selected_pass held_pass lost any_reference_pass missed lost_guard lost_veto',rows)

def fine(path,b,x):
    a=np.genfromtxt(path,delimiter='\t',names=True).reshape(96,25,4)
    assert (a['profile']==np.flatnonzero(np.arange(192)//3%2==0)[:,None,None]).all()
    assert (a['rev']==[-85,-68,-53,-40]).all() and (a['n']==16384).all()
    assert np.allclose(a[:,1:,:]['lag'],np.repeat(np.add.outer([-3,0,3],[0,.05,.5,1]).ravel(),2)[None,:,None])
    assert (a[:,1:,:]['fraction']==np.tile([.61,1.],12)[None,:,None]).all()
    assert (a['p_weak']<=a['p_strong']).all()
    data=np.stack([a['p_weak'],a['p_strong']],axis=-1)
    y=data[:,1:].reshape(96,3,4,2,4,2)
    base=data[:,0]
    checks=[]
    for name,p in [('baseline',base-b[:96]),('response',y[:,:,0]-x[:96][:,:,[3,5]])]:
        checks.append([name,p.size,np.mean(abs(p)),np.max(abs(p)),(abs(p)>=.05).sum()])
    write('lag_seed','item n mean_abs max_abs ge_5pp',checks)
    rows=[]
    for h,f in enumerate((.61,1.)):
        for k,r in enumerate((-85,-68,-53,-40)):
            s=y[:,:,:,h,k,:]
            v=base[:,None,None,k,0]-s[:,:,:,0]
            for j,d in enumerate((.05,.5,1.),1):
                change=v[:,:,j]-v[:,:,0]
                strong=s[:,:,j,1]-s[:,:,0,1]
                flip=(v[:,:,j]*v[:,:,0]<0)
                robust=flip&(np.minimum(abs(v[:,:,j]),abs(v[:,:,0]))>=.05)
                rows.append([f,r,d,change.size,np.median(change),np.max(abs(change)),(change>=.05).sum(),
                    (change<=-.05).sum(),(abs(strong)>=.05).sum(),flip.sum(),robust.sum()])
    write('lag_fine','fraction rev_mV shift_ms n median_delta_veto max_abs_delta_veto gain_ge_5pp loss_ge_5pp strong_ge_5pp zero_crossing opposite_both_ge_5pp',rows)

def scale():
    rows=[]
    for peak in (27.5,57.3):
        q=peak*(23.6-14.4)
        for vol in (.01,.1,1.):
            rows.append([peak,q,vol,q/(96485.33212*vol)])
    write('charge_scale','pA fC pL mM_if_all_net_chloride',rows)

if __name__=='__main__':
    root=Path(sys.argv[1])
    observed(root/'paired.npz')
    scale()
    b,x=table(root/'time.tsv',1152,32768)
    selection(b,x,*table(root/'timecheck.tsv',192,65536))
    if '--initial' not in sys.argv:fine(root/'fine.tsv',b,x)
