"""Linear identifiability under perfect tiling only. No abundance fitting."""
from tools_vt import *
import numpy as np
from fractions import Fraction
from math import lcm

def nullspace(x):
    a=[[Fraction(int(b)) for b in v] for v in x]
    n,m=x.shape
    piv=[]
    row=0
    for j in range(m):
        k=next((k for k in range(row,n) if a[k][j]),None)
        if k is None:continue
        piv.append(j)
        a[row],a[k]=a[k],a[row]
        a[row]=[v/a[row][j] for v in a[row]]
        for k in range(n):
            if k!=row and a[k][j]:
                a[k]=[u-a[k][j]*v for u,v in zip(a[k],a[row])]
        row+=1
    for j in range(m):
        if j in piv:continue
        v=[Fraction(0)]*m
        v[j]=Fraction(1)
        for k,c in enumerate(piv):v[c]=-a[k][j]
        d=lcm(*(x.denominator for x in v))
        z=np.array([int(x*d) for x in v],dtype=object)
        assert not any(x.astype(object)@z)
        yield z

def design(g,ts,inv,junctions,style,col='forward'):
    # perfect unique windows in one orientation, counts = two orientations for five, reads.
    keys=sorted({f for t,f in junctions if t in ts})
    if style=='fork':
        keys=[j for j in keys if sum(j.split(':')[2]==f.split(':')[2] for f in keys)>1]
    if style=='gene_and_edges':keys=[g]+keys
    def val(t,j):
        if j==g:return int(inv[t][col])
        return int(junctions[t,j][col]) if (t,j) in junctions else 0
    a=np.array([[val(t,j) for t in ts] for j in keys],dtype=int).reshape(-1,len(ts))
    return keys,a

def run():
    inv={r['transcript']:r for r in tsv('tile_genes.tsv')}
    js={(r['transcript'],r['feature']):r for r in tsv('tile_junctions.tsv')}
    summary=[];witness=[];dual=[]
    for g,lengths in [('SLC25A39',[359,351,336]),('GPX1',[203]),('PRDX2',[198]),('GSS',[474]),('WWOX',[414])]:
        for keep in ['all','complete']:
            ts=sorted(t for t,x in inv.items() if x['gene']==g and (keep=='all' or x['aa']!='NA'))
            for style in ['fork','edges','gene_and_edges']:
                keys,a=design(g,ts,inv,js,style)
                holes=list(nullspace(a))
                for n in lengths:
                    target=np.array([int(inv[t]['aa']==str(n)) for t in ts])
                    if not any(target):continue
                    ident=not any(target@z for z in holes)
                    h=[g,n,keep,style]
                    # Minimum Euclidean norm contrast over edge counts, in units of 71 placements.
                    c=np.linalg.lstsq(a.T/71,target,rcond=None)[0]
                    miss=abs(a.T@c/71-target)
                    if ident:
                        assert miss.max()<1e-6
                        for j,b in zip(keys,c):
                            if abs(b)>1e-8:dual.append([*h,j,b])
                    else:
                        z=min((z for z in holes if target@z),key=lambda z:sum(abs(z)))
                        if target@z<0:z=-z
                        assert min(z)<=0
                        for t,v in zip(ts,z):
                            if v:witness.append([*h,t,inv[t]['aa'],int(v)])
                    summary.append([*h,len(ts),len(keys),len(ts)-len(holes),sum(target),int(ident),
                      max(miss) if not ident else 0,sum(abs(c)) if ident else None])
    write('linear_support','gene aa annotation design paths reporters rank selected identifiable max_projection_miss unit_error_L1',summary)
    write('null_witness','gene aa annotation design transcript path_aa signed_units',witness)
    write('dual_weights','gene aa annotation design feature weight',dual)
if __name__=='__main__':run()
