"""Aggregate paired artificial profiles. No inference from draw frequencies to a population."""
import sys
import numpy as np
from synphys import write


def read(path, size):
    a=np.genfromtxt(path,delimiter='\t',names=True)
    assert a.size==12*size
    a=a.reshape(size,3,4)
    assert (a['profile']==np.arange(size)[:,None,None]).all()
    assert (a['cell']==a['profile']%3).all()
    assert (a['background']==a['profile']//3%2).all()
    assert (a['gain']==np.array([1.,1.5,2.2])[None,:,None]).all()
    assert (a['reversal']==[-85,-68,-53,-40]).all()
    assert (a['n']==32768).all()
    for k in ('weak','strong','fixed','fixed_strong'):
        assert np.all((0<=a[k+'G'])&(a[k+'G']<=1.))
        assert np.all(a[k+'0']==a[k+'0'][:,:,:1])
    assert (a['weak_drive']<a['strong_drive']).all()
    return a


def delta(x):
    return x['weak0']-x['weakG']


def tabulate(a):
    rows=[];sens=[]
    for group in [0,1]:
        for cell in [-1,0,1,2]:
            c=a[(a[:,0,0]['background']==group) & ((cell<0)|(a[:,0,0]['cell']==cell))]
            for e in range(4):
                ref=c[:,0,e];v=delta(ref)
                for j in (1,2):
                    q=c[:,j,e]
                    smaller=q['deflection']<ref['deflection']
                    base=smaller&(v>=.10)
                    d=delta(q)-v
                    h=q['strongG']-ref['strongG']
                    keep=(h>=-.05)&(q['strongG']>=.80)
                    gain=d>=.05
                    spare=d>=-.05
                    fixed=q['fixed0']-ref['fixed0']
                    rows.append([group,cell,q['gain'][0],q['reversal'][0],len(ref),
                        int(smaller.sum()),int((smaller&(fixed<=-.05)).sum()),
                        int((smaller&(q['fixedG']-ref['fixedG']<=-.05)).sum()),
                        int((smaller&spare).sum()),int((smaller&gain).sum()),
                        int(base.sum()),int((base&spare).sum()),int((base&gain).sum()),
                        int((base&keep&spare).sum()),int((base&keep&gain).sum()),
                        int((base&(delta(q)<=-.05)).sum()),
                        *[float(np.median(z)) for z in (v,delta(q),d,h,fixed,q['weak_drive']/ref['weak_drive'])]])
                    if cell!=-1:continue
                    for label,valid in [('all',np.ones_like(v,dtype=bool)),('early',q['lag']<0),
                                        ('overlap',(q['lag']>=0)&(q['lag']<4)),('late',q['lag']>=4)]:
                        for tol in [.025,.05,.10]:
                            for floor in [.7,.8,.9]:
                                b=base&valid
                                guard=(h>=-tol)&(q['strongG']>=floor)
                                sens.append([group,q['gain'][0],q['reversal'][0],label,tol,floor,int(b.sum()),
                                             int((b&guard&(d>=-tol)).sum()),int((b&guard&(d>=tol)).sum())])
    write('veto_grid','background cell gain reversal n smaller fixed0_loss fixedG_loss retained stronger useful retained_useful stronger_useful retained_guard stronger_guard reversed median_veto_initial median_veto_final median_change median_strong_change median_fixed0_change median_drive_ratio',rows)
    write('veto_sensitivity','background gain reversal timing tol floor useful retained_guard stronger_guard',sens)
    # Change of reversal alone, matched profile, leak and noise.
    rows=[]
    for group in [0,1]:
        c=a[a[:,0,0]['background']==group]
        for j in range(3):
            for e in range(4):
                q=c[:,j,e];u=delta(q);v=delta(c[:,j,0])
                for lag,b in [('all',np.ones_like(v,dtype=bool)),('early',q['lag']<0),
                              ('overlap',(q['lag']>=0)&(q['lag']<4)),('late',q['lag']>=4)]:
                    rows.append([group,q['gain'][0],q['reversal'][0],lag,int(b.sum()),int((b&(u>=.1)).sum()),
                                 int((b&(u<=-.05)).sum()),int((b&(v>=.1)&(u<=-.05)).sum()),
                                 int((b&(u>=.10)&(q['strongG']>=.80)).sum()),
                                 *map(float,np.quantile(u[b],[.1,.5,.9]))])
    write('veto_polarity','background gain reversal timing n useful adverse useful_to_adverse selective p10 median p90',rows)


def compare(a,b):
    # Fresh noise, halved timestep. Crossings at sampled times only.
    a=a[:len(b)]
    rows=[]
    for key,fn in [('veto',delta),('veto_change',lambda x:delta(x)-delta(x[:,:1,:])),
                   ('strong',lambda x:x['strongG']),('deflection',lambda x:x['deflection'])]:
        x,y=fn(a),fn(b)
        for e in range(4):
            u,v=x[:,:,e],y[:,:,e]
            rows.append([key,b[0,0,e]['reversal'],u.size,*map(float,np.quantile(abs(u-v),[.5,.95,1])),
                         int(((u>=.05)!=(v>=.05)).sum()) if key!='deflection' else 'NA'])
    write('veto_validation','metric reversal n median_abs p95_abs max_abs changed_at_005',rows)
    assert np.array_equal(a['lag'],b['lag'])
    assert np.array_equal(a['threshold'],b['threshold'])


if __name__=='__main__':
    a=read(sys.argv[1],2304)
    tabulate(a)
    if len(sys.argv)>2: compare(a,read(sys.argv[2],384))
