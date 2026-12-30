"""Reconstruct the maximum added chloride for a useful gain, at fixed kinetics.
Bounds apply to conditional profiles. First loss is measured on a grid.
"""
from pathlib import Path
import numpy as np
from synphys import write
import duration_summary as ds
import sys


def parse(path,n,d):
    a=np.loadtxt(path,skiprows=1).reshape(n,2,2,2,202,9)
    assert np.array_equal(a[...,0],np.broadcast_to(d['id'][...,:1],a.shape[:-1]))
    for k,j in enumerate(['probe','lag','drive','n']):
        assert (a[...,k+1 if k!=3 else 6]==d[j][...,:1]).all()
    z=a[0,0,0,0,:,4]
    assert (a[...,4]==z).all()
    assert np.all(np.diff(a[...,5],axis=-1)>0)
    assert np.all(np.diff(a[...,7],axis=-1)>=0)
    assert np.all(np.diff(a[...,8],axis=-1)>=0)
    assert (a[...,8]<=a[...,7]).all()
    idx=np.argmin(abs(z-1.28215))
    assert abs(z[idx]-1.28215)<.00001
    for j,k in [(0,'length'),(idx,'load')]:
        for q,col in enumerate(('any','pre')):
            err=abs(a[...,j,7+q]-d[col][...,ds.arms.index(k)]*8192)
            assert err.max()<.01,err.max()
    return z,a[...,7:9]/8192


def run(folder):
    totals=[];grid=[];paired=[]
    for src,name,n in [('main','main',288),('halfstep','half',96),('otherfit','alt',96)]:
        d=ds.read(folder/f'duration_{name}.tsv',n)
        z,q=parse(folder/f'reserve_{name}.tsv',n,d)
        v=d['any'][:,:,:,0,2,None]-q[:,:,:,0,:,0]
        strong=q[:,:,:,1,:,0]-q[:,:,:,1,:,1]
        g=(strong>=.8)&(strong>=d['by15'][:,:,:,1,1,None]-.05)&(strong>=d['by15'][:,:,:,1,2,None]-.05)
        for margin in (.05,.1):
            ref=ds.results(d,'return','length',margin)
            entry=ref['eligible']
            for sel in ['all','depleted','both']:
                group={'all':entry,'depleted':entry&ref['loss'],'both':entry&entry.all(axis=1,keepdims=True)}[sel]
                passes=(v>=margin)&g&group[...,None]
                # Check that a gain cannot reappear among profiles already passing.
                first=passes[...,0]
                back=np.any((np.diff(passes.astype(int),axis=-1)>0)&first[...,None],axis=-1)
                for lag,l in enumerate([-3,0]):
                    for j,probe in enumerate((1,4)):
                        m=first[:,j,lag]
                        p=passes[:,j,lag]
                        scope=group[:,j,lag]
                        f=p[m]
                        kept=f.all(axis=1)
                        # Code >2 mM as infinity. Use inverse CDF order statistics.
                        lim=np.where(kept,np.inf,z[np.argmin(f,axis=1)])
                        cut=np.sort(lim)[np.ceil(np.array([.1,.5,.9])*len(lim)).astype(int)-1] if len(lim) else []
                        totals.append([src,margin,l,probe,sel,int(scope.sum()),len(f),int(sum(kept)),int(sum(lim<=.1)),int(sum(back[:,j,lag])),
                                     *([float(x) if np.isfinite(x) else '>2' for x in cut] if len(cut) else ['NA']*3)])
                        for k in (0,.1,.25,.5,.75,1,1.28215,1.5,2):
                            b=np.argmin(abs(z-k))
                            w=v[:,j,lag,b]
                            grid.append([src,margin,l,probe,sel,float(z[b]),int(scope.sum()),int(p[:,b].sum()),int(f[:,b].sum()),int((scope&(w<=-margin)).sum()),int((scope&(w>=margin)&~g[:,j,lag,b]).sum())])
                    both=first[:,:,lag].all(axis=1)
                    if both.any():
                        f=passes[both,:,lag]
                        lim=np.where(f.all(axis=2),np.inf,z[np.argmin(f,axis=2)])
                        cuts=np.quantile(lim,[.1,.5,.9],axis=0,method='inverted_cdf').T.flatten()
                        paired.append([src,margin,l,sel,len(f),int(sum(lim[:,0]<lim[:,1])),int(sum(lim[:,0]==lim[:,1])),int(sum(lim[:,0]>lim[:,1])),
                                       *[float(x) if np.isfinite(x) else '>2' for x in cuts]])
    head='sample margin lag probe denominator'
    write('reserve_threshold',head+' eligible start over2 by01 reentry p10 median p90',totals)
    write('reserve_grid',head+' extraCl eligible pass retained worsened failed_guard',grid)
    write('reserve_paired','sample margin lag denominator start_both first_earlier tie fourth_earlier p10_first median_first p90_first p10_fourth median_fourth p90_fourth',paired)


if __name__=='__main__':run(Path(sys.argv[1]))
