"""Prespecified here for replay, selected retrospectively after seeing GPX1 in the panel."""
from pathlib import Path
import numpy as np
from itertools import product
from bridge import sys, json, gzip, get, feature_columns, animals, weights, save


def run(cache,out):
    index=json.loads((cache/'index.json').read_text())
    path=Path(__file__).with_name('bridge_sensitivity.sha256')
    for line in path.read_text().splitlines():
        name=line.split()[1]
        get(cache,name,'exprMatrix.bin',index[name[:-4]])
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    def read(f):
        return np.frombuffer(gzip.decompress((cache/(f+'.gz')).read_bytes()),fields[f]['arrType'].lower())
    def names(f):
        return [s for s,n in fields[f]['valCounts']]
    def equals(f,key):
        return read(f)==names(f).index(key)
    cases=['Wwox','Non_target','Safe_target']
    tags=np.stack([equals('gene_target',g) for g in cases])
    mask=tags.any(0)&equals('region_level2','Isocortex')&equals('predicted_subclass','052 Pvalb Gaba')&equals('neuron_type','GABA')
    tag=tags[:,mask].argmax(0)
    m={k:read(k)[mask] for k in ('numRNAUMIs','batch','source','predicted_group','predicted_subclass')}
    d=m['numRNAUMIs'].astype(float)
    info=animals(cache/'media-3.xlsx')
    lit=np.array([info[name][0] for name in names('source')])[m['source']]
    cols={}
    for manifest,genes in [('receiver',['Wwox']),('reserve',['Gclc','Gclm','Ckmt1','Ckb','Nnt']),
                           ('bridge',['Gpx1','Slc25a39','Sod2','Pvalb']),
                           ('bridge_sensitivity',[s.split()[1][:-4] for s in path.read_text().splitlines()])]:
        labels,y=feature_columns(cache,mask,d,genes,manifest+'.sha256')
        assert labels==genes
        cols.update(dict(zip(labels,y.T)))
    cols['GCL']=cols['Gclm']+cols['Gclc']
    glia=np.stack([cols[j]>0 for j in ('Aldh1l1','Aqp4','Slc1a3','Mbp','Plp1','C1qa','Apoe','Hbb-bs')]).sum(0)
    rows=[]
    pairs=[]
    for category,keep in [('all',d>0),('lt2',glia<2),('none',glia==0),('Pvalb',cols['Pvalb']>0)]:
        a=tag[keep]
        f=lit[keep]
        sub={k:v[keep] for k,v in m.items()}
        k,counts,w=weights(a,sub,d[keep],5,None)
        fam=np.unique(f[w>0])
        h=counts.min(1).sum()
        if not h:
            continue
        signs=np.array(list(product([-1,1],repeat=len(fam))))
        for gene in ['Gpx1','GCL','Ckmt1','Ckb','Nnt','Wwox','Sod2','Slc25a39']:
            v=cols[gene][keep]
            raw=v[(a==0)&(w>0)].sum()
            value=v*1e6/d[keep]
            contributions=np.array([[w[(f==i)&(a==t)]@value[(f==i)&(a==t)] for t in range(3)] for i in fam])
            delta=contributions[:,0]-contributions[:,1:].mean(1)
            mean=contributions.sum(0)/h
            if min(mean)<=0:
                continue
            rows.append([category,h,len(fam),gene,raw,*mean,*(mean[0]/mean[1:]),(delta<0).sum(),
                         (abs(signs@delta)>=abs(delta.sum())-1e-8).sum(),len(signs)])
        for first,second in [('GCL','Ckmt1'),('GCL','Gpx1'),('Gpx1','Ckmt1')]:
            for t,arm in enumerate(cases):
                use=(a==t)&(w>0)
                v=(cols[first][keep]>0)[use]
                z=(cols[second][keep]>0)[use]
                co=w[use]@(v&z)
                # Independent detection with fixed margins within each arm and depth band.
                band=np.searchsorted(np.quantile(d[keep],[.2,.4,.6,.8]),d[keep][use])
                def total(y):
                    return np.bincount(band,weights=w[use]*y,minlength=5)
                expected=np.sum(total(v)*total(z)/np.maximum(total(1),1e-15))
                pairs.append([category,arm,h,first,second,w[use]@v,w[use]@z,co,expected])
    save(out/'bridge_filters.tsv','filter weight litters gene guide_umi guide nt safe fold_nt fold_safe lower_litters sign_extreme assignments',rows)
    save(out/'bridge_detection.tsv','filter arm weight gene1 gene2 first second observed expected',pairs)


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
