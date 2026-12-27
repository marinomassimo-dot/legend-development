"""Public mosaic. Purinergic provenance check, as in cycle72."""
import numpy as np
from pathlib import Path
import sys,json,gzip
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
cache,out=map(Path,sys.argv[1:])
manifest=Path(__file__).with_name('cycle87.sha256')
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
glia=np.array([any(i in s for i in ['Oligo','OPC']) for s in subnames])[keys['predicted_subclass']]
def hits(line):
    return (mat[:,[genes.index(i) for i in line.split()]]>0).sum(axis=1)
micro=hits("P2ry12 Tmem119 Aif1 C1qa C1qb Trem2 Csf1r Adgre1 Tyrobp")
astro=hits("Aqp4 Aldh1l1 Slc1a2")
oligo=hits("Plp1 Mbp Mog Olig2 Sox10 Pdgfra")
endo=hits("Cldn5 Pecam1")
mixed=(micro+astro+oligo+endo)
gate={'GABA':kind==names('neuron_type').index('GABA'),'Glut':kind==names('neuron_type').index('Glut'),'Pvalb':sc==52}
rows=[]
for label,sel in gate.items():
    markers=hits('Slc17a7 Rbfox3' if label=='Glut' else 'Slc32a1 Gad1 Gad2')
    for rule,condition in [('base',mixed>=0),('no_micro',micro==0),('under_two',mixed<2),('no_admixture_markers',mixed==0),('no_multi_class',(micro<2)&(oligo<2)&(astro<2)&(endo<2)),('positive_neural',(markers>=2)&(mixed<2)),('multiple',mixed>=2)]:
        take=sel&condition
        if not take.any():continue
        t=np.where(a[take]==ww,0,a[take]-1)
        m={k:v[take] for k,v in keys.items()}
        _,_,w=weights(t,m,d[take],5,None)
        if not w.sum():continue
        mask=(t==0)&(w>0)
        lt=lit[take]
        for gene in ['P2rx7','P2rx4','Slc32a1','Slc17a7','Wwox']:
            z=mat[take,genes.index(gene)]
            def summarize(use):
                y=w[use]*z[use]*1e6/d[take][use]
                counts=np.bincount(t[use],y,minlength=3)
                return counts[0]/counts[1:].mean() if counts[1:].sum()>0 else np.nan
            r=summarize(w>0)
            omits=[summarize((w>0)&(lt!=l)) for l in np.unique(lt[mask])]
            finite=[q for q in omits if np.isfinite(q)]
            rows.append([label,rule,gene,np.unique(m['source'][mask]).size,mask.sum(),w.sum()/3,z[mask].sum(),(z[mask]>0).sum(),r,len(finite),min(finite,default=np.nan),max(finite,default=np.nan)])
save(out/'cycle87_filter.tsv','group filter gene animals guide_profiles weight raw_umi positive_guides fold valid_omissions low high',rows)
