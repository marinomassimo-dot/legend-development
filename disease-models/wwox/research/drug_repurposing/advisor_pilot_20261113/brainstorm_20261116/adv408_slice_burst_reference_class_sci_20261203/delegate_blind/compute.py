import sys, csv
from math import comb
from collections import Counter, defaultdict
P = sys.argv[1]
rows = list(csv.DictReader(open(P), delimiter='\t'))
def cdf(k,n,p): return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k+1))
def bis(f,lo=0.0,hi=1.0):
    for _ in range(200):
        m=(lo+hi)/2
        if f(m): lo=m
        else: hi=m
    return (lo+hi)/2
def cp(k,n):
    lo = 0.0 if k==0 else bis(lambda p: (1-cdf(k-1,n,p))<0.025)   # P(X>=k)<0.025 -> raise p
    hi = 1.0 if k==n else bis(lambda p: cdf(k,n,p)>0.025)          # P(X<=k)>0.025 -> raise p
    return lo,hi
def fmt(k,n):
    if n==0: return "n/a"
    lo,hi=cp(k,n); return f"{k}/{n} = {k/n:.3f} [{lo:.3f}, {hi:.3f}]"
def line(label, outs):
    c=Counter(outs); n=len(outs)
    m1=c['abolished']+c['reduced']; m2=c['abolished']
    return f"| {label} | {n} | {c['abolished']} | {c['reduced']} | {c['unchanged']} | {c['increased']} | {fmt(m1,n)} | {fmt(m2,n)} |"
HDR="| cell | n | abolished | reduced | unchanged | increased | M1 red-or-abol | M2 abol only |\n|---|---|---|---|---|---|---|---|"
def sel(rs, block=None, strata=None, tier=None, depth=None, counted=("Y",)):
    return [r for r in rs if r['counted'] in counted and (block is None or r['block']==block)
            and (strata is None or r['stratum'] in strata) and (tier is None or r['tier']==tier)
            and (depth is None or r['depth']==depth)]
STR=[("A",("A-LowMg","A-other")),("A-LowMg",("A-LowMg",)),("A-other",("A-other",)),("O",("O",)),("G",("G",))]
o=[]
keys=Counter((r['pmid'],r['stratum'],r['block']) for r in rows)
dups=[k for k,v in keys.items() if v>1]
o.append(f"Uniqueness (pmid, stratum, block): rows={len(rows)}, duplicates={dups if dups else 'none'}\n")
o.append("Counted tally: "+str(dict(Counter(r['counted'] for r in rows)))+"\n")
o.append("## Table 1 (counted = Y)\n")
for b in ("AMPAR","NMDAR","BOTH"):
    o.append(f"### {b}\n"+HDR)
    for nm,s in STR: o.append(line(nm,[r['outcome'] for r in sel(rows,b,s)]))
    o.append("")
o.append("## Table 2 (tier T1, counted = Y)\n")
for b in ("AMPAR","NMDAR","BOTH"):
    o.append(f"### {b}\n"+HDR)
    for nm,s in (STR[0],STR[3]): o.append(line(nm,[r['outcome'] for r in sel(rows,b,s,tier="T1")]))
    o.append("")
o.append("## Table 3 (stratum A, depth split, counted = Y)\n")
for b in ("AMPAR","NMDAR"):
    o.append(f"### {b}\n"+HDR)
    for d in ("abstract","body"): o.append(line(d,[r['outcome'] for r in sel(rows,b,STR[0][1],depth=d)]))
    o.append("")
o.append("## Table 4 (F1 AMPAR collapse, stratum A)\n")
A=sel(rows,"AMPAR",STR[0][1])
f1=[r for r in sel(rows,"AMPAR") if r['family']=="F1"]
o.append(f"F1 AMPAR counted rows: {[r['row'] for r in f1]}, strata {sorted(set(r['stratum'] for r in f1))}, outcomes {dict(Counter(r['outcome'] for r in f1))}")
def modal(outs):
    c=Counter(outs); m=max(c.values()); t=sorted(k for k,v in c.items() if v==m)
    return 'reduced' if len(t)>1 and 'reduced' in t else t[0]
fo=modal([r['outcome'] for r in f1])
col=[r['outcome'] for r in A if r['family']!="F1"]+[fo]
o.append(f"Collapsed outcome: {fo}\n\n"+HDR)
o.append(line("A before",[r['outcome'] for r in A])); o.append(line("A after collapse",col)); o.append("")
o.append("## Table 5 (paper level, one per (pmid, block), counted = Y, strata ignored)\n")
g=defaultdict(list)
for r in sel(rows): g[(r['pmid'],r['block'])].append(r['outcome'])
mixed=[(k,v) for k,v in g.items() if len(set(v))>1]
o.append(f"Papers with several outcomes for one block: {mixed if mixed else 'none'}\n\n"+HDR)
for b in ("AMPAR","NMDAR","BOTH"): o.append(line(b,[modal(v) for k,v in g.items() if k[1]==b]))
o.append("")
o.append("## Table 6 (sensitivity: counted Y + S)\n\n"+HDR)
for b in ("AMPAR","NMDAR"): o.append(line(b,[r['outcome'] for r in sel(rows,b,counted=("Y","S"))]))
o.append("")
o.append("## Table 7 (AMPAR shrunk prior, M1, prior (0.6,0.3,0.1) over (red-or-abol, persistence, rise))\n")
o.append("| cell | n | counts (red-or-abol, persist, rise) | n0 | posterior mean |\n|---|---|---|---|---|")
for nm,s in STR[:4]:
    outs=[r['outcome'] for r in sel(rows,"AMPAR",s)]; n=len(outs); c=Counter(outs)
    v=(c['abolished']+c['reduced'],c['unchanged'],c['increased'])
    if n<5: o.append(f"| {nm} | {n} | {v} | - | not informative |"); continue
    for n0 in (5,10):
        pm=[(n0*p+x)/(n0+n) for p,x in zip((0.6,0.3,0.1),v)]
        o.append(f"| {nm} | {n} | {v} | {n0} | ({pm[0]:.3f}, {pm[1]:.3f}, {pm[2]:.3f}) |")
print("\n".join(o))
