"""Assess assay coverage in small subgroups. No causal inference or nucleus-level replication."""
import prepare,os,contextlib
from tools_vt import *
import numpy as np
from collections import defaultdict
from scipy.stats import hypergeom
def run(p,r,m,out):
    gs='Cck Cnr1 Slc17a8 Gad1 Gad2 Pvalb Slc32a1 Wwox'.split()
    out=out/'cck';out.mkdir(exist_ok=True)
    prepare.features=gs
    with contextlib.chdir(out):
        prepare.encode(p,r,m,out)
    Path('cck_mosaic.tsv').write_bytes((out/'mix_sources.tsv').read_bytes())
    f=np.load(out/'mix.npz');a={k:f[k] for k in f.files}
    tags=a['t'];g=list(a['labels']).index('Wwox')
    summaries=[];signals=[];test=[]
    for reg,cx in [('Isocortex',True),('HIP',False)]:
        use=a['I']&(a['cx']==cx)
        keep=np.flatnonzero(use&np.isin(tags,[2,3,g]))
        wt=tags==g
        def pos(g):return a[g]>0
        both=pos('Cck')&pos('Cnr1')
        v=pos('Slc17a8')
        features={'any':v,'triple':v&both,'withPV':v&pos('Pvalb'),'PVgroup':v&a['pv'],'multiple':a['Slc17a8']>=2,'tripleGAD':v&both&pos('Gad1')&pos('Gad2')}
        dep=np.searchsorted(np.quantile(a['dep'][keep],[.2,.4,.6,.8]),a['dep'])
        for key,x in features.items():
            for n in (g,2,3):
                z=use&(tags==n);u=z&x
                summaries.append([reg,key,a['labels'][n],sum(z[keep]),u.sum(),len(set(a['source'][u])),len(set(a['lit'][u])),a['Slc17a8'][u].sum(),a['Wwox'][u].sum(),a['dep'][u].sum()])
        for mode,keys in [('mouse',['source']),('class',['source','sub']),('depth',['source','batch','sub','D']),('state',['source','batch','group','sub','D'])]:
            for ctrl in (2,3):
                strata=defaultdict(list)
                for i in keep:
                    if tags[i]in (g,ctrl):strata[tuple((dep if k=='D'else a[k])[i]for k in keys)].append(i)
                botharms=[np.array(s) for s in strata.values()if wt[s].any()and not wt[s].all()]
                matched=np.concatenate(botharms)
                for key,x in features.items():
                    pm=np.ones(1);mu=0;exp=0;opps=[]
                    for s in botharms:
                        h=wt[s].sum();t=x[s].sum()
                        if t:pm=np.convolve(pm,hypergeom.pmf(np.arange(min(h,t)+1),len(s),t,h))
                        exp+=h*x[s][~wt[s]].mean()
                        if t:opps.append(a['source'][s[0]])
                    k=int((x[matched]&wt[matched]).sum());assert abs(pm.sum()-1)<1e-8
                    test.append([reg,mode,a['labels'][ctrl],key,wt[matched].sum(),(~wt[matched]).sum(),len(set(opps)),k,exp,pm @ np.arange(len(pm)),pm[0],pm[:k+1].sum(),pm[k:].sum()])
    write('cck_arms','region gate arm n positive mice litters Slc17a8 Wwox UMIs',summaries)
    write('cck_opportunity','region match reference gate wwox controls miceDetected obs ctrlExpectation fixedMarginExpectation probabilityZero lower upper',test)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
