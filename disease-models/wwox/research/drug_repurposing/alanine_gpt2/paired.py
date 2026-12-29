"""Matched carbon and N input with or without GPT1. See design.md."""
from challenge import *
def matched(c,pyruvate,disable):
    cost,U,v,A,y,b,k=periods(c,'alanine',.15,.05,True,False)
    b[-4:-1]=[(0,0)]*3
    b[-1]=(8,8)
    for i in range(4):
        off=i*len(k);entry=off+k.index('entry')
        b[entry]=(.4,.4);b[off+k.index('glucose')]=(0,.8)
        if disable:b[off+k.index('gpt1')]=(0,0)
        if pyruvate:
            for g,h in [('ala',0),('p',1),('n',1)]:
                A[i*(len(y)//4)+list(atoms).index(g),entry]=h
    r=linprog(0*cost,U,v,A,y,b,method='highs-ds')
    if r.status==2:return False
    if not r.success:raise RuntimeError(r.message)
    assert np.max(abs(A@r.x-y))<1e-6 and np.max(U@r.x-v)<1e-6
    m=dict(zip(k,r.x[:4*len(k)].reshape(4,-1).sum(axis=0)))
    assert abs(m['ammonia']-1.6)<1e-6
    return True
if __name__=='__main__':
    with (P/'paired.tsv').open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow('capacity no_gpt1 n alanine_only both pyruvate_only neither'.split())
        for tag in ('mpc_low','mpc_off','intact'):
            cs=[replace(CASES[tag],**dict(zip(AXES,x))) for x in GRID]
            for d in (False,True):
                a,z=[np.array([matched(c,control,d) for c in cs]) for control in [False,True]]
                w.writerow([tag,int(d),len(cs),sum(a&~z),sum(a&z),sum(~a&z),sum(~a&~z)]);stream.flush()
