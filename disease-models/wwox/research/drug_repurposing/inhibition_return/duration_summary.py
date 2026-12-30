"""Profile-level comparisons, no biological units and no outcome model for WWOX."""
import sys
import numpy as np
from synphys import write

arms='none pre return length load area restored together stable stableload half halfload tonic0 tonic1 tonic0only tonic1only'.split()
pairs=[('return',name) for name in ('length','load','area','restored','together')]+[('restored','together'),('stable','stableload'),('half','halfload'),('tonic0','tonic1')]


def read(path,n):
    a=np.genfromtxt(path,delimiter='\t',names=True,dtype=None,encoding='utf-8')
    a=a.reshape(n,2,2,2,16)
    assert np.array_equal(a[:,0,0,0,0]['id'],np.flatnonzero(np.arange(n*2)//3%2==0))
    assert np.all(a['arm']==arms)
    assert np.all(a['probe']==np.array([1,4])[:,None,None,None])
    assert np.all(a['lag']==np.array([-3,0])[:,None,None])
    assert np.all(a['drive']==np.array([0,1])[:,None])
    assert np.all(a['n']==8192)
    assert np.allclose(a['pre']+a['by15'],a['any'],atol=1.2e-8)
    assert np.all(a['by5']<=a['by15'])
    assert len(set(a[:,0,0,0,0]['cell']))==3
    return a


def results(d,x,y,margin=.05,timed='by15',tonic=False):
    a=d[:,:,:,0]['any']
    b=d[:,:,:,1][timed]
    def veto(z):
        i=arms.index(z)
        base=arms.index(z+'only') if tonic and z in ('tonic0','tonic1') else 0
        return a[...,base]-a[...,i]
    ref=veto('pre')
    ref_h=b[...,1]
    initial=veto(x)
    low=b[...,arms.index(x)]
    elig=(ref>=.10)&(ref_h>=.8)
    deficit=initial<=ref-.10
    gain=veto(y)-initial
    high=b[...,arms.index(y)]
    useful=(high>=.80)&(high>=ref_h-.05)&(high>=low-.05)
    passes=gain>=margin
    retained=(veto(y)>=ref-.05)
    return dict(eligible=elig,loss=deficit,improved=passes,bad=passes&~useful,good=passes&useful,
                full=passes&useful&retained&deficit,worse=gain<=-margin,veto=gain,timed=high-low,
                guard=useful,pre=d[:,:,:,1,arms.index(y)]['pre'])


def table(ds):
    data=[];change=[];perf=[]
    for src,d in ds.items():
        for j,probe in enumerate((1,4)):
            for lag,delay in enumerate((-3,0)):
                for k,arm in enumerate(arms):
                    a=d[:,j,lag,0,k]
                    b=d[:,j,lag,1,k]
                    perf.append([src,len(d),probe,delay,arm,float(a['E'][0]),float(a['areaRatio'][0]),
                                 *map(float,[np.median(a['any']),np.median(b['by15']),np.mean(b['pre']),np.max(b['pre'])])])
        for x,y in pairs:
            for comp in (['absolute','phasic'] if y=='tonic1' else ['absolute']):
                for margin in (.05,.10):
                    r=results(d,x,y,margin,tonic=(comp=='phasic'))
                    both=np.all(r['eligible'],axis=1)
                    for lag,delay in enumerate((-3,0)):
                        for pool,mask in [('baseline',r['eligible']),('paired',r['eligible']&both[:,None,:]),('loss',r['eligible']&r['loss'])]:
                            for j,probe in enumerate((1,4)):
                                ix=mask[:,j,lag]
                                vec=lambda name:r[name][:,j,lag][ix]
                                counts=[int(sum(vec(k))) for k in ('loss','improved','bad','good','full','worse')]
                                assert counts[1]==counts[2]+counts[3]
                                data.append([src,x,y,comp,margin,delay,pool,probe,len(d),int(ix.sum()),*counts,
                                           *[float(np.median(vec(k))) if any(ix) else 'NA' for k in ('veto','timed')]])
                        common=both[:,lag]
                        if not common.any():continue
                        g=r['good'][common,:,lag]
                        v=r['veto'][common,:,lag]
                        h=r['timed'][common,:,lag]
                        change.append([src,x,y,comp,margin,delay,int(common.sum()),int((g[:,0]&g[:,1]).sum()),
                                  int((g[:,0]&~g[:,1]).sum()),int((~g[:,0]&g[:,1]).sum()),
                                  int((~g[:,0]&~g[:,1]).sum()),float(np.median(v[:,1]-v[:,0])),float(np.median(h[:,1]-h[:,0]))])
    write('duration_panel','sample from to measure margin lag population probe total eligible loss improved fail_guard usable full worse median_veto_delta median_timed_delta',data)
    write('duration_pair','sample from to measure margin lag common both first_only fourth_only neither delta_veto4minus1 delta_timed4minus1',change)
    write('duration_arms','sample total probe lag arm E waveform_ratio median_weak median_strong15 premature_mean premature_max',perf)


def contrast(ds):
    rows=[]
    for name in ('halfstep','otherfit'):
        b=ds[name];a=ds['main'][:len(b)]
        for x,y in pairs:
            r,s=results(a,x,y),results(b,x,y)
            for lag,delay in enumerate((-3,0)):
                for j,probe in enumerate((1,4)):
                    f=lambda z:z[:,j,lag]
                    t,u=[f(z['eligible']) for z in (r,s)]
                    rr,ss=[f(z['eligible']&z['good']) for z in (r,s)]
                    rows.append([name,x,y,delay,probe,len(a),int(sum(t!=u)),int(sum(rr)),int(sum(ss)),int(sum(rr!=ss)),
                                 int(sum((rr!=ss)&t&u)),float(np.median(abs(f(r['veto'])-f(s['veto'])))),
                                 float(np.median(abs(f(r['timed'])-f(s['timed']))))])
    write('duration_validation','compare from to lag probe n eligibility_flips primary alternative flips shared_flips median_abs_veto median_abs_timed',rows)


if __name__=='__main__':
    data={name:read(path,n) for name,path,n in zip(('main','halfstep','otherfit'),sys.argv[1:],(288,96,96))}
    assert len(data)==3
    table(data)
    contrast(data)
