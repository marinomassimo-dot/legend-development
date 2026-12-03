import csv, sys
from collections import Counter, defaultdict
from math import comb
rows=list(csv.DictReader(open(sys.argv[1]),delimiter='\t'))
def bcdf(k,n,p): return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k+1))
def bis(f):
    a,b=0.0,1.0
    for _ in range(200):
        m=(a+b)/2
        if f(m): b=m
        else: a=m
    return (a+b)/2
def cp(k,n):
    if n==0: return 'n/a'
    # lower: P(X>=k | p)=0.025 ; upper: P(X<=k | p)=0.025
    lo=0.0 if k==0 else bis(lambda p: 1-bcdf(k-1,n,p)>=0.025)
    hi=1.0 if k==n else bis(lambda p: bcdf(k,n,p)<=0.025)
    return f"{k}/{n} = {k/n:.3f} [{lo:.3f}, {hi:.3f}]"
def shares(cells,label):
    c=Counter(r['outcome'] for r in cells)
    n=len(cells); d=n-c['altered-other']
    print(f"- {label}: cells={n}; deficit={c['deficit']}, none={c['none']}, opposite={c['opposite']}, mixed={c['mixed']}, altered-other={c['altered-other']}")
    print(f"  - direction denominator={d}")
    print(f"  - direction lower: {cp(c['deficit'],d)}")
    print(f"  - direction upper: {cp(c['deficit']+c['mixed'],d)}")
    print(f"  - any-difference: {cp(c['deficit']+c['opposite']+c['altered-other'],n)}")
prim=[r for r in rows if r['counted']=='Y']
lt=[r for r in rows if r['counted'] in ('Y','L')]
print("## 1 Totals")
print("rows",len(rows),"counted",dict(Counter(r['counted'] for r in rows)),"primary cells",len(prim),"primary papers",len({r['paper'] for r in prim}))
print("species primary",dict(Counter(r['species'] for r in prim)),"all rows",dict(Counter(r['species'] for r in rows)))
print("tier L added cells",len(lt),"papers",len({r['paper'] for r in lt}))
print("## 2 Primary shares")
shares(prim,"all")
for col,vals in [('class',['neuronal','interneuron','oligo','astro','metabolic','signalling']),('stratum',['N','G']),('depth',['abstract','body']),('autonomy',['A','X','U']),('tier',['P1','P2'])]:
    for v in vals: shares([r for r in prim if r[col]==v],f"{col}={v}")
print("## 3 PUP")
shares([r for r in prim if r['pup']=='PUP-int'],"PUP-int primary")
shares([r for r in lt if r['pup']=='PUP-int'],"PUP-int primary+L")
for p in ['PUP-oligo','PUP-sig','PUP-sterol']: print(p,len([r for r in prim if r['pup']==p]))
print("## 4")
shares(lt,"primary+L")
shares([r for r in prim if r['flagged']!='Y'],"primary unflagged")
shares([r for r in prim if r['tier']=='P1'],"primary P1")
shares([r for r in rows if r['counted']=='L'],"tier L alone")
print("## 5 paper-level")
g=defaultdict(list)
for r in prim: g[(r['paper'],r['class'])].append(r['outcome'])
pl=[]
for k,v in g.items():
    c=Counter(v).most_common()
    m='mixed' if len(c)>1 and c[0][1]==c[1][1] else c[0][0]
    pl.append({'outcome':m}); print(k,v,'->',m)
shares(pl,"paper-class")
print("## 6")
print("unit",sum(r['unit_stated']=='Y' for r in prim),"blind",sum(r['blind_stated']=='Y' for r in prim),"both",sum(r['unit_stated']=='Y' and r['blind_stated']=='Y' for r in prim),"P2",sum(r['tier']=='P2' for r in prim))
gs=sorted(float(r['gap_days']) for r in prim if r['gap_days']!='-'); print(gs,sum(x<=3 for x in gs))
print("## 7")
ss=[(q-0.015)/0.485 for q in (0.30,0.35,0.25,0.25)]; print(ss)
p=1-(0.7*0.65*0.75*0.75); print(p,0.5/p)
