"""Charge the skeleton cost of a substitute N outlet. Post hoc stress tests."""
from challenge import *
def solve(c,mode):
    cost,U,v,A,y,b,k=periods(c,'alanine',.15,.05,True,False)
    b[-4:-1]=[(0,0)]*3
    b[-1]=(8,8)
    A=np.pad(A,((0,0),(0,4)))
    U=np.pad(U,((0,0),(0,4)))
    cost=np.zeros(A.shape[1])
    m=list(atoms)+['rc','rm','qh','atp','na','nadph']
    for i in range(4):
        offset=i*len(k)
        row=np.zeros_like(cost)
        row[offset+k.index('glucose')]=6
        row[offset+k.index('entry')]=3
        U=np.vstack([U,row]);v=np.r_[v,6.]
        b[offset+k.index('gdh')]=(-.1 if mode=='partial' else 0,c.gdh)
        # Hypothetical matrix glutamate to 2-oxoglutarate conversion.
        # Exit of aspartate, or return of its skeleton through fumarate / malate.
        terms=dict(glu=-1,km=1)
        if mode=='export':terms.update(oaa=-1)
        else:terms.update(n=1,rm=1,atp=-1)
        for key,value in terms.items():A[i*len(m)+m.index(key),-4+i]=value
        b.append((0,{'export':1,'return':1,'partial':0,'limited_return':.1}[mode]))
    r=linprog(cost,U,v,A,y,b,method='highs-ds')
    if r.status==2:return False
    if not r.success:raise RuntimeError(r.message)
    assert np.max(abs(A@r.x-y))<1e-6 and np.max(U@r.x-v)<1e-6
    total=r.x[:4*len(k)].reshape(4,-1).sum(axis=0)
    assert abs(total[k.index('entry')]+total[k.index('gdh')]-.4-r.x[-4:].sum())<1e-6
    return True
if __name__=='__main__':
    with (P/'rival.tsv').open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow(['capacity','test','settings','pass'])
        for tag in ('mpc_off','mpc_low'):
            for mode in ('partial','export','return','limited_return'):
                n=sum(solve(replace(CASES[tag],**dict(zip(AXES,x))),mode) for x in GRID)
                w.writerow([tag,mode,len(GRID),n]);stream.flush()
