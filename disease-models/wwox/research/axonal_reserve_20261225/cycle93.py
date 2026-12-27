"""Exploratory salvage specificity across targets. Uses cycle92.sha256 and the cycle72 mosaic."""
import numpy as np
from pathlib import Path
import sys,json,gzip
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
cache,out=map(Path,sys.argv[1:])
manifest=Path(__file__).with_name('cycle92.sha256')
genes=[l.split()[1][:-4] for l in manifest.read_text().splitlines()]
fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
def meta(k):
    return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
def names(k):return [s for s,n in fields[k]['valCounts']]
tag=meta('gene_target')
target=names('gene_target')
assert target[2:4]==['Non_target','Safe_target']
keep=np.isin(meta("neuron_type"),[names("neuron_type").index(x) for x in ["Glut","GABA"]])&(meta('region_level2')==names('region_level2').index('Isocortex'))&(tag>=2)
targets=tag[keep]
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
ww=target.index('Wwox')
def values(cl,depth):
    take=(sc==52) if cl=="Pvalb" else (kind==names("neuron_type").index(cl))
    ids=np.flatnonzero(take)
    ind=ids[np.argsort(targets[ids],kind='stable')]
    arms=np.split(ind,np.cumsum(np.bincount(targets[ind],minlength=len(target)))[:-1])
    by={}
    cols=[genes.index(g) for g in tests]
    for label in range(4,len(target)):
        ids=np.r_[arms[label],arms[2],arms[3]]
        if not len(arms[label]):continue
        t=np.where(targets[ids]==label,0,targets[ids]-1)
        m={k:v[ids] for k,v in keys.items()}
        _,_,w=weights(t,m,d[ids],depth,None)
        size=w.sum()/3
        if size<=0:continue
        z=mat[ids][:,cols]
        y=np.column_stack([z*1e6/d[ids,None],z,z>0])
        b=np.zeros((len(names('source')),3,16))
        np.add.at(b,(m['source'],t),w[:,None]*np.column_stack([y,np.ones(len(y))]))
        assert np.allclose(b[:,0,-1,None],b[:,:,-1])
        by[label]=b
    return by
mouse_litter=np.array([info[name][0] for name in names('source')])
kind=meta('neuron_type')[keep]
tests=['Nmnat2','Nampt','Slc29a1','Sarm1','Adora1']
rows=[]
joint=[]
for k in (5,):
    summary={}
    for cl in ('Pvalb','GABA','Glut'):
        b=values(cl,k)
        ids=sorted(b)
        j=ids.index(ww)
        p=np.stack([b[i].sum(0) for i in ids])
        w=p[:,0,-1]
        for offset,scale in [(0,'cpm'),(5,'weighted_counts'),(10,'detection')]:
            v=p[:,:,offset:offset+5]
            with np.errstate(divide='ignore',invalid='ignore'):
                x=v[:,0,:]/v[:,1:,:].mean(1)
                x=np.column_stack([x,x[:,0]/x[:,1]])
            for tol in (1.5,2):
                use=(w>=w[j]/tol)&(w<=w[j]*tol)
                use[j]=False
                for r,name in enumerate(tests+['Nmnat2_to_Nampt']):
                    ok=use&np.isfinite(x[:,r])
                    if r==5:ok&=(x[:,1]>0)
                    obs=x[j,r]
                    rows.append([k,cl,scale,tol,name,w[j],obs,ok.sum(),sum(x[ok,r]>=obs) if np.isfinite(obs) else 'NA',sum(x[ok,r]<=obs) if np.isfinite(obs) else 'NA'])
                    if r==5:summary[cl,scale,tol]=(obs,{ids[h]:x[h,5] for h in np.flatnonzero(ok)})
    for cl in ('Pvalb','GABA'):
        for scale in ('cpm','weighted_counts','detection'):
            for tol in (1.5,2):
                u,a=summary[cl,scale,tol]
                v,b=summary['Glut',scale,tol]
                ix=set(a)&set(b)
                joint.append([cl,scale,tol,u,v,len(ix),sum(a[j]>=u and b[j]<=v for j in ix),sum(a[j]*v>=b[j]*u for j in ix)])
save(out/'cycle93_specificity.tsv','bins group scale tolerance gene weight fold others at_least at_most',rows)
save(out/'cycle93_joint.tsv','group scale tolerance inhibitory_fold glut_fold others opposed_as_far quotient_at_least',joint)
