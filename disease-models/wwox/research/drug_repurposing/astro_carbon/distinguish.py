"""Cases sharing the same endpoint pattern block causal identification."""
import numpy as np
from pathlib import Path
from dataclasses import replace
from itertools import product
from collections import Counter
import sys,time
from repeat import CASES, GRID, AXES, save
from delivery import check,arms
arms5=['base','C7','C8','alanine','malate']
extra={'mpc_pc':replace(CASES['mpc_low'],pc=.05),
       'mpc_mut':replace(CASES['mpc_low'],mut=.025),
       'mut_off':replace(CASES['intact'],mut=0.),
       'pc_mut_off':replace(CASES['pc_low'],mut=0.),
       'mpc_pc_mut':replace(CASES['mpc_low'],pc=.05,mut=.025)}
def collect(tag,c,folder):
    p=folder/(tag+'.npy')
    if p.exists():return np.load(p,allow_pickle=False)
    m=np.empty((len(GRID),len(arms5)),bool)
    for i,x in enumerate(GRID):
        case=replace(c,**dict(zip(AXES,x)))
        for j,fuel in enumerate(arms5):m[i,j]=check(case,fuel,'standard')
    assert not (m[:,0,None]&~m).any()
    np.save(p,m,allow_pickle=False)
    print(tag,round(time.monotonic()-start),flush=True)
    return m
def pattern(data):
    out=[]
    for tag,m in data.items():
        assert m.shape==(len(GRID),len(arms5))
        counts=Counter(map(tuple,m.astype(int)))
        for k in sorted(counts):out.append([tag,*k,counts[k]])
    return out
def compare(data):
    out=[]
    for a,b in [('pc_low','mpc_low'),('pc_low','mpc_off'),('pc_low','shared_low'),
                ('pc_low','mpc_pc'),('pc_low','mpc_pc_mut'),('mpc_low','mpc_mut'),
                ('mpc_low','intact'),('mpc_off','intact'),('mpc_off','mpc_low'),
                ('pc_low','pc_low_waste'),('mpc_off','mpc_off_waste'),('mpc_low','mpc_low_waste')]:
        for extension,extra_cols in [('none',[]),('alanine',[3]),('malate',[4]),('both',[3,4])]:
            cols=[0,1,2]+extra_cols
            x,y=[data[s][:,cols] for s in (a,b)]
            sx,sy=[set(map(tuple,w)) for w in (x,y)]
            out.append([a,b,extension,len(x),sum((x!=y).any(axis=1)),sum(tuple(v) not in sy for v in x),
                        sum(tuple(v) not in sx for v in y),len(sx),len(sy),len(sx&sy)])
    return out
if __name__=='__main__':
    folder,replay,delivery=map(Path,sys.argv[1:4])
    start=time.monotonic();folder.mkdir(exist_ok=True)
    data={}
    for tag in CASES:
        v=np.load(replay/(tag+'_extra.npy'),allow_pickle=False)
        data[tag]=v[:,[0,1,2,3,4],1]>=8-1e-6
        path=delivery/(tag+'-standard.npy')
        if path.exists():assert np.array_equal(data[tag],np.load(path,allow_pickle=False)[:,[arms.index(g) for g in arms5]])
    for tag,c in list(extra.items())+[(t+'_waste',replace(CASES[t],spill=1)) for t in ['pc_low','mpc_off','mpc_low','intact']]:
        data[tag]=collect(tag,c,folder)
        if tag.endswith('_waste'):assert not (data[tag[:-6]]&~data[tag]).any()
    save('patterns','condition background C7 C8 alanine malate corners',pattern(data))
    save('identification','first second extra_probe n paired_difference first_unique second_unique distinct_first distinct_second shared',compare(data))
