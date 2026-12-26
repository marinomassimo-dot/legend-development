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
    for line in Path(__file__).with_name('cycle55.sha256').read_text().splitlines():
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
    panel=[line.split()[1][:-4] for line in Path(__file__).with_name('cycle55.sha256').read_text().splitlines()]
    labels,y=feature_columns(cache,keep,d,panel,'cycle55.sha256')
    assert labels==panel
    cols=dict(zip(labels,y.T))
    for k,g in [('GCL','Gclc Gclm'),('PPP','G6pdx Pgd'),('syn','Gabra1 Gabrb3 Gphn Nlgn2')]:
        cols[k]=sum(cols[j] for j in g.split())
    mixed=sum(cols[k]>0 for k in 'Aldh1l1 Aqp4 Slc1a3 Mbp Plp1 C1qa Apoe Hbb-bs'.split())
    keys=list(cols)
    y=np.stack([cols[j] for j in keys],axis=1)
    pv=match('predicted_subclass','052 Pvalb Gaba')[keep]
    inh=match('neuron_type','GABA')[keep]
    for pop,sel in [('PV',pv&inh),('otherI',inh&~pv),('E',~inh)]:
        if target!='Wwox' and pop!='PV':
            continue
        for label,valid in [('all',d>0),('lt2',mixed<2),('none',mixed==0),('marker',cols['Pvalb']>0)]:
            use=sel & valid
            if label=='marker' and pop!='PV':
                continue
            a=tag[use]
            sub={k:v[use] for k,v in m.items()}
            _,_,wt=weights(a,sub,d[use],5,None)
            h=round(wt.sum()/3)
            if h<5:
                continue
            raw=y[use]
            value=raw*1e6/d[use,None]
            mean=np.stack([wt[a==j]@value[a==j]/h for j in range(3)])
            for i,k in enumerate(keys):
                if min(mean[:,i])<=0:
                    continue
                folds.append([target,pop,label,h,k,raw[(wt>0)&(a==0),i].sum(),*mean[:,i],*(mean[0,i]/mean[1:,i])])
            for unit,u in [('mouse',sub['source']),('litter',lit[use])]:
                ids=np.unique(u[wt>0])
                totals=np.array([[wt[(u==i)&(a==j)]@value[(u==i)&(a==j)] for j in range(3)] for i in ids])
                for one,two in [('Gclm','Gpx1'),('Gclc','Gpx1'),('GCL','Gpx1'),('GCL','Slc23a2'),('Gpx1','Slc23a2'),('Gpx1','Lpcat3'),('Gpx1','Acan'),('Gpx1','Pgk1'),('Gpx1','syn'),('Pgk1','syn'),('Pgk1','PPP')]:
                    for j,ctrl in [(1,'nt'),(2,'safe'),(None,'both')]:
                        ref=totals[:,j] if j else totals[:,1:].mean(1)
                        q=(totals[:,0]-ref)[:,[keys.index(one),keys.index(two)]]
                        both=(q<0).all(1)
                        n=len(ids)
                        b,c=(q<0).sum(0)
                        eligible=(q!=0).all(1)
                        v=q[eligible]
                        e=len(v)
                        sensitivity.append([target,pop,label,h,unit,one,two,ctrl,n,b,c,both.sum(),b*c/n,e,
                                            (v[:,0]<0).sum()*(v[:,1]<0).sum()/e if e else 'NA'])
    return folds,sensitivity


if __name__=='__main__':
    out=Path(sys.argv[2])
    a,b=[],[]
    for name in ['Wwox','Gclm','Slc12a5','Acsl4']:
        x,y=run(Path(sys.argv[1]),out,name)
        a.extend(x)
        b.extend(y)
    save(out/'cycle55_classes.tsv','target class filter weight feature guide_umi guide nt safe fold_nt fold_safe',a)
    save(out/'cycle55_pairs.tsv','target class filter weight unit first second control n lower_first lower_second both expected n_untied expected_untied',b)
