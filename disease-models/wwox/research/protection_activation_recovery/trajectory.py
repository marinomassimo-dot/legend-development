"""Descriptive timing and overlap checks following evoked.py."""
from evoked import samples,pick,metric,axis,windows,save
from pathlib import Path
import numpy as np
import sys


def trial_ms(ep):
    y=ep.astype(float)
    y-=y.mean(1,keepdims=True)
    s=np.square(y).mean(1)
    return np.stack([s[:,(axis>=a)&(axis<b)].mean(1) for a,b in windows],axis=1)


def paired(a,b,y):
    # Closest log-MSE pairs first, without replacement.
    dist=np.abs(np.log(y[a,None]/y[None,b]))
    out=[]
    for k in np.argsort(dist.ravel()):
        i,j=divmod(k,len(b))
        if dist[i,j]>.1:continue
        out.append((a[i],b[j]))
        dist[i,:]=np.inf
        dist[:,j]=np.inf
    if len(out)<10:return
    q=np.array(out[:len(out)//2*2]).T
    return np.sort(q,axis=1)


def even(idx,n):
    return idx[np.linspace(0,len(idx)-1,n).round().astype(int)]


def cross(f,fold):
    if len(np.unique(f['current']))<2:return
    scores=[]
    for cond in ('awake','isoflurane'):
        arm=[]
        for k in np.unique(f['current']):
            ix=np.flatnonzero(f['valid']&(~f['running'])&(f['current']==k)&(f['condition']==cond))
            a=ix[fold::2]
            b=ix[1-fold::2]
            if min(len(a),len(b))<10:continue
            val=metric(f['ep'][a])[1]
            if val>0:arm.append((val,b))
        scores.append(arm)
    opts=[(abs(np.log(x/y)),i,j) for x,i in scores[0] for y,j in scores[1]]
    if not opts:return
    _,a,b=min(opts,key=lambda x:x[0])
    n=min(len(a),len(b))//2*2
    return even(a,n),even(b,n)


def main(cache,out):
    d=list(samples(cache))
    blocks=[]
    for test in ('isoflurane','recovery'):
        for method in ('pre','stationary','power','cv0','cv1'):
            if test!='isoflurane' and method.startswith('cv'):continue
            rows=[]
            for f in d:
                pair=pick(f,'pre' if method=='pre' else 'stationary',test)
                if pair is None:continue
                if method=='power':pair=paired(*pair,trial_ms(f['ep'])[:,1])
                if method.startswith('cv'):pair=cross(f,int(method[-1]))
                if pair is None:continue
                a,b=pair
                y,z=[metric(f['ep'][t]) for t in (a,b)]
                u,v=[trial_ms(f['ep'][t]).mean(0) for t in (a,b)]
                rows.append([len(a),*y[1:],*z[1:],u[1],v[1],u[2]-u[0],v[2]-v[0]])
            if not rows:continue
            n,i,j,k,l,p,q,r,s=np.array(rows).T
            ok=(i>0)&(j>0)
            blocks.append([test,method,len(n),int(sum(n)),*map(np.median,(i,k,j,l,k-i,l-j)),
                           sum(k<i),sum(l<j),sum(ok),sum(l[ok]/j[ok]<k[ok]/i[ok]),
                           np.median(q/p),np.median(r),np.median(s),sum(s<r),sum(s>0)])
    save(out/'overlap.tsv','test method mice trials_per_arm A_early B_early A_late B_late change_early change_late lower_early lower_late usable greater_late_loss single_early_fold A_late_above_pre B_late_above_pre lower_single_late B_positive_single_late',blocks)
    rows=[]
    for mode in ('stationary','pre','all'):
        for state in ('awake','isoflurane','recovery'):
            res=[]
            for f in d:
                pair=pick(f,mode,'recovery')
                if pair is None:continue
                k=f['current'][pair[0][0]]
                t=f['start']
                g=f['condition']==state
                thirds=np.clip((3*(t-min(t[g]))/np.ptp(t[g])).astype(int),0,2)
                use=g&f['valid']&(f['current']==k)
                if mode=='stationary':use&=~f['running']
                if mode=='pre':use&=f['pre']==0
                ix=[np.flatnonzero(use&(thirds==j)) for j in range(3)]
                n=min(map(len,ix))//2*2
                if n<10:continue
                res.append([n,*np.concatenate([metric(f['ep'][even(x,n)])[1:] for x in ix])])
            n,a,b,c,e,h,j=np.array(res).T
            rows.append([mode,state,len(n),int(sum(n)),*map(np.median,(a,c,h,b,e,j,h-a,j-b)),sum(h>a),sum(j>b)])
    save(out/'thirds.tsv','mode state mice trials_per_third early1 early2 early3 late1 late2 late3 paired_early paired_late early_gain late_gain',rows)


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
