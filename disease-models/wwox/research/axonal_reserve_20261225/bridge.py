"""Reweight public Wwox, safe and nontargeting nuclei. Output aggregate contrasts only."""
from pathlib import Path
import sys
import gzip
import json
from itertools import product
import numpy as np
from resolution import feature_columns
from mosaic import animals
from pv_transfer import save
from idh1 import weights
from fetch import get


def run(cache, out):
    index = json.loads((cache/'index.json').read_text())
    for line in Path(__file__).with_name('bridge.sha256').read_text().splitlines():
        name = line.split()[1]
        get(cache,name,'exprMatrix.bin',index[name[:-4]])
    fields = {v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    def read(f):
        return np.frombuffer(gzip.decompress((cache/(f+'.gz')).read_bytes()),fields[f]['arrType'].lower())
    def names(f):
        return [s for s,n in fields[f]['valCounts']]
    def match(f,s):
        return read(f)==names(f).index(s)
    groups = ['Wwox','Non_target','Safe_target']
    folds = []
    paired = []
    families = {}
    for pop,sel in [('PV',match('predicted_subclass','052 Pvalb Gaba') & match('neuron_type','GABA')),
                    ('otherI',~match('predicted_subclass','052 Pvalb Gaba') & match('neuron_type','GABA')),
                    ('E',match('neuron_type','Glut'))]:
        mask = sel & match('region_level2','Isocortex') & np.isin(read('gene_target'),[names('gene_target').index(g) for g in groups])
        if pop=='PV':
            shared=mask.copy()
        else:
            assert not (shared & mask).any()
            shared |= mask
    keep = shared
    tag = np.argmax(np.stack([match('gene_target',g)[keep] for g in groups]),axis=0)
    m = {k:read(k)[keep] for k in ('numRNAUMIs','batch','source','predicted_group','predicted_subclass','pct_mt','guideUMIs')}
    d=m['numRNAUMIs'].astype(float)
    info=animals(cache/'media-3.xlsx')
    lit=np.array([info[name][0] for name in names('source')])[m['source']]
    cols={}
    for manifest in ('receiver','reserve','reserve_meta','bridge'):
        genes=[line.split()[1][:-4] for line in Path(__file__).with_name(manifest+'.sha256').read_text().splitlines() if line.endswith('.bin')]
        if not genes:
            import hashlib
            for line in Path(__file__).with_name(manifest+'.sha256').read_text().splitlines():
                digest,name=line.split()
                assert hashlib.sha256((cache/name).read_bytes()).hexdigest()==digest
            continue
        labels,y=feature_columns(cache,keep,d,genes,manifest+'.sha256')
        assert labels==genes
        cols.update(dict(zip(labels,y.T)))
    for k,g in [('GCL','Gclc Gclm'),('synthesis','Gclc Gclm Gss'),('mito','Vdac1 Tomm20 Ndufs1 Cox4i1 Sdha')]:
        cols[k]=sum(cols[j] for j in g.split())
    keys=list(cols)
    y=np.stack(list(cols.values()),axis=1)
    pv=match('predicted_subclass','052 Pvalb Gaba')[keep]
    inh=match('neuron_type','GABA')[keep]
    for pop,sel in [('PV',pv&inh),('otherI',inh&~pv),('E',~inh)]:
        for extra in ('','guideUMIs','pct_mt'):
            a=tag[sel]
            sub={k:v[sel] for k,v in m.items()}
            _,_,wt=weights(a,sub,d[sel],5,extra)
            raw=y[sel]
            value=raw*1e6/d[sel,None]
            h=round(wt.sum()/3)
            assert np.allclose(np.bincount(a,weights=wt),h)
            mean=np.stack([wt[a==j]@value[a==j]/h for j in range(3)])
            label=extra or 'standard'
            for i,k in enumerate(keys):
                if min(mean[:,i])<=0:
                    continue
                ratios=mean[0,i]/mean[1:,i]
                ref=keys.index('mito')
                normalized=ratios/(mean[0,ref]/mean[1:,ref])
                folds.append([pop,label,h,k,raw[(wt>0)&(a==0),i].sum(),*mean[:,i],*ratios,*normalized])
            for unit,u in [('mouse',sub['source']),('litter',lit[sel])]:
                ids=np.unique(u[wt>0])
                n=np.array([wt[(u==i)&(a==0)].sum() for i in ids])
                x=np.array([[wt[(u==i)&(a==j)]@value[(u==i)&(a==j)] for j in range(3)] for i in ids])/n[:,None,None]
                if unit=="litter":
                    families[pop,label]=(ids,n,x)
                for g1,g2 in [('GCL','Ckmt1'),('GCL','Ckb'),('GCL','Nnt'),('Ckb','Slc12a5'),('Ckmt1','Slc12a5'),('Slc25a39','GCL'),('Slc25a39','Ckmt1')]:
                    for j,ctrl in [(1,'nt'),(2,'safe'),(None,'both')]:
                        col=[keys.index(g1),keys.index(g2)]
                        delta=x[:,0,col]- (x[:,j,col] if j else x[:,1:,:].mean(1)[:,col])
                        low=delta<0
                        joint=low.all(1)
                        # Descriptive co-occurrence under random reassignment of fixed sign margins.
                        from math import comb
                        t=len(n)
                        b,c=map(int,low.sum(0))
                        prob=sum(comb(b,z)*comb(t-b,c-z) for z in range(joint.sum(),min(b,c)+1) if c-z<=t-b)/comb(t,c)
                        paired.append([pop,label,unit,g1,g2,ctrl,t,b,c,joint.sum(),b*c/t,prob,n[joint].sum()/h,*delta.mean(0),*(delta==0).sum(0)])
    diffs=[]
    for (pop,label),(ids,n,x) in families.items():
        if pop!='PV':
            continue
        for other in ['otherI','E']:
            ids2,n2,x2=families[other,label]
            common,i,j=np.intersect1d(ids,ids2,return_indices=True)
            w=np.minimum(n[i],n2[j])
            signs=np.array(list(product([-1,1],repeat=len(w))))
            for t,arm in [(1,'nt'),(2,'safe')]:
                delta=(x[i,0]-x[i,t])-(x2[j,0]-x2[j,t])
                flips=signs@(delta*w[:,None])/w.sum()
                for g in ['GCL','Ckmt1','Ckb','Gpx1','Slc25a39','Slc12a5','Wwox','Sod2']:
                    k=keys.index(g)
                    diffs.append([label,other,arm,g,w.sum(),flips[-1,k],(delta[:,k]<0).sum(),
                        (abs(flips[:,k])>=abs(flips[-1,k])-1e-8).sum(),len(signs)])
    save(out/'bridge_diff.tsv','adjustment comparator control gene weight contrast_cpm lower_litters sign_extreme assignments',diffs)
    save(out/'bridge_classes.tsv','class adjustment weight feature guide_umi guide nt safe fold_nt fold_safe mito_nt mito_safe',folds)
    save(out/'bridge_pairs.tsv','class adjustment unit first second reference n lower_first lower_second both expected fixed_margin_tail weight_share mean_delta_first mean_delta_second ties_first ties_second',paired)


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
