"""Interleaved trial cross-products. Aggregate tables for DANDI 000458."""
import sys
import numpy as np
from pathlib import Path
from epochs import inputs
from statecell import save

windows=[(-300,-100),(10,50),(100,300)]
alternate=[(-300,-100),(14,40),(120,240)]
axis=np.arange(-500,500,2)


def samples(cache):
    for _,path in inputs(cache):
        with np.load(path.with_suffix('.npz')) as file:
            yield dict(file)


def pick(f,mode='stationary',test='isoflurane'):
    ok=f['valid'].copy()
    if mode=='stationary':ok&=~f['running']
    elif mode=='pre':ok&=f['pre']==0
    else:assert mode=='all'
    for k in sorted(set(f['current']),reverse=True):
        both=[np.flatnonzero(ok&(f['current']==k)&(f['condition']==v)) for v in ['awake',test]]
        n=min(map(len,both))//2*2
        if n>=10:
            return [x[np.linspace(0,len(x)-1,n).round().astype(int)] for x in both]


def metric(arr,wins=windows):
    h=np.stack([arr[j::2].mean(0,dtype=float) for j in range(2)])
    h-=h.mean(1,keepdims=True)
    signals=h.prod(0).mean(0)
    return np.array([signals[(axis>=a)&(axis<b)].mean() for a,b in wins])


def report(cache,out):
    rows=[]
    d=list(samples(cache))
    for test in ('isoflurane','recovery'):
        for mode in ('stationary','pre','all'):
            for title,wins in [('primary',windows),('alternate',alternate)]:
                for subset in ('all','superficial'):
                    vals=[]
                    for f in d:
                        if subset!='all' and f['depth']!=subset:continue
                        pair=pick(f,mode,test)
                        if not pair:continue
                        a,b=pair
                        vals.append([len(a),*metric(f['ep'][a],wins),*metric(f['ep'][b],wins)])
                    n,x,y,z,u,v,w=np.array(vals).T
                    ok=(y>0)&(z>0)
                    q=(w[ok]/z[ok]-v[ok]/y[ok])
                    rows.append([test,mode,title,subset,len(n),int(sum(n)),int(min(n)),
                                 *[np.median(t) for t in (x,y,z,u,v,w,v-y,w-z)],
                                 sum(v<y),sum(w<z),sum(ok),sum(q<0),np.median(q) if len(q) else 'NA'])
    save(out/'evoked.tsv','test mask windows depth mice trials_per_arm min_trials A_pre A_early A_late B_pre B_early B_late med_early_change med_late_change early_lower late_lower usable larger_late_reduction med_relative_gap',rows)


if __name__=='__main__':
    report(*map(Path,sys.argv[1:]))
