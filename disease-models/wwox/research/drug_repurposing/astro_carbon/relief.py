"""One-at-a-time and joint release of constraints on the same settings."""
import sys,time
from pathlib import Path
from dataclasses import replace
from itertools import product
import numpy as np
from delivery import arms, axes, grid, CASES, check, save

scales=[.05,.12,.15,.28,1.]
labels=['base','C7','C8','BHP','alanine','malate','citrate','AKG']
# energy index zero fixes both respiration and yield low. One relaxes both.
energy=[(4.,.7),(10.,1.)]
def slots(i):
    mask=(grid[:,0]==energy[i][0])&(grid[:,1]==energy[i][1])
    return np.flatnonzero(mask)
assert np.array_equal(grid[slots(0),2:],grid[slots(1),2:]) and len(slots(0))==512
def split(cache,tag,scale):
    name=cache/f'{tag}_{scale}.npy'
    if not name.exists():
        ref=CASES[tag]
        out=[]
        for i in np.r_[slots(0),slots(1)]:
            c=replace(ref,**dict(zip(axes,grid[i])))
            out.append([[check(case,f,'standard') for case in [replace(c,pcc=c.pcc*scale),replace(c,pc=c.pc*scale)]] for f in ('C7','BHP')])
        np.save(name,out,allow_pickle=False)
    return np.load(name,allow_pickle=False).reshape(2,512,2,2)

def counts(*bits):return [int(np.sum(v)) for v in bits]
def report(cache,caps):
    capacities=['mpc_low','intact']
    tau=np.stack([np.load(caps/f'both_{tag}_0.15_0.0.npy',allow_pickle=False) for tag in capacities])
    assert tau.shape==(2,2048,len(arms))
    rows=[];separate=[];summary=[]
    for scale in scales:
        both=tau<=scale+1e-7
        maxed=tau<=1+1e-7
        if scale<1:extra=[split(cache,t,scale) for t in capacities]
        for f in labels:
            j=arms.index(f)
            cond={(b,m,e):(maxed if b else both)[m,slots(e),j] for b,m,e in product((0,1),repeat=3)}
            x=cond[0,0,0]
            B,M,E=cond[1,0,0],cond[0,1,0],cond[0,0,1]
            BM,BE,ME=cond[1,1,0],cond[1,0,1],cond[0,1,1]
            full=cond[1,1,1]
            for k,v in cond.items():
                for h,u in cond.items():
                    if all(i<=z for i,z in zip(k,h)):assert not any(v&~u),(scale,f,k,h)
            one=B|M|E
            two=BM|BE|ME
            rows.append([scale,f,len(x),*counts(x,B,M,E,BM,BE,ME,full,B&~M&~E,M&~B&~E,E&~B&~M,
                                                one&~x,two&~one,full&~two,~full)])
            for m,e in product((0,1),repeat=2):
                start,finish=cond[0,m,e],cond[1,m,e]
                summary.append([scale,f,m,e,len(x),*counts(start,finish,finish&~start)])
                if scale==1 or f not in ('C7','BHP'):continue
                pc,pcc=extra[m][e,:,('C7','BHP').index(f),:].T
                assert not any(start&~(pc&pcc)) and not any((pc|pcc)&~finish)
                separate.append([scale,f,m,e,len(x),*counts(start,pc,pcc,finish,pc&~pcc,pcc&~pc,pc&pcc&~start,finish&~(pc|pcc))])
        save('relief','scale fuel n start carboxylases carrier energy carboxylases_carrier carboxylases_energy carrier_energy full only_carboxylases only_carrier only_energy one_suffices needs_pair needs_three still_fails',rows)
        save('separate','scale fuel carrier energy n start pc_restored pcc_restored both_restored pc_only pcc_only either needs_both',separate)
        save('anchor','scale fuel carrier energy n start both_restored gain',summary)
        print(scale,round(time.monotonic()-clock),flush=True)
# Post hoc numerical and structural boundary check. 15% coincides exactly with
# sufficient steady PC production for a 0.4 withdrawal over four intervals.
def boundary(caps):
    rows=[]
    for tag in ['mpc_low','intact']:
        for target in [.10,.15,.20]:
            t=np.load(caps/f'both_{tag}_{target}_0.0.npy',allow_pickle=False)
            limit=2*(target+.05)/(4*CASES[tag].pc)
            for e in [0,1]:
                for f in labels:
                    z=t[slots(e),arms.index(f)]
                    for scale in sorted({round(t,6) for t in (limit-.0001,limit,limit+.0001,.12,.15,.28)}):
                        rows.append([tag,target,e,f,round(limit,6),round(scale,6),len(z),int(sum(z<=scale+1e-7))])
    save('boundary','carrier extra energy fuel PC_floor scale n meets',rows)
if __name__=='__main__':
    cache,caps=map(Path,sys.argv[1:]);cache.mkdir(exist_ok=True)
    clock=time.monotonic()
    report(cache,caps)
    boundary(caps)
