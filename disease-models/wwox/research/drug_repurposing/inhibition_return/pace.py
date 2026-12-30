"""Cross-products at fixed event count. Two-prefix omission, not statistical replication."""
from itertools import combinations
from collections import defaultdict
import numpy as np
from synphys import write
from transfer import read
from history import measures
import sys


def main(path):
    x,i,g,_,_,stable=read(path)
    p=i[:,0].astype(int);t=i[:,10].astype(int);r=i[:,14].astype(int)
    out=[];counts=[]
    for group in ('coarse','patch'):
        good=(i[:,7]==group)&stable
        choices=[((rate,250),(50,250)) for rate in (10,20,100)] if group=='coarse' else [((50,250),(50,4000))]+[((50,t0),) for t0 in (125,250,500,1000,4000)]
        for case in choices:
            cond='-'.join(str(h)+'Hz'+str(q) for h,q in case)
            ids=defaultdict(list)
            for k in np.unique(p[good]):
                ix=[np.where(good&(p==k)&(t==u)&(r==hz))[0] for hz,u in case]
                if min(map(len,ix))>=3: ids[i[ix[0][0],3]].append(ix)
            ns=len(ids);pairs=[v for kk in ids.values() for v in kk]
            head=[group,cond,ns,len(pairs)]
            counts.append(head+[sum(len(v[m]) for v in pairs) if m<len(case) else 'NA' for m in range(2)])
            if ns<3:continue
            for label,y in [('primary',g['response']),('ordinary',g['fit']),('corrected',g['response']-g['noise'])]:
                if not all(np.isfinite(y[q]).all() for pair in pairs for q in pair):continue
                prefix=[]
                for ll in ids.values():
                    obs=[]
                    for pair in ll:
                        c=np.array([measures(y[q])[0][0] for q in pair])
                        w=np.mean([(y[q].mean(0)**2).mean() for q in pair])
                        assert w>0
                        obs.append(np.stack([c,c/w]))
                    prefix.append(np.mean(obs,axis=0))
                a=np.array(prefix)
                a=np.concatenate([a,a[:,:,:,1:]-a[:,:,:,:1]],axis=-1)
                if len(case)==2:a=np.concatenate([a,a[:,:,:1,:]-a[:,:,1:,:]],axis=2)
                for k,scale in enumerate(('mV2','scaled')):
                    for m,code in enumerate(('first','second','difference')[:a.shape[2]]):
                        for b,test in enumerate(('continuous','return','adjusted')):
                            s=a[:,k,m,b]
                            drop=[(s.sum()-s[j]-s[l])/(ns-2) for j,l in combinations(range(ns),2)]
                            out.append(head+[label,scale,code,test,float(s.mean()),float(np.median(s)),int(sum(s>0)),float(min(drop)),float(max(drop))])
    write('pace_support','family condition prefixes pairs n1 n2',counts)
    write('pace','family condition prefixes pairs fit units contrast measure mean median positive omit2_low omit2_high',out)


if __name__=='__main__':main(sys.argv[1])
