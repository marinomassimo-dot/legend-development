"""Public mosaic. Predicted Lamp5 cortical inhibition. Arguments: public cache and output path."""
import numpy as np
from pathlib import Path
import sys,json,gzip
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
cache,out=map(Path,sys.argv[1:])
manifest=Path(__file__).with_name('cycle68.sha256')
genes=[l.split()[1][:-4] for l in manifest.read_text().splitlines()]
fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
def meta(k):
    return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
def names(k):return [s for s,n in fields[k]['valCounts']]
tag=meta('gene_target')
target=names('gene_target')
assert target[2:4]==['Non_target','Safe_target']
keep=(meta('neuron_type')==names('neuron_type').index('GABA'))&(meta('region_level2')==names('region_level2').index('Isocortex'))&(tag>=2)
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
sel=(sc==49)&np.isin(a,[2,3,target.index('Wwox')])
b=np.where(a[sel]==target.index('Wwox'),0,a[sel]-1)
m={k:v[sel] for k,v in keys.items()}
d=d[sel]
obs=mat[sel]
lit=lit[sel]
def count(label):
    return obs[:,genes.index(label)]
def pos(label):
    return (count(label)>0).astype(int)
features=np.column_stack([obs,count('Slc16a7')>0,count('Mpc1')>0,pos('Slc16a7')*pos('Mpc1'),pos('Lamp5')*pos('Reln')])
cols=genes+['det_Slc16a7','det_Mpc1','joint','both_markers']
rows=[]
omissions=[]
for mode,inc,ex in [
    ('all',np.ones(len(b),bool),[]),
    ('Lamp5+',pos('Lamp5')>0,[]),
    ('Reln+',pos('Reln')>0,[]),
    ('both',(pos('Lamp5')*pos('Reln'))>0,[]),
    ('Ndnf_or_Cplx3',(pos('Ndnf')+pos('Cplx3'))>0,[]),
    ('neither',(pos('Ndnf')+pos('Cplx3'))==0,[]),
    ('matchLR',np.ones(len(b),bool),['Lamp5','Reln']),
    ('matchLRNC',np.ones(len(b),bool),['Lamp5','Reln','Ndnf','Cplx3'])]:
    if len(set(b[inc]))<3:continue
    for k in [3,5,10]:
        arms=b[inc]
        mm={z:v[inc] for z,v in m.items()}
        for z in ex:mm['predicted_group']=mm['predicted_group'].astype(int)*2+pos(z)[inc]
        _,_,w=weights(arms,mm,d[inc],k,None)
        size=w.sum()/3
        if not size:continue
        family=lit[inc]
        vals=features[inc].astype(float)
        vals[:,:len(genes)]*=1e6/d[inc,None]
        def means(v):
            return np.stack([np.average(vals[arms==j],axis=0,weights=v[arms==j]) for j in range(3)])
        def ratio(x):
            return np.divide(x[0],x[1:].mean(0),out=np.full(len(cols),np.nan),where=x[1:].mean(0)>0)
        base=means(w)
        r=ratio(base)
        fam=np.unique(family[w>0])
        source=mm['source']
        mice=np.unique(source[w>0])
        if len(fam)<2:continue
        omit=np.stack([ratio(means(w*(family!=f))) for f in fam])
        drop=np.stack([ratio(means(w*(source!=f))) for f in mice])
        # Holding original strata fixed removes matched sets together.
        for j,g in enumerate(cols):
            if not np.isfinite(r[j]):continue
            def span(x):
                y=x[np.isfinite(x[:,j]),j]
                return [min(y),max(y)] if len(y) else ['NA','NA']
            rows.append([mode,k,size,len(mice),len(fam),g,*base[:,j],r[j],*span(omit),*span(drop)])
        if k==5:
            for attr,unit in [(family,'litter'),(source,'mouse'),(mm['predicted_group'],'group')]:
                values=np.unique(attr[w>0])
                if len(values)<2:continue
                q=np.stack([ratio(means(w*(attr!=z))) for z in values])
                i,j=map(cols.index,['Slc16a7','Mpc1'])
                ok=np.isfinite(q[:,i])&np.isfinite(q[:,j])
                omissions.append([mode,unit,len(values),int(ok.sum()),int(np.sum((q[:,i]>1)&(q[:,j]<1)&ok)),np.max([w[attr==z].sum()/w.sum() for z in values])])
save(out/'cycle68_lamp.tsv','mode bins support mice litters feature guide nt safe fold litter_lo litter_hi mouse_lo mouse_hi',rows)
save(out/'cycle68_omissions.tsv','mode unit total evaluable joint_direction largest_weight_fraction',omissions)
