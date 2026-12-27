"""Public mosaic. Nuclear transport, shuttle and complex II contrasts. Pass cache and output paths."""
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
cache,out=map(Path,sys.argv[1:3])
manifest=Path(__file__).with_name('cycle66.sha256')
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
hip=match('region_level2','HIP')
iso=match('region_level2','Isocortex')
gaba=match('neuron_type','GABA')
take=tags.any(0)&(exc|gaba)&(iso|hip)
m={k:read(k)[take] for k in ('numRNAUMIs','batch','source','predicted_group','predicted_subclass')}
d=m['numRNAUMIs'].astype(float)
a=tags[:,take].argmax(0)
info=animals(cache/'media-3.xlsx')
lit=np.array([info[name][0] for name in names('source')])[m['source']]
labels,mat=feature_columns(cache,take,d,genes,manifest.name)
assert labels==genes
panels={'MAS':genes[:6],'II':'Sdha Sdhb Sdhc Sdhd'.split(),'MPC':['Mpc1','Mpc2'],'ref':['Ndufs1','Vdac1','Tomm20'],'transport':['Slc16a7','Mpc1']}
indices={g:[genes.index(h) for h in hs] for g,hs in panels.items()}
tests={'MAS/ref':('MAS','ref'),'II/ref':('II','ref'),'MPC/ref':('MPC','ref'),'Mpc1/Slc25a12':('Mpc1','Slc25a12'),'entry/MAS':('transport','MAS'),'Mpc1/Mpc2':('Mpc1','Mpc2'),'Ldhb/Ldha':('Ldhb','Ldha')}
tests.update({g:(g,None) for g in genes})
def contrasts(mx):
    valid=(mx>0).all(axis=0)
    v={g:b for g,b,ok in zip(genes,mx.T,valid) if ok}
    for group,idx in indices.items():
        if valid[idx].all():v[group]=np.exp(np.mean(np.log(mx[:,idx]),axis=1))
    v[None]=np.ones(3)
    return {k:v[u]/v[w] for k,(u,w) in tests.items() if u in v and w in v}
rows=[]
for name,gate in [('HIP_E',hip&exc),('CTX_E',iso&exc),('CTX_PV',iso&pv),('CTX_nonPV',iso&gaba&~pv),('HIP_I',hip&gaba)]:
    sel=gate[take]
    t=a[sel]
    for k in [3,5,10]:
        _,_,w=weights(t,{key:val[sel] for key,val in m.items()},d[sel],k,None)
        size=w.sum()/3
        if size<=0:continue
        animals_used=len(np.unique(m['source'][sel][w>0]))
        families=np.unique(lit[sel][w>0])
        for method in ['cell','pooled','equal_litter']:
            def stats(unit):
                left=w*(lit[sel]!=unit)
                if method=='equal_litter':
                    z=np.bincount(lit[sel],weights=left)
                    left=left/np.maximum(z[lit[sel]],1)
                mtx=[]
                for b in range(3):
                    pick=t==b
                    if method=='pooled':
                        mtx.append(np.average(mat[sel][pick],weights=left[pick],axis=0)*1e6/np.average(d[sel][pick],weights=left[pick]))
                    else:mtx.append(np.average(mat[sel][pick]*1e6/d[sel][pick,None],weights=left[pick],axis=0))
                return contrasts(np.array(mtx))
            if len(families)<2:continue
            base=stats(-1)
            others=[stats(u) for u in families]
            for label,b in base.items():
                omit=[o[label][0]/o[label][1:].mean() for o in others if label in o]
                rows.append([name,k,method,label,size,animals_used,len(families),*b,b[0]/b[1],b[0]/b[2],b[0]/b[1:].mean(),len(omit),min(omit) if omit else 'NA',max(omit) if omit else 'NA'])
save(out/'cycle66_mosaic.tsv','group bins scale contrast matched_per_arm animals litters guide nt safe vs_nt vs_safe vs_mean valid_omissions low high',rows)
