"""Public mouse TPM contrasts by transcript biotype, plus Wwox lead and expression modifiers. OUT."""
from immune388 import *
from collections import defaultdict
studygenes='VGF PCSK1 PCSK2 CPE SCG2 SCG3 BDNF NPY ARC FOS EGR1 FOSB JUNB C3AR1 C3'.split()
extra={'peptide':'SCG2 SCG3 CHGA CHGB','neuron':'SYN1 SYT1 SNAP25 RBFOX3','activity':'ARC FOS EGR1'}
def run(out):
    require=set(studygenes+' '.join(extra.values()).split())
    names,z=counts()
    items=[]
    for r in REGIONS:
        sel=np.array([s.startswith(r+'_')for s in names]);m,sex,w,o=labels(np.array(names)[sel])
        items.append((r,'deposited',~m,sex,{g:z[g][sel] for g in require if g in z}))
    for study,c,data in design(pinned()[1],require):
        for kind in ('coding','all'):
            d=defaultdict(lambda:np.zeros(len(c)))
            for g,biotype,l,v in data.values():
                if kind=='all'or biotype=='protein_coding':d[g]+=v
            items.append((study,kind,c,None,dict(d)))
    rows=[]
    for s,k,c,sex,d in items:
        for g in studygenes:
            if g not in d:continue
            for tag,group in [('alone',''),*extra.items()]:
                genes=[i for i in group.split() if i!=g]
                if not all(i in d and min(d[i])>0 for i in genes):continue
                v=d[g]/(np.exp(np.mean([np.log(d[i])for i in genes],axis=0)) if genes else 1.)
                def ratio(sel):
                    if min(v[sel])<=0:return np.nan
                    y=np.log(v[sel])
                    gr=[sex[sel],~sex[sel]] if sex is not None else [np.ones(len(y),bool)]
                    if not all(any(c[sel]&r)and any(~c[sel]&r)for r in gr):return np.nan
                    return np.exp(np.mean([np.mean(y[~c[sel]&r])-np.mean(y[c[sel]&r])for r in gr]))
                fold=ratio(np.ones(len(c),bool))
                omit=np.array([ratio(np.arange(len(c))!=j)for j in range(len(c))]);oo=omit[np.isfinite(omit)]
                rows.append([s,k,g,tag,np.mean(d[g][c]),np.mean(d[g][~c]),fold,len(oo),min(oo)if len(oo)else np.nan,max(oo)if len(oo)else np.nan])
    dump(out/'vgf389.tsv','study scale gene ref ctrl_mean case_mean fold valid low high',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
