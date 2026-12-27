"""Public Wwox mosaic GSH synthesis relative to cysteine import. As in cycle72."""
import numpy as np
from pathlib import Path
import sys,json,gzip
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
cache,out=map(Path,sys.argv[1:])
manifest=Path(__file__).with_name('cycle72.sha256')
genes=[l.split()[1][:-4] for l in manifest.read_text().splitlines()]
fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
def meta(k):
    return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
def names(k):return [s for s,n in fields[k]['valCounts']]
tag=meta('gene_target')
target=names('gene_target')
assert target[2:4]==['Non_target','Safe_target']
keep=(meta('region_level2')==names('region_level2').index('Isocortex'))&np.isin(tag,[target.index("Wwox"),2,3])
a=tag[keep]
keys={k:meta(k)[keep] for k in ['source','batch','predicted_group','predicted_subclass']}
subnames=names('predicted_subclass')
sc=np.array([int(n.split()[0]) if n.split()[0].isdigit() else -1 for n in subnames])[keys['predicted_subclass']]
assert 'Pvalb chandelier' in next(n for n in subnames if n.startswith('051 '))
d=meta('numRNAUMIs')[keep].astype(float)
labels,mat=feature_columns(cache,keep,d,genes,manifest.name)
assert labels==genes
info=animals(cache/'media-3.xlsx')
lit=np.array([info[name][0] for name in names('source')])[keys['source']]
from idh1 import weights
from itertools import combinations
kind=meta('neuron_type')[keep]
ww=target.index('Wwox')
rng=np.random.default_rng(20261227)
rows=[]
cols=[genes.index(g) for g in 'Gclc Gclm Gss Slc1a1'.split()]
for label,sel in [('GABA',kind==names('neuron_type').index('GABA')),('Glut',kind==names('neuron_type').index('Glut')),('Pvalb',sc==52),('Lamp5',sc==49),('Sst',sc==53)]:
    t=np.where(a[sel]==ww,0,a[sel]-1)
    m={g:v[sel] for g,v in keys.items()}
    for k in (3,5,10):
        group,_,w=weights(t,m,d[sel],k,None)
        use=w>0
        y=mat[sel][use][:,cols]
        lt=lit[sel][use]
        arm=t[use]
        mouse=m['source'][use]
        for mode in ('cpm','litter','count','detected'):
            mass=w[use]
            if mode=='litter':mass=mass/np.bincount(lt,weights=mass)[lt]
            z=y*1e6/d[sel][use,None] if mode in ('cpm','litter') else (y if mode=='count' else (y>0).astype(float))
            def totals(mask):
                return np.stack([mass[mask&(arm==i)]@z[mask&(arm==i)] for i in range(3)])
            def evaluate(v):
                ctrl=v[...,1:,:].mean(-2)
                with np.errstate(divide='ignore',invalid='ignore'):
                    ratios=v[...,0,:]/ctrl
                    s=np.prod(ratios[...,:3],axis=-1)**(1/3)
                    return s,s/ratios[...,3],np.all(ratios[...,:3]<1,axis=-1)
            base=totals(mass>0)
            s,q,down=evaluate(base)
            by=np.stack([totals(lt==l) for l in np.unique(lt)])
            count=len(by)
            loo=evaluate(base-by)[1]
            reps=rng.multinomial(count,[1/count]*count,20000)
            support,rel,alllow=evaluate((reps @ by.reshape(count,-1)).reshape(-1,3,4))
            ok=np.isfinite(rel)
            rows.append([label,k,mode,count,len(np.unique(mouse)),s,q,int(down),np.nanmin(loo),np.nanmax(loo),sum(ok),*np.quantile(rel[ok],[.025,.975]),sum(alllow&ok)])
save(out/'cycle73_redox.tsv','subset bins estimator litters mice synth vs_Slc1a1 all_lower omit_min omit_max finite_boot q025 q975 joint_lower',rows)
