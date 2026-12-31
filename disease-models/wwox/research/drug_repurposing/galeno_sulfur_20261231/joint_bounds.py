"""Exploratory intersection bounds on published margins in Tran et al. Figs 5 and 6.
No patient/fetus linkage or random sampling. Python standard library only.
"""
import csv
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import sys

out = Path(sys.argv[1])
out.mkdir(exist_ok=True,parents=True)
n = 7
# No seizure, normal EEG at 72h, SSC returned at 72h, SSC not absent at 6h
arms = [(5,6,6,4),(1,4,4,1)]


def fisher(x,y):
    # Fixed margins, include all tables no more probable than the observed table.
    total=x+y
    freq={a:comb(n,a)*comb(n,total-a) for a in range(max(0,total-n),min(n,total)+1)}
    assert sum(freq.values())==comb(2*n,total)
    return Fraction(sum(ways for ways in freq.values() if ways<=freq[x]),sum(freq.values()))


def feasible(m):
    # Count tables over binary patterns, using seven exchangeable slots.
    # Work in aggregate counts and prune any impossible residual margins.
    patterns=list(product((0,1),repeat=len(m)))
    def search(i,left,remaining,intersection):
        if not left:
            yield intersection
            return
        if i==len(patterns):
            return
        pat=patterns[i]
        maxuse=min(v if flag else left-v for v,flag in zip(remaining,pat))
        for times in range(maxuse+1):
            rem=tuple(a-times*b for a,b in zip(remaining,pat))
            if any(a<0 or a>left-times for a in rem):
                continue
            if left>times and any(a==0 and b for a,b in zip(rem,patterns[i])) and i==len(patterns)-1:
                continue
            yield from search(i+1,left-times,rem,intersection+times*int(all(pat)))
    tables=list(search(0,n,m,0))
    observed=sorted(set(tables))
    assert observed==bounds(m)
    return observed,len(tables)


def bounds(m):
    return list(range(max(0,sum(m)-(len(m)-1)*n),min(m)+1))


def cases(a,b):
    for x,y in product(bounds(a),bounds(b)):
        yield x,y,x-y,fisher(x,y)


assert round(float(fisher(2,6)),3)==.103
assert round(float(fisher(6,4)),3)==.559
with (out/'bounds.tsv').open('w',newline='') as f, (out/'overlap.tsv').open('w',newline='') as g:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    h=csv.writer(g,delimiter='\t',lineterminator='\n')
    w.writerow('outcomes Cr_tables Sal_tables Cr_min Cr_max Sal_min Sal_max diff_min diff_max fisher_min fisher_max worst_one_adverse_recode'.split())
    h.writerow('outcomes Cr_possible Sal_possible difference_count fisher_two_sided'.split())
    for k in (2,3,4):
        a,b=[v[:k] for v in arms]
        aa,na=feasible(a)
        bb,nb=feasible(b)
        tests=list(cases(a,b))
        ds=[t[2] for t in tests]
        ps=[round(float(t[3]),6) for t in tests]
        stress=[]
        for i in range(k):
            for m,delta in [(a,-1),(b,1)]:
                alt=m[:i]+(m[i]+delta,)+m[i+1:]
                pairs=(alt,b) if delta<0 else (a,alt)
                stress.extend(t[2] for t in cases(*pairs))
        w.writerow([k,na,nb,min(aa),max(aa),min(bb),max(bb),min(ds),max(ds),min(ps),max(ps),min(stress)])
        for x,y,d,p in tests:
            h.writerow([k,x,y,d,round(float(p),6)])
