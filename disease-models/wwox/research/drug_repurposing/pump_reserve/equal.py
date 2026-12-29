"""Equal relative changes. No conversion to exposure or actual creatine content."""
from resting import *
factors=[1.5,1.2,2.]
def run(t,s):
    p=design(s,6)
    out=np.full((64,2,3,4,len(outputs)),np.nan)
    path=t/f'equal_{s}.npz'
    done=0
    if path.exists():
        v=np.load(path)
        assert np.array_equal(p,v['p'])
        done=int(v['done']);out=v['z']
    start=time.monotonic()
    dyn=np.load(t/f'dyn0_{s}.npz');rest=np.load(t/f'rest_{s}.npz')
    for d in (dyn,rest):assert np.array_equal(d['params'][:64],p)
    for j in range(done,64):
        out[j,0,:,0]=dyn['z'][j,0,2,0]
        out[j,1,:,0]=rest['z'][j,0,1,0,:len(outputs)]
        for bg,k,arm in itertools.product(range(2),range(3),range(1,4)):
            row=p[j].copy()
            row[18:20]=factors[k]
            answer=simulate(row,2+bg,arm,0,common=True)
            if answer is not None:out[j,bg,k,arm]=answer
        if (j+1)%8==0:
            tmp=path.with_suffix('.partial.npz')
            np.savez(tmp,z=out,p=p,done=j+1)
            tmp.replace(path)
            print(s,j+1,round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':
    for s in range(8):run(Path(sys.argv[1]),s)
