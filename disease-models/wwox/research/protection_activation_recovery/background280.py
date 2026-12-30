"""Mixture feasibility in marker sign space. Reference proportions only, never WWOX cell estimates.
python3 background280.py REF_CACHE OUT. Assumptions discussed in pulse280.md.
"""
from human279 import load_ref,Path,sys,dump,np
from simple279 import cal,spare
from scipy.optimize import linprog
import csv
def fit(M):
    # Each row represents a direction. Maximize the weakest signed difference in normalized units.
    n=M.shape[1]
    r=linprog(np.r_[np.zeros(n),-1.],A_ub=np.c_[-M,np.ones(len(M))],b_ub=np.zeros(len(M)),A_eq=np.r_[np.ones(n),0][None,:],b_eq=[1],bounds=[(0,None)]*n+[(None,None)],method='highs')
    assert r.success
    return r.x[-1]
def bound(prob,keys,markers,refs,stable,lower,inc):
    # Sensitivity only. k is how far the weakest leave-one log change
    # can be approached by the indicator surface, on every retained ratio.
    # Require each denominator to stay >= 1/4 of its starting detection.
    keys=[(g,r) for g,r in keys if g in inc]
    u=np.array([prob[markers.index(g)]for g,r in keys])
    v=np.array([prob[len(markers)+refs.index(r)]for g,r in keys])
    sign=np.array([stable[k] for k in keys])
    t=np.array([lower[k]for k in keys])
    a,b=0.,1.
    for _ in range(24):
        k=.5*(a+b)
        val=fit(np.r_[sign[:,None]*(u-v*t[:,None]**k),prob[len(markers):]-.25])
        if val>1e-8:a=k
        else:b=k
    return a
def run(q,out):
    d,x=load_ref(q)
    labels=d['celltype_reannot']
    refs='SYN1 SNAP25 SYT1 MAP2'.split()
    markers=cal+spare
    # Retain signs consistent across single-library omissions and the arithmetic sensitivity.
    f=Path(__file__).with_name('directions279.tsv')
    if not f.exists():f=out/'directions279.tsv'
    stable={}; lower={}
    for t in csv.DictReader(f.open(),delimiter='\t'):
        if t['reference'] not in refs:continue
        s=int(t['stable_sign'])
        if (s==1 and float(t['min_mean'])>1)or(s==-1 and float(t['max_mean'])<1):
            stable[t['marker'],t['reference']]=s
            lower[t['marker'],t['reference']]=(min(float(t['min_omit']),float(t['min_mean'])) if s==1 else max(float(t['max_omit']),float(t['max_mean'])))
    rows=[];terms=[]
    for basis in ('tel','all'):
        select=np.array([v.startswith(('Cortical','MGE','LGE','GE ')) if basis=='tel'else v!='Unknown' for v in labels])
        a=np.flatnonzero(select)
        labs,category=np.unique(labels[a],return_inverse=True)
        lin=d['line'][a];org=d['organoid'][a]
        Z=np.array([x[s][a]for s in markers+refs],float)
        for avg in ['cell','line']:
            for omit in [-1]+list(range(len(np.unique(lin)))):
                keep=np.ones(len(a),bool)if omit<0 else lin!=np.unique(lin)[omit]
                cn=np.bincount(category[keep],minlength=len(labs))
                good=np.where(cn>=30)[0]
                profiles=[]
                for g in good:
                    k=keep&(category==g)
                    if avg=='cell':profiles.append(Z[:,k].mean(1))
                    else:profiles.append(np.mean([Z[:,k&(lin==l)].mean(1)for l in np.unique(lin[k])],0))
                P=np.stack(profiles,1)
                # Components as observed in the reference organoids.
                mix=np.stack([np.bincount(category[keep&(org==o)],minlength=len(labs))[good]for o in np.unique(org[keep])])
                mix=mix[mix.sum(1)>=30].astype(float);mix/=mix.sum(1,keepdims=True)
                for geom,h in [('observed_hull',mix),('simplex',np.eye(len(good)))]:
                    base=P @ mix.mean(0)
                    assert base.min()>0
                    possible=(P@h.T)/base[:,None]
                    keys=list(stable)
                    M=np.stack([stable[g,r]*(possible[markers.index(g)]-possible[len(markers)+refs.index(r)]) for g,r in keys])
                    for tag,inc in [('transmitter',cal),('all',markers),('witness',cal+['SST','NPY','POU3F4','GRIN2D'])]:
                        ix=np.array([g in inc for g,r in keys])
                        val=fit(M[ix])
                        rows.append([basis,avg,geom,omit,tag,len(good),len(mix),sum(ix),len(set(k[0]for k in np.array(keys)[ix])),val,int(val>1e-6),bound(possible,keys,markers,refs,stable,lower,inc) if val>1e-6 else 0.])
                    if omit<0:
                        for g in markers:
                            pick=[j for j,(s,r)in enumerate(keys)if s!=g]
                            val=fit(M[pick]);terms.append([basis,avg,geom,g,len(pick),val,int(val>1e-6)])
    dump(out/'background280.tsv','basis regularization support omitted_line test classes organoids constraints markers max_min_margin feasible min_log_envelope',rows)
    dump(out/'delete280.tsv','basis regularization support omitted_marker constraints max_min_margin feasible',terms)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
