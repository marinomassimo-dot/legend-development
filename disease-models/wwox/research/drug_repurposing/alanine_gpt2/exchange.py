"""Can the same entry, work floor and net recovery coexist with transient release?
This is a non-identifiability test. No extracellular concentration or spike model.
"""
from challenge import *
def fixed(c,release,entry,build=False):
    cost,U,v,A,y,b,k=periods(c,'alanine',.15,.05,True,False)
    b[-4:-1]=[(0,0)]*3
    b[-1]=(8,8)
    for i in range(4):
        off=i*len(k)
        if i%2==0:
            y[i*(len(y)//4)+list(atoms).index('glu')]+=release
        else:b[off+k.index('capture')]=(.25+release,.25+release)
        b[off+k.index('entry')]=(entry,entry)
        b[off+k.index('glucose')]=(0,1-.5*entry)
    if build:return U,v,A,y,b,k
    r=linprog(0*cost,U,v,A,y,b,method='highs-ds')
    if r.status==2:return False
    if not r.success:raise RuntimeError(r.message)
    assert np.max(abs(A@r.x-y))<1e-6 and np.max(U@r.x-v)<1e-6
    m=dict(zip(k,r.x[:4*len(k)].reshape(4,-1).sum(axis=0)))
    assert abs(m['entry']+m['gdh']-.4)<1e-6 and abs(m['entry']-4*entry)<1e-6
    return True
if __name__=='__main__':
    with (P/'exchange.tsv').open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow('capacity entry release n closed_only both transient_only neither'.split())
        for tag in ('mpc_low','mpc_off'):
            for entry in [.4,.2]:
                cs=[replace(CASES[tag],**dict(zip(AXES,x))) for x in GRID]
                a=np.array([fixed(c,0,entry) for c in cs])
                for release in [.1,.25]:
                    z=np.array([fixed(c,release,entry) for c in cs])
                    w.writerow([tag,entry,release,len(cs),sum(a&~z),sum(a&z),sum(~a&z),sum(~a&~z)])
                    stream.flush()
