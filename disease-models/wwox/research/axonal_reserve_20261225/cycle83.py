"""Public mosaic. Within-mouse phenotype contrasts and technical sensitivity, as in cycle72."""
import numpy as np
from pathlib import Path
import sys,json,gzip
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
cache,out=map(Path,sys.argv[1:])
manifest=Path(__file__).with_name('cycle83.sha256')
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
gaba=kind==names('neuron_type').index('GABA')
for key in ['num_genes','guideUMIs','pct_mt','num_guides','sex']:keys[key]=meta(key)[keep]
def cubes(sel,n,check):
    t=np.where(a[sel]==ww,0,a[sel]-1)
    m={k:v[sel] for k,v in keys.items()}
    w=weights(t,m,d[sel],n,check)[2]
    z=mat[sel]*1e6/d[sel,None]
    out=np.zeros((len(names('source')),3,len(genes)+1))
    np.add.at(out,(m['source'],t),w[:,None]*np.column_stack([z,np.ones(len(w))]))
    assert np.allclose(out[:,0,-1,None],out[:,:,-1])
    return out
def fold(b):
    ref=b[:,1:,:].mean(1)
    return np.divide(b[:,0,:],ref,out=np.full_like(ref,np.nan),where=ref>0)
rows=[]
details=[]
for n,check in [(5,None),(3,None),(10,None),(5,'num_genes'),(5,'pct_mt'),(5,'guideUMIs'),(5,'num_guides')]:
    block=np.stack([cubes(gaba&(sc==52),n,check),cubes(gaba&(sc!=52),n,check)])
    support=block[:,:,0,-1]
    use=support.min(0)>0
    sex=np.array([keys['sex'][keys['source']==j][0] for j in np.flatnonzero(use)])
    lt=np.array([info[name][0] for name in names('source')])[use]
    group=(check or 'base')+'_'+str(n)
    for scheme in ['shared','equal_mouse','equal_litter']:
        w=support[:,use].min(0)
        if scheme!='shared':w=np.ones_like(w)
        if scheme=='equal_litter':w/=np.array([(lt==l).sum() for l in lt])
        base=block[:,use,:,:]*((w[None,:]/support[:,use])[:,:,None,None])
        totals=base.sum(1)
        means=fold(totals)
        if n==5 and not check and scheme=='shared':
            assert np.allclose(means[:,genes.index('Txnrd1')],[0.973738,0.481053],atol=2e-6)
        for j,g in enumerate(genes):
            u,v=means[:,j]
            rows.append([group,scheme,g,use.sum(),len(set(lt)),w.sum(),u,v,u/v if v>0 else np.nan,*list(totals[:,0,j]/w.sum()),*list(totals[:,1:,j].mean(1)/w.sum())])
        if scheme=='shared' and n==5 and not check:
            for name,mask in [('without_mouse',np.arange(use.sum())),('without_litter',lt),('sex',sex)]:
                for label in np.unique(mask):
                    keepunit=mask==label if name=='sex' else mask!=label
                    b=base[:,keepunit].sum(1)
                    for g in ['Txnrd1','Txnrd2','Gpx1','Gsr','Lrp8','Selenop','Cox6a2']:
                        u,v=fold(b)[:,genes.index(g)]
                        details.append([name,str(label) if name!='sex' else names('sex')[label],g,keepunit.sum(),b[0,0,-1],u,v,u/v if v>0 else np.nan])
save(out/'cycle83_controls.tsv','strata weighting gene mice litters mass pv_fold other_fold split pv_guide other_guide pv_control other_control',rows)
save(out/'cycle83_influence.tsv','method unit gene mice mass pv_fold other_fold split',details)
