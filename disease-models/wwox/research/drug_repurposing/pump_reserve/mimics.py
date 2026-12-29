"""Negative controls at fixed supply. Reuse the same input labels as in dynamics."""
from resting import *
controls=['global90','global80','Na80','Na60','Na80_K']
def inputs(row,mode,case):
    p=row.copy()
    d=1.
    if case.startswith('global'):
        d=.9 if case=='global90' else .8
    else:
        p[21]*=.6 if case=='Na60' else .8
        if case=='Na80_K':
            a,b=[(1.40,2.),(.46,3.8)][mode]
            p[20]-=row[14]*a*(row[21]-p[21])/(3.*b)
    assert p[20]>0
    return p,d
def run(t,s):
    p=design(s,7)
    a=np.full((len(p),2,2,5,len(outputs)),np.nan)
    start=time.monotonic()
    path=t/f'mimic_{s}.npz'
    done=0
    if path.exists():
        prev=np.load(path)
        assert np.array_equal(prev['params'],p)
        a=prev['z'];done=int(prev['done'])
    for j in range(done,len(p)):
        for mode,deficit,k in itertools.product(range(2),range(2),range(5)):
            row,d=inputs(p[j],mode,controls[k])
            raw=simulate(row,2+deficit,0,mode,demand=d,common=True)
            if raw is not None:a[j,mode,deficit,k]=raw
        if (j+1)%16==0:
            tmp=path.with_suffix('.partial.npz')
            np.savez(tmp,z=a,params=p,done=j+1,cols=outputs,ids=controls)
            tmp.replace(path)
            print(s,j+1,round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':
    for s in range(8):run(Path(sys.argv[1]),s)
