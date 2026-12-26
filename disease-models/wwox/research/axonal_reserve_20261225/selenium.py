"""Reweight public Wwox, safe and nontargeting nuclei. Output aggregate contrasts only."""
from pathlib import Path
import sys
import gzip
import json
import numpy as np
from resolution import feature_columns
from mosaic import animals
from pv_transfer import save
from idh1 import weights
from fetch import get


def run(cache, out, target):
    index = json.loads((cache/'index.json').read_text())
    for line in Path(__file__).with_name('selenium.sha256').read_text().splitlines():
        name = line.split()[1]
        get(cache,name,'exprMatrix.bin',index[name[:-4]])
    fields = {v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    def read(f):
        return np.frombuffer(gzip.decompress((cache/(f+'.gz')).read_bytes()),fields[f]['arrType'].lower())
    def names(f):
        return [s for s,n in fields[f]['valCounts']]
    def match(f,s):
        return read(f)==names(f).index(s)
    groups = [target,'Non_target','Safe_target']
    folds = []
    sensitivity=[]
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
    for manifest in ('receiver','reserve','reserve_meta','bridge','selenium'):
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
    for k,g in [('WX','Selenow Selenoh'),('insert','Pstk Sepsecs Secisbp2 Eefsec Sephs2'),('PRX','Prdx1 Prdx2 Prdx3 Prdx5 Prdx6'),('GCL','Gclc Gclm')]:
        cols[k]=sum(cols[j] for j in g.split())
    keys=[g for g in 'Wwox Gpx1 Lrp8 Gclc Gclm Selenop Selenow Selenoh Selenom Selenos Selenof Selenot Selenok Selenoi Txnrd1 Txnrd2 Scly Pstk Sepsecs Secisbp2 Eefsec Sephs2 Acsl4 Lpcat3 Aifm2 Gsr Cat Prdx1 Prdx2 Prdx3 Prdx6 Ckb Slc12a5 Pvalb Gad1 WX insert PRX GCL'.split() if g in cols]
    y=np.stack([cols[j] for j in keys],axis=1)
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
                folds.append([target,pop,label,h,k,raw[(wt>0)&(a==0),i].sum(),*mean[:,i],*ratios])
            if pop!='PV':
                continue
            u=lit[sel]
            ids=np.unique(u[wt>0])
            total=np.array([[wt[(u==i)&(a==j)]@value[(u==i)&(a==j)] for j in range(3)] for i in ids])
            for i,k in enumerate(keys):
                v=total[:,:,i]
                ref=v[:,1:].mean(1)
                if (ref.sum()-ref).min()<=0:
                    continue
                loo=(v[:,0].sum()-v[:,0])/(ref.sum()-ref)
                nd=[(wt[a==j]@(raw[a==j,i]>0)) for j in range(3)]
                sensitivity.append([target,label,k,len(ids),sum(v[:,0]<ref),sum(v[:,0]==ref),v[:,0].sum()/ref.sum(),min(loo),max(loo),*nd])
    return folds,sensitivity


if __name__=='__main__':
    out=Path(sys.argv[2])
    a,b=[],[]
    for name in ['Wwox','Lrp8','Gclc','Gclm','Acsl4','Slc12a5']:
        x,y=run(Path(sys.argv[1]),out,name)
        a.extend(x)
        b.extend(y)
    save(out/'selenium_classes.tsv','target class adjustment weight feature guide_umi guide nt safe fold_nt fold_safe',a)
    save(out/'selenium_litters.tsv','target adjustment feature litters lower ties fold omit_min omit_max detected_guide detected_nt detected_safe',b)
