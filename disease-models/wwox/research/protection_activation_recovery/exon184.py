"""Unperturbed GSE115746, public cell-class contrasts, no imputation.
Run python3 exon184.py CACHE OUT with the exon file from GEO and metadata of cell183.
"""
from pathlib import Path
import numpy as np
from collections import Counter
import csv,gzip,sys,hashlib
from cell183 import columns,match,areas,groups,rounded
from iso181 import write_table
genes='Grin1 Grin2a Grin2b Grin2c Grin2d Grin3a Grin3b Srr Slc16a7 Slc16a1 Slc16a3 Bsg Hcar1 Mpc1 Mpc2 Sirt3 Pdha1 Ldha Ldhb Oxct1 Bdh1 Acat1 Ckb Ckmt1 Slc6a8 Slc38a1 Slc38a2 Kcnj11 Kcnj8 Abcc8 Abcc9 Kcnc1 Kcnc2 Pvalb Gad1 Gad2 Slc32a1 Sst Vip Wwox Syt1 Syt2 Glul Gls Gls2 Slc1a1 Slc7a11 Gclc Gclm Gss Gsr Gpx1 Gpx4 Cox6a2 Elfn1 Grik2 Grm7 Shisa6 Erbb4 Kcnq2 Kcnq3 Gabra1 Chrna7 Adora1 Adora2a Nt5e Slc29a1 Slc29a2 Adk'.split()
def counts(cache,meta):
    path=cache/'GSE115746_cells_exon_counts.csv.gz'
    h=hashlib.sha256()
    with path.open('rb') as f:
        for x in iter(lambda:f.read(2**20),b''):h.update(x)
    assert h.hexdigest()=='5693f546dde28680d49bd7bf1255d42b0f77901aec050b94d56e54be10c00648'
    with gzip.open(path,'rb') as f:
        samples=next(f).strip().decode().split(',')[1:]
        lookup={s:i for i,s in enumerate(samples)}
        assert len(lookup)==len(samples)
        blank=len(lookup)
        order=np.array([lookup.get(r['sample_name'],blank) for r in meta])
        by=match(meta)
        assert sum((order[by[a,c]]<blank).sum() for a in areas for c in ("EX","IN"))==20749
        assert len(set(order[order<blank]))==(order<blank).sum()
        depth=np.zeros(blank+1,np.int64)
        selected={}
        for i,line in enumerate(f):
            gene,_,l=line.partition(b',')
            g=gene.decode().strip('"')
            if g.startswith('ERCC-'):continue
            vals=np.fromstring(l,sep=',',dtype=np.int64)
            assert len(vals)==blank and vals.min()>=0
            depth[:blank]+=vals
            if g in genes:
                assert g not in selected
                selected[g]=np.r_[vals,0][order]
    print('samples',len(samples),'data rows',i+1,'unavailable',sorted(set(genes)-set(selected)))
    return depth[order],selected

def run(cache,out):
    meta=columns(cache)
    depth,sel=counts(cache,meta)
    np.savez_compressed(cache/'exon184.npz',depth=depth,**sel)
    tab=[];pair=[]
    idx=match(meta)
    donor=np.array([s['donor_id'] for s in meta])
    for area in areas:
        ds={}
        for cell in groups:
            ix=idx[area,cell]
            ix=ix[depth[ix]>0]
            assert depth[ix].min()>0 and '' not in donor[ix]
            ds[cell]={k:ix[donor[ix]==k] for k in sorted(set(donor[ix]))}
            for g,v in sel.items():
                samples=[1e6*v[z].sum()/depth[z].sum() for z in ds[cell].values()]
                tab.append([area,cell,g,len(ix),len(samples),sum(v[ix]>0),int(v[ix].sum()),
                            *rounded([100*np.mean(v[ix]>0),1e6*v[ix].sum()/depth[ix].sum(),np.mean(samples),np.median(samples)])])
        for a,b in [('Pvalb','Sst'),('Pvalb','EX'),('Sst','EX')]:
            for n in [1,5,10]:
                common=[(t,ds[b][k]) for k,t in ds[a].items() if k in ds[b] and min(len(t),len(ds[b][k]))>=n]
                if not common:continue
                for g,v in sel.items():
                    x,y=np.array([[1e6*v[z].sum()/depth[z].sum() for z in p] for p in common]).T
                    def q(t,u):return t/u if u else np.nan
                    loo=[q(x.sum()-s,y.sum()-t) for s,t in zip(x,y)]
                    pair.append([area,a,b,n,g,len(common),sum(x>y),sum(x<y),*rounded([x.mean(),y.mean(),
                                 q(x.mean(),y.mean()),min(loo),max(loo)])])
    write_table(out/'classes184.tsv','area class gene cells donors positive reads pct cpm donor_mean donor_median',tab)
    write_table(out/'pairs184.tsv','area class1 class2 min_cells gene paired higher lower mean1 mean2 ratio omit_lo omit_hi',pair)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
