"""Public P47T prefixes. Run region298.py OUT CTX_FIRST CYCLE [CTX_SECOND].
Technical blocks are added only after a common mapping and sample order are checked.
"""
import numpy as np
from pathlib import Path
import csv,sys
from block294 import compute,labels,dump

def fetch(out,n):
    with (out/('tags'+n+'.tsv')).open()as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    return {r['sample'].split('_',1)[1]:r for r in rows}

def combine(a,b):
    assert set(a)==set(b)
    for k in a:
        x=a[k];y=b[k]
        assert x['experiment']==y['experiment']and x['sample']==y['sample'] and x['run']!=y['run']
        assert list(x)==list(y)
    return {k:{**x,**{j:int(x[j])+int(b[k][j])for j in list(x)[5:]}} for k,x in a.items()}

def estimate(z,mut,male,w,q):
    effect=w@z
    omit=[]
    for keep in ~np.eye(len(z),dtype=bool):
        if all((t&keep).any() for t in (male&mut,male&~mut,~male&mut,~male&~mut)):
            u=[]
            for sex in (male,~male):
                u.append(z[keep&sex&mut].mean()-z[keep&sex&~mut].mean())
            omit.append(np.mean(u))
    return effect[q],sum(abs(effect)>=abs(effect[q])-1e-10),min(omit),max(omit)

def vectors(c,k):
    rs=[c[j]for j in k]
    for gene,side,inc,other in compute(rs):
        yield (gene,side,'inc'),inc
        yield (gene,side,'other'),other
        if min(inc+other)>0:yield (gene,side,'fraction'),inc/(inc+other)
    for g in ('Sv2a','Wwox','Syt1','Syt2','Fgf14_shared'):
        n=np.array([float(i[g])for i in rs])
        yield (g,'total','tag'),n

def main(out,first,cycle,second=None):
    a=fetch(out,'294');b=fetch(out,first)
    arms=[('one',a,b)]
    if second:
        c=fetch(out,'295');d=fetch(out,second)
        arms.extend([('two',c,d),('sum',combine(a,c),combine(b,d))])
    ret=[]
    for label,cb,ctx in arms:
        k=sorted(cb)
        assert len(ctx)==10 and len(k)==7 and set(k)<=set(ctx)
        m,r,w,q=labels(k)
        left,right=[dict(vectors(v,k))for v in (cb,ctx)]
        for col in sorted(set(left)|set(right)):
            if col not in left or col not in right:
                ret.append([label,*col,*(['NA']*11)])
                continue
            x,y=left[col],right[col]
            mut=(w[q]>0)
            assert np.array_equal(m,mut)
            values=[]
            for v in x,y:
                values.extend([-w[q][~m]@v[~m],w[q][m]@v[m],w[q]@v])
            ret.append([label,*col,*values,*estimate(y-x,m,r,w,q),len(w)])
    dump(out/('region'+cycle+'.tsv'),'block gene side metric cb_c cb_m cb_delta ctx_c ctx_m ctx_delta difference extreme low high allocations',ret)
if __name__=='__main__':main(Path(sys.argv[1]),*sys.argv[2:])
