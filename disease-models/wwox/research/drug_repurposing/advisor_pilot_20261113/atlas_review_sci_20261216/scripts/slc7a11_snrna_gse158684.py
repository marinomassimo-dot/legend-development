# Item 3, GSE158684 (one pair of pools = ONE origin; no across-animal p value). Frozen rule: PREDICTION_RULE.md Addendum 2.
import gzip, sys, math, random
import numpy as np
sys.path.insert(0, sys.argv[2]); from panel import PANEL, CONTEXT, ALL
G = sys.argv[1]; random.seed(20261217); np.random.seed(20261217)
def load(tag):
    feats=[l.rstrip("\n").split("\t") for l in gzip.open(f"{G}/GSE158684_{tag}_filtered_features.tsv.gz","rt")]
    sym={i+1:f[1] for i,f in enumerate(feats)}
    with gzip.open(f"{G}/GSE158684_{tag}_filtered_matrix.mtx.gz","rt") as fh:
        for l in fh:
            if not l.startswith("%"): hdr=l; break
        ng,nc,nz=map(int,hdr.split())
        arr=np.loadtxt(fh,dtype=np.int64)
    g,c,v=arr[:,0],arr[:,1]-1,arr[:,2]
    ncount=np.bincount(c,weights=v,minlength=nc)
    want={s:i for i,s in sym.items() if s in ALL}
    X={s:np.zeros(nc) for s in want}
    for s,i in want.items():
        m=g==i; np.add.at(X[s],c[m],v[m])
    return nc,ncount,X
def classify(nc,X):
    names=list(PANEL); S=np.zeros((nc,len(names)))
    for k,n in enumerate(names):
        for gname in PANEL[n]:
            if gname in X: S[:,k]+=X[gname]
    cls=np.array([names[j] for j in S.argmax(1)],dtype=object); tot=S.sum(1)
    cls[tot<3]="unassigned"
    return cls
res={}
for tag in("ctrl","ko"):
    nc,ncount,X=load(tag); cls=classify(nc,X); res[tag]=(nc,ncount,X,cls)
    print(f"{tag}: {nc} nuclei; Slc7a11 detected in {int((X['Slc7a11']>0).sum())} ({100*(X['Slc7a11']>0).mean():.1f}%); Wwox UMIs {int(X['Wwox'].sum())}")
classes=list(PANEL)+["unassigned"]
print("\nclass fractions (nuclei) and Slc7a11 CPM per class (class counts summed / class nCount summed x 1e6)")
print("class       n_ctrl  f_ctrl  n_ko    f_ko   CPM_ctrl  CPM_ko  log2(ko/ctrl)  det%ctrl det%ko")
m_ctrl={}; f={}
for t in("ctrl","ko"): f[t]={}
for c in classes:
    row=[]
    for t in("ctrl","ko"):
        nc,ncount,X,cls=res[t]; sel=cls==c
        n=int(sel.sum()); fr=n/nc; cpm=1e6*X["Slc7a11"][sel].sum()/max(1,ncount[sel].sum()); det=100*(X["Slc7a11"][sel]>0).mean() if n else 0
        row.append((n,fr,cpm,det)); f[t][c]=fr
    m_ctrl[c]=row[0][2]
    lr=math.log2((row[1][2]+1e-9)/(row[0][2]+1e-9)) if row[0][2]>0 else float("nan")
    print(f"{c:11s} {row[0][0]:5d} {row[0][1]:7.3f} {row[1][0]:5d} {row[1][1]:7.3f} {row[0][2]:9.1f} {row[1][2]:8.1f} {lr:+8.2f}   {row[0][3]:5.1f}  {row[1][3]:5.1f}")
# whole pool pseudo-bulk
tot={}
for t in("ctrl","ko"):
    nc,ncount,X,cls=res[t]; tot[t]=1e6*X["Slc7a11"].sum()/ncount.sum()
print(f"\nwhole-pool Slc7a11 CPM: ctrl {tot['ctrl']:.1f}  ko {tot['ko']:.1f}  log2 ratio {math.log2(tot['ko']/tot['ctrl']):+.2f}")
# Q3 composition-only expectation: classes weighted by control class CPM mass (using class-mean CPM from CTRL), f from each pool, weighting by class mean nCount
mc={c:(res['ctrl'][1][res['ctrl'][3]==c].mean() if (res['ctrl'][3]==c).any() else 0) for c in classes}
num=sum(f['ko'][c]*mc[c]*m_ctrl[c] for c in classes); den=sum(f['ctrl'][c]*mc[c]*m_ctrl[c] for c in classes)
print(f"composition-only expectation (ko fractions, ctrl class CPM and size): log2 {math.log2(num/den):+.3f}")
# within-class change weighted by ctrl fractions (KO class CPM, ctrl composition)
numw=sum(f['ctrl'][c]*mc[c]*(1e6*res['ko'][2]['Slc7a11'][res['ko'][3]==c].sum()/max(1,res['ko'][1][res['ko'][3]==c].sum())) for c in classes)
print(f"within-class-only expectation (ctrl fractions, ko class CPM): log2 {math.log2(numw/den):+.3f}")
# descriptive bootstrap over nuclei within pool, main Slc7a11 classes
print("\nbootstrap over nuclei (within-pool descriptive, NOT across-animal), log2 ratio ko/ctrl of class CPM, 2000 resamples:")
def boot(c):
    out=[]
    for t in("ctrl","ko"):
        nc,ncount,X,cls=res[t]; idx=np.where(cls==c)[0]; out.append((X["Slc7a11"][idx],ncount[idx]))
    est=[]
    for _ in range(2000):
        a=np.random.randint(0,len(out[0][0]),len(out[0][0])); b=np.random.randint(0,len(out[1][0]),len(out[1][0]))
        ca=out[0][0][a].sum()/out[0][1][a].sum(); cb=out[1][0][b].sum()/out[1][1][b].sum()
        if ca>0 and cb>0: est.append(math.log2(cb/ca))
    return np.percentile(est,[2.5,50,97.5]) if est else None
for c in ("Astro","Micro","Oligo","ExN","InN"):
    print(" ",c,boot(c))
# context genes whole-class lists for reactive state (CPM per class)
print("\ncontext genes, class CPM ctrl -> ko (Astro and Micro):")
for gname in ("Gfap","Aif1","Cd68","Trem2","Lcn2","C3","Serpina3n","Hmox1","Gclm","Atf4","Ddit3","Slc1a2","Slc1a1","Slc3a2","Wwox"):
    s=[]
    for c in ("Astro","Micro","ExN"):
        v=[]
        for t in("ctrl","ko"):
            nc,ncount,X,cls=res[t]; sel=cls==c; v.append(1e6*X[gname][sel].sum()/max(1,ncount[sel].sum()))
        s.append(f"{c} {v[0]:.0f}->{v[1]:.0f}")
    print("  ",gname,"; ".join(s))
