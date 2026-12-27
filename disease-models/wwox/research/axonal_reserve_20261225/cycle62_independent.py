"""Audit transfer to cortical mosaic nuclei and P47T in the corresponding public studies."""
from pathlib import Path
import numpy as np
import sys,hashlib
import transition
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
from idh1 import weights
from fetch import get
import json,gzip
cache,public,out=map(Path,sys.argv[1:4])
manifest=Path(__file__).with_name('cycle62.sha256')
genes=[l.split()[1][:-4] for l in manifest.read_text().splitlines()]
index=json.loads((cache/'index.json').read_text())
for g in genes:get(cache,g+'.bin','exprMatrix.bin',index[g])
fields = {v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
def read(f):
    return np.frombuffer(gzip.decompress((cache/(f+'.gz')).read_bytes()),fields[f]['arrType'].lower())
def names(f):return [s for s,n in fields[f]['valCounts']]
def match(f,s):return read(f)==names(f).index(s)
groups=['Wwox','Non_target','Safe_target']
tags=np.stack([match('gene_target',g) for g in groups])
exc=match('neuron_type','Glut')
pv=match('predicted_subclass','052 Pvalb Gaba')&match('neuron_type','GABA')
take=tags.any(0)&(exc|pv)&match('region_level2','Isocortex')
m={k:read(k)[take] for k in ('numRNAUMIs','batch','source','predicted_group','predicted_subclass')}
d=m['numRNAUMIs'].astype(float)
a=tags[:,take].argmax(0)
info=animals(cache/'media-3.xlsx')
lit=np.array([info[name][0] for name in names('source')])[m['source']]
labels,mat=feature_columns(cache,take,d,genes,manifest.name)
assert labels==genes
rows=[]
for name,sel in [('PV',pv[take]),('E',exc[take]),('PVdet',pv[take]&(mat[:,genes.index('Pvalb')]>0))]:
    for k in [3,5,10]:
        t=a[sel]
        _,_,w=weights(t,{key:val[sel] for key,val in m.items()},d[sel],k,None)
        size=w.sum()/3
        if size<=0:continue
        for g,z in zip(genes,mat[sel].T):
            raw=np.bincount(t,weights=z*(w>0))
            b=w*z*1e6/d[sel]
            x=np.bincount(t,weights=b)/size
            omit=[]
            for unit in np.unique(lit[sel][w>0]):
                v=np.bincount(t,weights=b*(lit[sel]!=unit))
                if min(v[1:])>0:omit.append(v[0]/v[1:].mean())
            if min(x[1:])<=0:continue
            rows.append([name,k,g,size,*raw,x[0]/x[1],x[0]/x[2],x[0]/x[1:].mean(),min(omit) if omit else 'NA',max(omit) if omit else 'NA'])
save(out/'cycle62_mosaic.tsv','group bins gene weight wwox_guide_umi nt_umi safe_umi vs_nt vs_safe vs_mean omit_min omit_max',rows)
for s in manifest.with_name('transition.sha256').read_text().splitlines():
    sha,filename=s.split()
    if filename.startswith('GSE215425'):assert hashlib.sha256((public/filename).read_bytes()).hexdigest()==sha
transition.PANEL=genes
rows=[]
for region,y,loss,lookup,sex in transition.read(public,'GSE215425',{}):
    x=np.log2(y[y.min(1)>0])
    offset=np.log2(np.median(2**(x-x.mean(1,keepdims=True)),axis=0))
    for g,i in lookup.items():
        if min(y[i])<=0:continue
        v=np.log2(y[i])-offset
        def stat(keep):
            return 2**np.mean([v[keep&loss&(sex==s)].mean()-v[keep&~loss&(sex==s)].mean() for s in ['M','F']])
        ratios=[stat(np.arange(len(v))!=j) for j in range(len(v)) if (np.sum((loss==loss[j])&(sex==sex[j]))>1)]
        rows.append([region,g,sum(~loss),sum(loss),stat(np.ones_like(loss)),len(ratios),min(ratios),max(ratios)])
save(out/'cycle62_p47t.tsv','region gene wt mutant ratio valid_omissions low high',rows)
