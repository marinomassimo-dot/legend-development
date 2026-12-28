"""Cross-check P17 hippocampal nuclei using existing public GEO reader and inputs."""
from pathlib import Path
import numpy as np
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'axonal_reserve_20261225'))
import astrostate
from pv_transfer import save

GENES='WWOX NPTX1 NPTX2 NPTXR ARC EGR1 FOS NPAS4 SLC12A5 SLC12A2 SYN1 SYT1 SNAP25 MAP2 RBFOX3'.split()
STATE='DCX SOX11 CALB1 PROX1 WFS1 GRIK4'.split()


def read():
    astrostate.PANEL=sorted(set(astrostate.PANEL+GENES+STATE))
    r,paths,d,x,arm=astrostate.read()
    flags={k:np.stack([x[g]>0 for g in genes.split()],axis=1) for k,genes in r.CLASSES.items()}
    multi=sum((f.sum(1)>=2).astype(int) for f in flags.values())>1
    state=np.c_[(x['DCX']+x['SOX11'])>0,*[x[g]>0 for g in STATE[2:]]]
    return d,x,arm,flags,multi,state


def matched(d,arm,flags,multi,state,stage,hits,method):
    v=flags['exc']
    use=(d>=500)&(v.sum(1)>=hits)&~multi
    if stage=='early':use&=state[:,0]
    if stage=='undetected':use&=~state[:,0]
    if stage=='calb':use&=~state[:,0]&state[:,1]
    ix=np.flatnonzero(use)
    q=np.searchsorted(np.quantile(d[ix],np.arange(1,11)/10),d[ix])
    z={'depth':q[:,None],'identity':np.c_[q,v[ix]],'state':np.c_[q,v[ix],state[ix]]}[method]
    b=np.unique(z,axis=0,return_inverse=True)[1].ravel()
    sizes=np.bincount(2*b+arm[ix],minlength=2*(1+b.max())).reshape(-1,2)
    w=sizes.min(1)[b]/sizes[b,arm[ix]]
    return ix[w>0],w[w>0],b[w>0]


def run(out):
    d,x,arm,flags,multi,state=read()
    rows=[]
    for stage in ['all','early','undetected','calb']:
        for hits in [2,3]:
            for method in ['depth','identity','state']:
                ix,w,b=matched(d,arm,flags,multi,state,stage,hits,method)
                if len(ix)==0:continue
                idx=arm[ix]
                assert np.isclose(w[idx==0].sum(),w[idx==1].sum())
                prefix=[stage,hits,method,*np.bincount(idx),round(w[idx==0].sum())]
                def avg(y):
                    return np.array([np.average(y[ix][idx==j],weights=w[idx==j]) for j in (0,1)])
                for metric in GENES+['NPTX2/ARC','NPTX2/ARC+EGR1+FOS','SLC12A5/SYN1+SYT1+SNAP25','SLC12A5/MAP2+RBFOX3']:
                    k,_,ref=metric.partition('/')
                    counts=[x[k][ix][idx==j].sum() for j in (0,1)]
                    y=avg(x[k]*1e6/d)
                    if ref:
                        den=avg(sum(x[t] for t in ref.split('+'))*1e6/d)
                        if min(den)<=0:continue
                        y/=den
                    p=avg(x[k]>0)
                    rows.append(prefix+[metric,*counts,*p,*y,y[1]/y[0] if y[0]>0 else 'NA'])
    save(out/'activity.tsv','stage hits match ctrl ko weight metric ctrl_umi ko_umi ctrl_detection ko_detection ctrl_mean ko_mean fold',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
