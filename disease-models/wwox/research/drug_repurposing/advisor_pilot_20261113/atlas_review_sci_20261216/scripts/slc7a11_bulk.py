# Item 3, bulk legs. Frozen rule: PREDICTION_RULE.md Addendum 2. Usage: slc7a11_bulk.py <GSE112627 counts.gz> <GSE158681 tpm.gz> <GSE158682 tpm.gz> <winkel script for t machinery>
import gzip, sys, math, random, statistics as st
from statistics import mean, variance
from math import sqrt
exec(open(sys.argv[4]).read().split("SM, ANN")[0])   # pval() Welch
random.seed(20261217)
def load(path):
    rows=[l.rstrip("\n").split("\t") for l in gzip.open(path,"rt") if l.strip()]
    return rows[0],rows[1:]
def contrast_report(name, data, ko_idx, wt_idx, gene="Slc7a11", transform=lambda v: math.log2(float(v)+1)):
    vals={}
    for r in data:
        try: x=[transform(r[i+1]) for i in ko_idx]; y=[transform(r[i+1]) for i in wt_idx]
        except ValueError: continue
        vals[r[0]]=(x,y)
    D={g:(mean(x)-mean(y)) for g,(x,y) in vals.items()}
    mm={g:(mean(x)+mean(y))/2 for g,(x,y) in vals.items()}
    if gene not in vals: print(name,gene,"ABSENT"); return
    x,y=vals[gene]; d=D[gene]; p=pval(x,y) if len(x)>1 and len(y)>1 else float("nan")
    # decile-matched percentile (rank-based, O(N log N))
    order=sorted(vals,key=lambda g:mm[g]); N=len(order)
    decile={g:min(9,int(10*i/N)) for i,g in enumerate(order)}
    dec=decile[gene]; same=[g for g in vals if decile[g]==dec]
    pct=sum(1 for g in same if D[g]<=d)/len(same)
    print(f"{name:34s} {gene}: KO {['%.2f'%v for v in x]} WT {['%.2f'%v for v in y]}  D={d:+.3f} log2  Welch p={p:.3f}  decile-matched percentile={pct:.3f} (n genes in decile {len(same)}, mean expr decile {dec})")
    return d,p
# --- GSE112627
hdr,data=load(sys.argv[1])
lab=[h.split(": ",1)[1] for h in hdr[1:]] if ": " in hdr[1] else hdr[1:]
print("GSE112627 columns:",len(lab)); 
idx={}
for i,l in enumerate(lab): idx.setdefault(l,[]).append(i)
print({k:len(v) for k,v in idx.items()})
print("-- GSE112627 (bulk hippocampus, Scn1a+/-); P24 129 columns EXCLUDED by rule")
contrast_report("P14 F1 KO v WT (pre-onset)",data,idx["P14_F1_KO"],idx["P14_F1_WT"])
contrast_report("P24 F1 all KO v WT",data,idx["P24_F1_KO_Sz"]+idx["P24_F1_KO"],idx["P24_F1_WT"])
contrast_report("P24 F1 KO_Sz v WT (seizures)",data,idx["P24_F1_KO_Sz"],idx["P24_F1_WT"])
contrast_report("P24 F1 KO no-seizure v WT",data,idx["P24_F1_KO"],idx["P24_F1_WT"])
contrast_report("P24 F1 KO_Sz v KO no-seizure",data,idx["P24_F1_KO_Sz"],idx["P24_F1_KO"])
for g in("Slc1a2","Slc1a1","Gfap","Aif1"):
    contrast_report("P24 F1 KO_Sz v WT",data,idx["P24_F1_KO_Sz"],idx["P24_F1_WT"],gene=g)
print("-- context: 129 P14 (descriptive, not P24 129)")
contrast_report("P14 129 KO v WT",data,idx["P14_129_KO"],idx["P14_129_WT"])

print("-- Wwox bulk legs (local GEO files; same function; log2(TPM+1), D = KO - control)")
def cols(h,prefixes):
    return [i-1 for i,c in enumerate(h) if any(c.startswith(pf) for pf in prefixes) and i>=3]
for path,name,pairs in ((sys.argv[2],"GSE158681 hippocampus P17",[("S_KO","S_Ctrl","neuronal deletion S"),("N_KO","N_Ctrl","N contrast"),("KO_","WT_","germline-type WT/KO (if present)")]),
                        (sys.argv[3],"GSE158682 cortex P17",[("CRTX_S_KO","CRTX_S_Ctrl","neuronal deletion S")])):
    if path=="x": continue
    h,d=load(path); print(name,"columns:",h[3:])
    for ko,ct,lab in pairs:
        ki=[i-1 for i,c in enumerate(h) if c.startswith(ko) and i>=3]; ci=[i-1 for i,c in enumerate(h) if c.startswith(ct) and i>=3]
        if not ki or not ci: print("  ",lab,"not found"); continue
        contrast_report(f"{name} {lab} ({len(ki)} v {len(ci)})",d,ki,ci)
        for g in("Slc1a2","Slc1a1","Gfap","Aif1"): contrast_report(f"   same, gene {g}",d,ki,ci,gene=g)
