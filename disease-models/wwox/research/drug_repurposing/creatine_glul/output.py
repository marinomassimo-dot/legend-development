"""Find max additional on-time glutamine per active interval given identical work and capture."""
from buffer import *

def output(args,generic=1,extra=0,worklevel=8,ceiling=4):
    obj,U,v,A,y,orig,k=args
    b=orig.copy()+[(0,extra),(0,0)]*2
    # Hold the same active work floor and re-use optimization column for
    # identical extra glutamine delivered in both active periods.
    A=A.copy()
    p=len(y)//4
    for i in [0,2]:
        b[-17+3*i+1]=(0,generic)
        b[len(k)*i+k.index('work')]=(worklevel,None)
        b[len(k)*i+k.index('export')]=(1,1)
        A[i*p:(i+1)*p,-5]=A[i*p:(i+1)*p,len(k)*i+k.index('export')]
    b[-5]=(0,ceiling-1)
    r=linprog(obj,U[:4],v[:4],A,y,b,method='highs-ds')
    if r.status==2:return -1.
    if not r.success:raise RuntimeError(r.message)
    assert np.max(abs(A@r.x-y))<1e-6 and np.max(U[:4]@r.x-v[:4])<1e-6
    m=dict(zip(k,r.x[:4*len(k)].reshape(4,-1).sum(axis=0)))
    assert abs(m['pc']-m['malic']-.1+2*r.fun)<1e-6
    return -r.fun
if __name__=='__main__':
    tag=sys.argv[1]
    with (P/('output_'+tag+'.tsv')).open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow('row baseline half one two no_generic small_generic high0 high1'.split())
        for i,x in enumerate(GRID[::2]):
            c=replace(CASES[tag],**dict(zip(AXES,x)))
            args=setup(c)
            w.writerow([i,*[round(output(args,*r),7) for r in [(1,0),(1,.5),(1,1),(1,2),(0,0),(.5,0),(1,0,9),(1,1,9)]]])
