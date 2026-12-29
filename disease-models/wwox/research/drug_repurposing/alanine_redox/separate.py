"""Diagnostic counterfactuals at a fixed oxidation limit. Same added resource per interval."""
from reserve import *
def rescue(c,mode,cap=.1):
    cost,U,v,A,y,b,k=solve(c,'fix',raw=True)
    b[-1]=(0,2.2)
    A=np.pad(A,((0,0),(0,4)))
    U=np.pad(U,((0,0),(0,4)))
    p=len(y)//4
    for i in range(4):
        # Limit only respiratory NADH throughput. Separate an extra ATP credit
        # and an abstract electron sink that generates no ATP. Match both to
        # the yield of the same extra respiratory capacity.
        b.append((0,cap))
        if mode in ('sink','coupled'):
            A[p*i+len(atoms)+1,-4+i]=-1
            if mode=='coupled':U[i,-4+i]=1
        if mode in ('atp','coupled'):
            A[p*i+len(atoms)+3,-4+i]=2.5*c.coupling
    r=linprog(np.zeros(len(b)),U,v,A,y,b,method='highs-ds')
    if r.status==2:return False
    if not r.success:raise RuntimeError(r.message)
    assert np.max(abs(A@r.x-y))<1e-6 and np.max(U@r.x-v)<1e-6
    return True
if __name__=='__main__':
    d=np.genfromtxt(P/'peaks.tsv',names=True,delimiter='\t')
    assert not (d['fix']<=2.2).any()
    with (P/'separate.tsv').open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow('row pyruvate_ok cap sink atp coupled'.split())
        for i,x in enumerate(GRID):
            c=replace(CASES['mpc_low'],**dict(zip(AXES,x)))
            for cap in (.05,.1,.3):
                # Coupled counterfactual is exactly the peak threshold relaxed by cap.
                coupled=d['fix'][i]<=2.2+cap+1e-6
                if i%61==0:assert rescue(c,'coupled',cap)==coupled
                w.writerow([i,int(d['fix_pyr'][i]<=2.2+1e-6),cap,int(rescue(c,'sink',cap)),int(rescue(c,'atp',cap)),int(coupled)])
