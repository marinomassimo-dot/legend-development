# Item 1 executable check: GSE71695 (Winkel 2015 array deposit). Rule frozen in PREDICTION_RULE.md addendum before values were opened.
import gzip, sys, math, csv
from statistics import mean, variance
from math import sqrt
def _betacf(a,b,x):
    qab=a+b; qap=a+1; qam=a-1; c=1.0; d=1-qab*x/qap
    d=1/d if abs(d)>1e-300 else 1e300; h=d
    for m in range(1,300):
        m2=2*m; aa=m*(b-m)*x/((qam+m2)*(a+m2)); d=1+aa*d; d=1/d if abs(d)>1e-300 else 1e300
        c=1+aa/c; c=c if abs(c)>1e-300 else 1e-300; h*=d*c
        aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2)); d=1+aa*d; d=1/d if abs(d)>1e-300 else 1e300
        c=1+aa/c; c=c if abs(c)>1e-300 else 1e-300; de=d*c; h*=de
        if abs(de-1)<3e-12: break
    return h
def _ibeta(a,b,x):
    if x<=0: return 0.0
    if x>=1: return 1.0
    bt=math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log(1-x))
    return bt*_betacf(a,b,x)/a if x<(a+1)/(a+b+2) else 1-bt*_betacf(b,a,1-x)/b
def t_two_sided(t,df):
    return _ibeta(df/2,0.5,df/(df+t*t))
def pval(a,b):
    va,vb=variance(a)/len(a),variance(b)/len(b); se=sqrt(va+vb)
    if se==0: return 1.0
    t=(mean(a)-mean(b))/se; df=(va+vb)**2/(va**2/(len(a)-1)+vb**2/(len(b)-1))
    return t_two_sided(t,df)
SM, ANN, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
titles=None; rows={}
with gzip.open(SM,"rt") as f:
    inmat=False
    for line in f:
        if line.startswith("!Sample_title"): titles=[t.strip('"') for t in line.rstrip("\n").split("\t")[1:]]
        elif line.startswith("!series_matrix_table_begin"): inmat=True; hdr=None
        elif line.startswith("!series_matrix_table_end"): inmat=False
        elif inmat:
            p=line.rstrip("\n").split("\t")
            if hdr is None: hdr=p; continue
            rows[p[0].strip('"')]=[float(x) for x in p[1:]]
grp={}
for i,t in enumerate(titles):
    g=t.rsplit("_Replicate",1)[0]; grp.setdefault(g,[]).append(i)
print("groups",{k:len(v) for k,v in grp.items()})
sym={}
with gzip.open(ANN,"rt",errors="replace") as f:
    on=False; first=True
    for line in f:
        if line.startswith("!platform_table_begin"): on=True; continue
        if line.startswith("!platform_table_end"): break
        if on:
            p=line.rstrip("\n").split("\t")
            if first: first=False; continue
            sym[p[0]]=p[2]
def contrast(a,b):
    out={}
    for pid,v in rows.items():
        x=[v[i] for i in grp[a]]; y=[v[i] for i in grp[b]]
        out[pid]=(mean(x)-mean(y), pval(x,y))
    return out
WT=contrast("BMDM_Nrf2+/+_RA839","BMDM_Nrf2+/+_DMSO")
KO=contrast("BMDM_Nrf2-/-_RA839","BMDM_Nrf2-/-_DMSO")
GT=contrast("BMDM_Nrf2-/-_DMSO","BMDM_Nrf2+/+_DMSO")
def sig(d,fc=1.0,p=0.01): return {k for k,(l,pp) in d.items() if abs(l)>fc and pp<p}
sw,sk=sig(WT),sig(KO)
print("P-a WT probe sets |log2FC|>1,p<0.01:",len(sw),"genes",len({sym.get(k) for k in sw}))
print("P-b KO probe sets:",len(sk),"genes",len({sym.get(k) for k in sk}))
for k in sorted(sk): print("  KO",k,sym.get(k),"log2FC %.2f p %.4f"%KO[k],"| WT log2FC %.2f p %.4f"%WT[k])
zp=[k for k in rows if sym.get(k) in("Zfp192","Pank1")]
for k in zp: print("  probe",k,sym.get(k),"KO %.2f p %.4g"%KO[k],"WT %.2f p %.4g"%WT[k])
print("P-c overlap WT∩KO probe sets:",len(sw&sk), sorted((k,sym.get(k)) for k in sw&sk))
# sensitivity thresholds
for fc,p in((1.0,0.05),(1.0,0.001),(0.585,0.01)):
    a,b=sig(WT,fc,p),sig(KO,fc,p); print(f"sens fc>{fc} p<{p}: WT {len(a)} KO {len(b)} overlap {len(a&b)}")
# P-d residual
res=[k for k in sw if k not in sk and (WT[k][0]*KO[k][0]>0) and abs(KO[k][0])>0.585]
print("P-d residual (same sign, |log2FC|>0.585 in KO, not significant) among WT-passing:",len(res),"of",len(sw),"=%.1f%%"%(100*len(res)/max(1,len(sw))))
# per-probe ratio KO/WT effect among WT sig
import statistics
rat=[KO[k][0]/WT[k][0] for k in sw if WT[k][0]!=0]
print("median KO/WT log2FC ratio among WT-passing:",round(statistics.median(rat),3))
# interaction test: (KO RA - KO DMSO) - (WT RA - WT DMSO), Welch-like via per-group variance
def inter(k):
    v=rows[k]; g=lambda n:[v[i] for i in grp[n]]
    a,b,c,d=g("BMDM_Nrf2+/+_RA839"),g("BMDM_Nrf2+/+_DMSO"),g("BMDM_Nrf2-/-_RA839"),g("BMDM_Nrf2-/-_DMSO")
    est=(mean(a)-mean(b))-(mean(c)-mean(d))
    se=sqrt(sum(variance(x)/len(x) for x in(a,b,c,d)))
    df=12
    return est,t_two_sided(est/se,df)
it=[(k,)+inter(k) for k in sw]
print("interaction p<0.01 among WT-passing:",sum(1 for _,e,p in it if p<0.01),"of",len(sw),"; p<0.05:",sum(1 for _,e,p in it if p<0.05))
# P-e KO adequacy in DMSO arms
print("P-e KO vs WT DMSO, selected genes (probe: log2FC KO-WT, p):")
for g in("Nfe2l2","Nqo1","Gclm","Gclc","Hmox1","Txnrd1","Srxn1","Keap1","Ngo1"):
    for k in rows:
        if sym.get(k)==g: print("  ",g,k,"%.2f p %.4g"%GT[k])
print("number of probe sets KO vs WT DMSO |log2FC|>1 p<0.01:",len(sig(GT)))
with open(OUT,"w") as fo:
    w=csv.writer(fo,delimiter="\t"); w.writerow(["probe","gene","WT_log2FC","WT_p","KO_log2FC","KO_p","WT_pass","KO_pass"])
    for k in sorted(sw|sk): w.writerow([k,sym.get(k),"%.3f"%WT[k][0],"%.4g"%WT[k][1],"%.3f"%KO[k][0],"%.4g"%KO[k][1],int(k in sw),int(k in sk)])
