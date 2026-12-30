"""Public UCSC mosaic. From root, python3 oxidant248.py CACHE OUT.
Fetch listed public features with statecell and the adjacent hash manifest.
"""
import sys

if __name__ == "__main__" and any(arg in ("-h", "--help") for arg in sys.argv[1:]):
    print(__doc__)
    raise SystemExit(0)

import json,hashlib
from pathlib import Path
import numpy as np
from balance227 import support
from ph242 import save
import statecell

def load(cache):
    def features(folder):
        assert cache==folder
        manifest=Path(__file__).with_name('oxidant248.sha256')
        names=[]
        folder.mkdir(parents=True,exist_ok=True)
        for t in manifest.read_text().splitlines():
            h,n=t.split()
            p=folder/n
            if n.endswith('.bin'):names.append(n[:-4])
            if not p.exists():
                if n.endswith('.bin'):
                    idx=json.loads((folder/'index.json').read_text())
                    statecell.get(folder,n,'exprMatrix.bin',idx[n[:-4]])
                elif n.endswith('.gz'):statecell.get(folder,n,'metaFields/'+n[:-3]+'.bin.gz')
                elif n=='media-3.xlsx':statecell.get(folder,n,'https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx')
                elif n=='index.json':statecell.get(folder,n,'exprMatrix.json')
                else:statecell.get(folder,n,n)
            assert hashlib.sha256(p.read_bytes()).hexdigest()==h,n
        return names
    old=statecell.inputs
    try:
        statecell.inputs=features
        g,arm,a,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=statecell.load_arms(cache)
    finally:statecell.inputs=old
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    subclass=np.array([z for z,n in fields['predicted_subclass']['valCounts']])[cat[:,3]]
    ast=np.char.startswith(subclass,'319 Astro-TE')
    masks={'ctxPV':ctx&pv,'ctxOtherI':ctx&inh&~pv,'ctxE':ctx&exc,'hipE':hip&exc,'ctxAstro':ctx&ast,'hipAstro':hip&ast,'allTE':ast}
    return g,a,d,x,src,lit,cat,masks

def folds(a,b):
    # Summed normalized counts per matching stratum, then across strata.
    # No per-profile pseudo-counts.
    return np.divide(a,b,out=np.full_like(a,np.nan),where=b>0)
def summarize(out,g,a,d,x,src,lit,cat,masks):
    tables=[];sup=[]
    panels=[('M','Kcnq2 Kcnq3'),('KATP','Kcnj11 Abcc8'),('synthetic','Gclc Gclm Gss'),
            ('defense','Prdx2 Gpx1'),('NBC','Slc4a4'),('Cx','Gja1')]
    ratios=[('M','KATP'),('Gsr','Gss'),('Gpx1','Gsr'),('M','synthetic'),('M','defense'),('NBC','Cx')]
    for label,mask in masks.items():
        for bins in [5,1,10]:
            sets=support(mask,cat,a,d,bins)
            lt=np.unique([lit[s[0][0]]for s in sets])
            mice=set(src[s[0][0]]for s in sets)
            wt=np.array([min(map(len,z))for z in sets])
            sup.append([label,bins,sum(mask&(a==0)),len(sets),len(mice),len(lt),wt.sum()]+[sum(len(s[j])for s in sets) for j in range(3)])
            if not sets:continue
            u=np.zeros((len(lt),3,len(g)))
            raw=np.zeros((3,len(g)))
            for w,h in zip(wt,sets):
                ind=np.where(lt==lit[h[0][0]])[0][0]
                for j,k in enumerate(h):
                    assert len(set(src[k]))==1 and np.all(a[k]==j)
                    u[ind,j]+=w*(1e6*x[k]/d[k,None]).mean(0)
                    raw[j]+=x[k].sum(0)
            count=dict(zip(g,raw.T))
            t={gene:np.vstack([v.sum(0),v.sum(0)-v]) for gene,v in zip(g,u.transpose(2,0,1))}
            for name,genes in panels:
                t[name]=sum(t[q]for q in genes.split())
                count[name]=sum(count[q]for q in genes.split())
            for gene in list(g)+[k for k,_ in panels]+[m+'/'+n for m,n in ratios]:
                if '/'in gene:
                    m,n=gene.split('/')
                    s=folds(t[m],t[n])
                    reads=np.minimum(count[m],count[n])
                else:s=t[gene];reads=count[gene]
                r=[folds(s[:,i],s[:,j])for i,j in [(0,1),(0,2),(2,1)]]
                bounds=lambda v:[v[0],min(v[1:]) if np.isfinite(v).all()else np.nan,max(v[1:]) if np.isfinite(v).all()else np.nan]
                tables.append([label,bins,gene,*reads,*(x for e in r for x in bounds(e))])
    save(out/'common248.tsv','class bins initial n_blocks sources litters overlap Wwox non_target safe_target',sup)
    save(out/'redox248.tsv','class bins measure UMI_W UMI_N UMI_S W_N min_N max_N W_S min_S max_S S_N min_control max_control',
         [['NA' if isinstance(k,float) and not np.isfinite(k) else k for k in row]for row in tables])
if __name__=='__main__':summarize(Path(sys.argv[2]),*load(Path(sys.argv[1])))
