"""Cross-sweep determinant for paired recovery. Descriptive only."""
from collections import defaultdict
import sys
import numpy as np
from synphys import write
from gaps import subset,panels


def measures(a):
    # Rows are sweeps, columns are positions. A positive signed amplitude
    # consistently means inhibition in the expected direction.
    a=np.stack([a[:,::4],a.reshape(len(a),3,4)[:,:,1:].mean(-1)],axis=-1)
    n=len(a)
    A,B=a[:,0,:].T
    C,D=a[:,1:,:].transpose(2,0,1)
    auto=(A[:,None]*D-B[:,None]*C).sum(0)
    naive=A.mean()*D.mean(0)-B.mean()*C.mean(0)
    cross=(naive*n*n-auto)/(n*(n-1))
    # Verify the off-diagonal estimator with an explicit sweep mask.
    cmp=A[:,None,None]*D[None,:,:]-B[:,None,None]*C[None,:,:]
    assert np.allclose(cross,cmp[~np.eye(n,dtype=bool)].mean(0))
    return np.array([cross,naive,auto/n]),a.mean(0)


def summary(z):
    # first, no added interval; second, actual returning train
    comp=np.stack([z[:,0,:],z[:,1,:],z[:,0,:]-z[:,1,:]],axis=1)
    return np.concatenate([comp,comp[:,:,1:]-comp[:,:,:1]],axis=-1)


def report(t,head,rows):
    for j,gap in enumerate(('short','long','short_minus_long')):
        for k,pos in enumerate(('continuous','return','return_minus_continuous')):
            v=t[:,j,k]
            y=(v.sum()-v)/(len(v)-1)
            rows.append([*head,gap,pos,*[float(x) for x in (v.mean(),np.median(v),min(y),max(y))],
                         int(sum(v>0)),int(sum(v<0))])


def main(path):
    x,i=subset(path);g=panels(x,i)
    slope,peak=g['slope'],g['peak']
    stable=(x[:,:,12]==1).all(1)&np.isfinite(peak).all(1)&np.isfinite(slope).all(1)
    stable&=(abs(slope[:,8]/slope[:,0]-1)<=.05)&(abs(peak[:,8]-peak[:,0])<=2)
    p,t=i[:,0].astype(int),i[:,10].astype(int)
    out=[];pooled=[]
    for group in ('PV-ex','sst-ex','PV-in'):
        sel=stable&(i[:,7]==group)
        for delay in (125,250,500,1000,2000):
            ids=defaultdict(list)
            for k in np.unique(p[sel]):
                q=[np.where(sel&(p==k)&(t==u))[0] for u in (delay,4000)]
                if min(map(len,q))>=3: ids[i[q[0][0],3]].append(q)
            if len(ids)<4:continue
            pp=[k for v in ids.values() for k in v]
            head=[group,delay,len(ids),len(pp),*[sum(len(z[j]) for z in pp) for j in (0,1)]]
            if group=='PV-ex' and delay==250:assert head[2:]==[22,41,225,200]
            for label,y in [('primary',g['response']),('ordinary',g['fit']),('corrected',g['response']-g['noise']),('baseline',g['noise'])]:
                if not all(np.isfinite(y[q]).all() for pair in pp for q in pair):continue
                prefix=[];amps=[]
                for qq in ids.values():
                    coll=[[measures(y[q]) for q in pair] for pair in qq]
                    prefix.append(np.mean([[r[0] for r in pr] for pr in coll],0))
                    amps.append(np.mean([[r[1] for r in pr] for pr in coll],0))
                prefix=np.array(prefix)
                for k,mode in enumerate(('cross','naive','within')):
                    report(summary(prefix[:,:,k,:]),[*head,label,mode],out)
                # Pool before multiplication to expose differences from connection weighting.
                for mode,a in [('prefix',np.array(amps)),('grand',np.mean(amps,axis=0,keepdims=True))]:
                    det=a[:,:,0,0,None]*a[:,:,1:,1]-a[:,:,0,1,None]*a[:,:,1:,0]
                    comp=summary(det)
                    if mode=='prefix':report(comp,[*head,label,mode],out)
                    else:pooled.append([*head,label,*comp[0].ravel().tolist()])
    cols='group short_ms prefixes pairs short_n long_n fit '
    write('history',cols+'product gap comparison mean median omit_min omit_max positive negative',out)
    write('history_pooled',cols+' '.join(g+'_'+p for g in ('short','long','diff') for p in ('continuous','return','corrected')),pooled)


if __name__=='__main__':main(sys.argv[1])
