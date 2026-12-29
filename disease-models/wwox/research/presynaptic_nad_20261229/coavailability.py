"""Diagnostic only. Neither thinning nor within-pool co-detection creates replication."""
import numpy as np
from pathlib import Path
from nuclei import read, selections, emit, fmt, ratio
import sys
gn='NMNAT2 NAMPT SARM1 NADSYN1 NMRK1 NMNAT1 NMNAT3 ATF4 ATF6 HSF1 SOX11'.split()
pairlist=[('NMNAT2',g) for g in gn[1:]]+[('NADSYN1',g)for g in ['NAMPT','SARM1','NMRK1']]+[('NAMPT','SARM1')]
def run(folder):
    genes,idx,x,k,copies=read(folder)
    assert all(copies[g]==1 for g in gn)
    sets={name:(pick,c,w,u) for name,pick,c,w,u in selections(x,idx,k)}
    joint=[]; split=[]; signals=[]
    for group in ('E_depth','E_state','E_strict','I_state'):
        pick,c,w,u=sets[group]
        use=w>0
        for arm,m in [('ctrl',~k),('ko',k)]:
            p=m&use
            a=w*p
            z=np.bincount(c,weights=p.astype(float))
            mass=np.bincount(c,weights=a)
            for g,h in pairlist:
                A=x[idx[g]]>0
                B=x[idx[h]]>0
                pa=np.bincount(c,weights=(A&p).astype(float))/np.maximum(z,1)
                pb=np.bincount(c,weights=(B&p).astype(float))/np.maximum(z,1)
                obs=a@(A&B)
                exp=mass@(pa*pb)
                joint.append([group,arm,g,h,sum(p),sum(A&p),sum(B&p),sum(A&B&p),fmt(a.sum()),fmt(obs),fmt(exp),fmt((obs-exp)/a.sum()*100)])
        for g in gn:
            y=x[idx[g]]
            means=[1e6*(w*t)@y/((w*t)@u) for t in (~k,k)]
            signals.append([group,g,*[sum(y[use&t])for t in (~k,k)],*map(fmt,means),ratio(means[1],means[0])])
    good,c,w,u=sets['E_state']
    for g,h in [('NADSYN1','NMNAT2'),('NADSYN1','SARM1'),('NADSYN1','NAMPT'),('NADSYN1','NMRK1'),('NMNAT2','HSF1'),('NMNAT2','ATF4'),('NMNAT2','SOX11'),('NADSYN1','SOX11')]:
        for pos in [0,1]:
            sel=good&((x[idx[h]]>0)==pos)
            cnt=np.array([np.bincount(c,weights=(sel&t).astype(float)) for t in (~k,k)])
            m=np.minimum(*cnt)[c]*sel/np.maximum(cnt[k.astype(int),c],1)
            y=x[idx[g]]
            rates=[1e6*(m*t)@y/((m*t)@u) for t in (~k,k)]
            split.append([g,h,pos,round(sum(m*k)),*[sum(y[(m>0)&t])for t in (~k,k)],*map(fmt,rates),ratio(rates[1],rates[0])])
    emit('shared_detection','subset arm A B n posA posB joint matched observed expected residualPP',joint)
    emit('conditioned','outcome conditioned_on detected mass ctrlUMI koUMI ctrlCPM koCPM FC',split)
    emit('stage_signals','subset gene ctrlUMI koUMI ctrlCPM koCPM FC',signals)

    # In each stratum choose equal numbers without replacement and randomly pair nuclei.
    # Within each pair equalize depth without replacement, separately for each marginal.
    rng=np.random.default_rng(20261229)
    repeats=2000
    data=x[[idx[g] for g in gn]]
    vals=[];cells=[]
    blocks=[]
    for s in np.unique(c[w>0]):
        pair=[np.flatnonzero(good&arm&(c==s))for arm in (~k,k)]
        blocks.append((min(map(len,pair)),pair))
    for j in range(0,repeats,25):
        arrays=[[],[]]
        for n,pair in blocks:
            for a,b in enumerate(pair):
                arrays[a].append(b[np.argsort(rng.random((25,len(b))),axis=1)[:,:n]])
        draws=[np.concatenate(h,axis=1)for h in arrays]
        total=np.minimum(u[draws[0]],u[draws[1]])
        cells.extend(total.sum(axis=1))
        vals.append([rng.hypergeometric(data[:,ids],u[ids]-data[:,ids],total).sum(axis=2) for ids in draws])
    samples=np.concatenate(vals,axis=2)
    result=[]
    for g,ctrl,ko in zip(gn,*samples):
        t=ko[ctrl>0]/ctrl[ctrl>0]
        result.append([g,repeats,sum(ctrl>0),int(np.median(cells)),int(np.median(ctrl)),int(np.median(ko)),*map(fmt,np.quantile(t,[.025,.5,.975])),sum(t<1),sum(t<0.5)])
    emit('thinning','gene repeats valid_ctrl medianDepth medianCtrl medianKO q025 median q975 below1 belowHalf',result)
if __name__=='__main__':run(Path(sys.argv[1]))
