"""Crossed sensitivity panels. Repeated settings share underlying draws."""
from synphys import write
import numpy as np
import sys


def read(path,size):
    a=np.genfromtxt(path,delimiter='\t',names=True,dtype=None,encoding='utf-8')
    assert a.size==189*size
    a=a.reshape(size,3,3,3,7)
    assert (a['id']==np.flatnonzero(np.arange(size*2)//3%2==0)[:,None,None,None,None]).all()
    assert (a['lag']==np.array([-3,0,3])[None,:,None,None,None]).all()
    assert (a['state']==np.arange(3)[None,None,:,None,None]).all()
    assert (a['signal']==np.arange(3)[None,None,None,:,None]).all()
    assert (a['model']==['none','base','a','b','c','cE','cG']).all()
    assert (a['n']==16384).all()
    assert (a['pre']+a['by15']<=a['any']+1e-6).all()
    assert (a['by5']<=a['by15']).all()
    assert np.max(abs(a['amp53'][...,2:5]-.61*a['amp53'][...,1:2]))<2e-6
    return a


def contrasts(a,j,state,sig,deadline,floor):
    # Pre-train comparator is the original unshifted profile at that lag.
    # State 1 and 2 have identical residual voltage, with or without recalibration.
    pre=a[:,j,0];d=a[:,j,state]
    def vals(z):
        return z[:,0,:1]['any']-z[:,0,:]['any'],z[:,sig,:][deadline]
    pv,ph=vals(pre);v,h=vals(d)
    entry=(pv[:,1]>=.10)&(ph[:,1]>=floor)
    groups={}
    for label,q,r,c in [('G_only',2,2,1),('E_only',3,1,3),('mixed',4,5,6)]:
        lost=entry&(v[:,q]<=pv[:,1]-.10)
        values=[]
        for t in (q,r,c,1):
            good=(v[:,t]>=pv[:,1]-.05)&(v[:,t]>=v[:,q]+.05)
            guard=(h[:,t]>=ph[:,1]-.05)&(h[:,t]>=floor)
            values.append((lost&good&guard,lost&good&~guard,lost&(v[:,t]<v[:,q]-.05),v[:,t]-v[:,q],h[:,t]-h[:,q]))
        groups[label]=(entry,lost,values)
    return groups


def summarize(a):
    rows=[];sens=[];quality=[]
    for j in range(3):
        for state in range(3):
            r=a[:,j,state]
            for sig in range(3):
                for mm in range(7):
                    y=r[:,sig,mm]
                    z=y['latency'];z=z[z>=0]
                    quality.append([3*j-3,state,sig,y['model'][0],len(y),
                       *map(float,np.quantile(y['any'],[.1,.5,.9])),float(np.mean(y['pre'])),
                       float(np.median(y['by5'])),float(np.median(y['by15'])),len(z),
                       float(np.median(z)) if len(z) else 'NA'])
            for sig in [1,2]:
                for deadline in ('by15','by5'):
                    for floor in (.8,.9):
                        for label,(entry,lost,vals) in contrasts(a,j,state,sig,deadline,floor).items():
                            _,e,g,b=vals
                            flags=[e[0]&~g[0],g[0]&~e[0],e[0]&g[0],lost&~(e[0]|g[0])&b[0],
                                   lost&~(e[0]|g[0]|b[0])]
                            counts=[int(q.sum()) for q in flags]
                            assert sum(counts)==sum(lost)
                            row=[j*3-3,state,sig,deadline,floor,label,len(a),int(entry.sum()),int(lost.sum()),*counts]
                            sens.append(row)
                            if deadline!='by15' or floor!=.8:continue
                            for name,item in zip(['restore_E','restore_G','both'],[e,g,b]):
                                rows.append([*row,name,*[int(t.sum()) for t in item[:3]],
                                             *[(float(np.median(t[lost])) if lost.any() else 'NA') for t in item[3:]]])
    hd='lag state signal deadline floor underlying profiles eligible lost E_only G_only either both_required none'
    write('inverse_results',hd+' correction recovered failed_guard reduced_veto median_veto_gain median_timed_gain',rows)
    write('inverse_sensitivity',hd,sens)
    write('inverse_outputs','lag state signal model profiles response_p10 response_median response_p90 mean_early median5 median15 latency_n median_mean_latency',quality)
    return rows


def holding(a):
    # One row per profile. Contrast a second voltage under known and unknown passive gain.
    u=a[:,0,0,0];rows=[];tests=[]
    for mm in [1,2,3,4]:
        b=u[:,mm]
        amp=b['amp53'];amp2=b['amp76']
        diff=(amp2-amp)/22.8
        est=amp/diff-53.2
        assert np.max(abs(est-b['erev']))<.002
        for key,v in [('g_fraction',b['gaba_nS']/u[:,1]['gaba_nS']),('amp53',amp),('amp76',amp2),
                      ('isolated_gain',diff),('E_error',abs(est-b['erev']))]:
            rows.append([b['model'][0],key,len(v),*map(float,np.quantile(v,[0,.1,.5,.9,1]))])
    for m1,m2 in [(2,3),(2,4),(3,4)]:
        x=u[:,m1];y=u[:,m2]
        for k in ['b','b15','half']:
            # Both amplitudes at identical leak within a pair. Bound resolution by absolute error per observation.
            d=abs(x[k]*(x['erev']+76)-y[k]*(y['erev']+76))
            for err in [.05,.1,.25,.5]:
                tests.append([x['model'][0],y['model'][0],k,err,len(d),int((d>2*err).sum()),*map(float,np.quantile(d,[.1,.5,.9]))])
    write('inverse_holding','model variable n minimum p10 median p90 maximum',rows)
    write('inverse_resolution','one two leak err_mV n separated p10 median p90',tests)


def validation(a,b):
    rows=[]
    for j in range(3):
        for state in [0,1,2]:
            for sig in (1,2):
                defs=[contrasts(d,j,state,sig,'by15',.80) for d in (a[:len(b)],b)]
                for cause in defs[0]:
                    x,y=defs[0][cause],defs[1][cause]
                    cols=[(x[k],y[k]) for k in [0,1]]+[(x[2][k][0],y[2][k][0]) for k in [1,2,3]]
                    rows.append([j*3-3,state,sig,cause,len(b),*[int((u!=v).sum()) for u,v in cols]])
    write('inverse_validation','lag state signal cause profiles eligibility_flips loss_flips E_flips G_flips both_flips',rows)


if __name__=='__main__':
    a=read(sys.argv[1],576);summarize(a);holding(a)
    if len(sys.argv)>2:validation(a,read(sys.argv[2],96))
