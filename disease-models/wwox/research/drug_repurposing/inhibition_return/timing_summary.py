"""Estimate response on identical profiles when only timing or failure correlation changes."""
import sys
import math
import numpy as np
from synphys import write


def table(path,n,trials):
    a=np.genfromtxt(path,delimiter='\t',names=True).reshape(n,19,4)
    assert (a['profile']==np.flatnonzero(np.arange(n*2)//3%2==0)[:,None,None]).all()
    assert (a['rev']==[-85,-68,-53,-40]).all()
    assert (a[:,1:,:]['lag']==np.repeat([-3,0,3],6)[None,:,None]).all()
    assert (a[:,1:,:]['fraction']==np.tile([.25,.47,.5,.61,.75,1.],3)[None,:,None]).all()
    assert (a['n']==trials).all() and (a['p_weak']<=a['p_strong']).all()
    b=np.stack([a['p_weak'],a['p_strong']],axis=-1)
    return b[:,0],b[:,1:].reshape(n,3,6,4,2)


def scenario(b,x,q):
    # Same expected waveform. One all-or-none source versus four unrelated equal contacts.
    b=b[:,None]
    full=x[:,:,5]
    independent=np.zeros_like(full)
    for k,data in enumerate([b,x[:,:,0],x[:,:,2],x[:,:,4],full]):
        independent+=math.comb(4,k)*q**k*(1-q)**(4-k)*data
    return {'graded':x[:,:,[.25,.47,.50,.61,.75,1].index(q)],'common':(1-q)*b+q*full,'independent':independent}


def event(b,s):
    v=b[:,None,:,0]-s[:,:,:,0]
    h=s[:,:,:,1]
    return v,h


def report(b,x):
    transitions=[];comparisons=[]
    for q in (1.,.75,.61,.47):
        d=scenario(b,x,q)
        for t,s in d.items():
            if q==1 and t!='graded':continue
            v,h=event(b,s)
            for k,rev in enumerate([-85,-68,-53,-40]):
                a=v[:,0,k]
                for j,lag in [(1,0),(2,3)]:
                    z=v[:,j,k]
                    keep=h[:,j,k]>=.8
                    strict=keep&(h[:,j,k]>=b[:,k,1]-.05)
                    sw=(a<=-.05)&(z>=.10)
                    transitions.append([q,t,rev,lag,len(a),*map(int,[(a<=-.05).sum(),(z>=.10).sum(),
                        sw.sum(),(sw&(a<=-.10)).sum(),(sw&keep).sum(),(sw&strict).sum(),
                        ((a>=.10)&(z<=-.05)).sum()]),*map(float,[np.median(a),np.median(z),np.median(z-a)])])
        if q==1:continue
        for title,other in [('graded','common'),('independent','common'),('graded','independent')]:
            v,h=event(b,d[title]);v2,h2=event(b,d[other])
            for k,rev in enumerate([-85,-68,-53,-40]):
                for j,lag in enumerate([-3,0,3]):
                    e=v[:,j,k]-v2[:,j,k]
                    first=(e>=.10)&(v[:,j,k]>=.10)
                    second=(e<=-.10)&(v2[:,j,k]>=.10)
                    a=(h[:,j,k]>=.8)&(h[:,j,k]>=h2[:,j,k]-.05)
                    a2=(h2[:,j,k]>=.8)&(h2[:,j,k]>=h[:,j,k]-.05)
                    comparisons.append([q,title,other,rev,lag,len(e),int((e>=.1).sum()),int((e<=-.1).sum()),
                                        int((first&a).sum()),int((second&a2).sum()),
                                        int(((v[:,j,k]<=-.05)&(v2[:,j,k]>=.1)).sum()),
                                        int(((v2[:,j,k]<=-.05)&(v[:,j,k]>=.1)).sum()),
                                        *map(float,np.quantile(e,[.10,.5,.9]))])
    write('timing_shift','q model reversal to_lag n early_adverse later_useful switch strict_adverse_switch switch_strong switch_strict reverse early_median later_median change_median',transitions)
    write('timing_mixture','q first second reversal lag n first_gain second_gain first_guard second_guard adverse_first adverse_second p10 median p90',comparisons)


def validate(a,b):
    rows=[]
    for q in (1.,.75,.61,.47):
        for model in ['graded','common','independent']:
            if q==1 and model!='graded':continue
            v,h=event(a[0],scenario(*a,q)[model]);v=v[:len(b[0])];h=h[:len(b[0])]
            w,y=event(b[0],scenario(*b,q)[model])
            for j in [1,2]:
                d=np.abs(v[:,j]-w[:,j])
                u=(v[:,0]<=-.05)&(v[:,j]>=.10)
                t=(w[:,0]<=-.05)&(w[:,j]>=.10)
                rows.append([q,model,3*(j-1),d.size,*map(float,np.quantile(d,[.5,.95,1])),
                             int(u.sum()),int(t.sum()),int((u!=t).sum()),int(((u&(h[:,j]>=.8))!=(t&(y[:,j]>=.8))).sum())])
    write('timing_validation','q model to_lag n median_abs p95_abs max_abs switches switches_rep disagreements guard_disagreements',rows)


if __name__=='__main__':
    data=table(sys.argv[1],1152,32768)
    report(*data)
    if len(sys.argv)>2:validate(data,table(sys.argv[2],192,65536))
