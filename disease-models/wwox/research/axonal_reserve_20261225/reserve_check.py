"""Reweighting after guide and RNA quality controls, same mice as the primary comparison."""
from pathlib import Path
import numpy as np
from itertools import product
from idh1 import weights
from reserve_specificity import sys, json, hashlib, gzip, animals, feature_columns, save


def run(cache,out):
    for manifest in ('receiver','reserve_meta'):
        for line in Path(__file__).with_name(manifest+'.sha256').read_text().splitlines():
            digest,name=line.split()
            assert hashlib.sha256((cache/name).read_bytes()).hexdigest()==digest
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    def get(f):
        return np.frombuffer(gzip.decompress((cache/(f+'.gz')).read_bytes()),fields[f]['arrType'].lower())
    def names(f):
        return [s for s,n in fields[f]['valCounts']]
    targets=names('gene_target')
    cases=[targets.index(t) for t in ('Wwox','Non_target','Safe_target')]
    keep=np.isin(get('gene_target'),cases)
    a=np.argmax(get('gene_target')[keep,None]==np.array(cases),axis=1)
    m={k:get(k)[keep] for k in ('numRNAUMIs','num_genes','guideUMIs','num_guides','pct_mt',
                                  'source','batch','predicted_group','predicted_subclass','neuron_type','region_level2')}
    info=animals(cache/'media-3.xlsx')
    m['lit']=np.array([info[name][0] for name in names('source')])[m['source']]
    depth=m['numRNAUMIs'].astype(float)
    cols='Gclc Gclm Gss Nnt Ckmt1 Slc6a8 Slc12a5 Aifm2 Flad1 Bdh1 Nampt Sdha'.split()
    genes,y=feature_columns(cache,keep,depth,cols,'reserve.sha256')
    _,z=feature_columns(cache,keep,depth,['Gsr','Nadk2','Wwox'],'receiver.sha256')
    y=np.c_[y,z,y[:,:2].sum(1)]
    genes+=['Gsr','Nadk2','Wwox','GCLsum']
    pv=(m['predicted_subclass']==1)&(m['neuron_type']==names('neuron_type').index('GABA'))
    cortex=m['region_level2']==names('region_level2').index('Isocortex')
    hip=m['region_level2']==names('region_level2').index('HIP')
    glut=m['neuron_type']==names('neuron_type').index('Glut')
    other=(m['neuron_type']==names('neuron_type').index('GABA'))&~pv
    rows=[]
    strata={}
    for site,mask in [('PV',pv&cortex),('otherI',other&cortex),('E',glut&cortex),('HE',glut&hip)]:
        for extra in ('','pct_mt','guideUMIs','num_genes','num_guides'):
            ix=np.flatnonzero(mask)
            tag=a[ix]
            sub={k:v[ix] for k,v in m.items()}
            d=depth[ix]
            _,_,q=weights(tag,sub,d,5,extra)
            val=y[ix]*1e6/d[:,None]
            f=sub['lit']
            lit=np.unique(f[q>0])
            assert np.allclose(np.bincount(tag,weights=q),q.sum()/3)
            means=np.array([[np.sum(q[(f==i)&(tag==k),None]*val[(f==i)&(tag==k)],axis=0) for i in lit] for k in range(3)])
            support=np.array([q[f==i].sum()/3 for i in lit])
            strata[site,extra or 'standard']=(lit,support,means)
            mu=means.sum(1)/(q.sum()/3)
            for h,g in enumerate(genes):
                if min(mu[:,h])<=0:
                    continue
                contrast=means[0,:,h]-means[1:,:,h].mean(0)
                signs=np.array(list(product([-1,1],repeat=len(lit))))
                scores=signs@contrast
                rows.append([site,extra or 'standard',int(round(q.sum()/3)),len(lit),g,mu[0,h]/mu[1,h],mu[0,h]/mu[2,h],
                             sum(contrast<0),sum(abs(scores)>=abs(contrast.sum())-1e-8),len(scores)])
    save(out/'reserve_check.tsv','site extra weight litters gene nt safe lower_litters sign_extreme assignments',rows)

    result=[]
    for (site,adj),(lit,n,obs) in strata.items():
        if site!='PV':
            continue
        for other in ['otherI','E','HE']:
            lit2,n2,obs2=strata[other,adj]
            common,left,right=np.intersect1d(lit,lit2,return_indices=True)
            w=np.minimum(n[left],n2[right])
            signs=np.array(list(product([-1,1],repeat=len(common))))
            for k,ref in [(1,'nt'),(2,'safe')]:
                # Difference of additive CPM contrasts over the same litter distribution.
                delta=((obs[0]-obs[k])/n[:,None])[left]-((obs2[0]-obs2[k])/n2[:,None])[right]
                scores=signs@(delta*w[:,None])/w.sum()
                for j,g in enumerate(genes):
                    test=scores[-1,j]
                    result.append([other,adj,ref,g,w.sum(),test,(delta[:,j]<0).sum(),
                                   (abs(scores[:,j])>=abs(test)-1e-8).sum(),len(scores)])
    save(out/'reserve_between.tsv','comparator extra control gene weight contrast_cpm lower_litters sign_extreme assignments',result)


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
