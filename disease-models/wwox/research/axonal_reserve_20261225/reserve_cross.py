"""Public mouse mosaic guide strata. Shared support, litter sensitivity and specificity."""
from pathlib import Path
import gzip
import json
import sys
import numpy as np
from coupling import load
from resolution import feature_columns
from pv_transfer import save


def summarize(sel, name, arm, m, x, bins, out):
    d=m['numRNAUMIs'][sel].astype(float)
    a=arm[sel]
    depth=np.searchsorted(np.quantile(d,np.arange(1,bins)/bins),d)
    strata=np.c_[m['source'][sel],m['batch'][sel],m['predicted_subclass'][sel],depth]
    k=np.unique(strata,axis=0,return_inverse=True)[1].ravel()
    counts=np.bincount(3*k+a,minlength=3*(k.max()+1)).reshape(-1,3)
    w=counts.min(1)[k]/counts[k,a]
    if not w.sum():
        return
    assert np.allclose(np.bincount(a,weights=w),counts.min(1).sum())
    fam=m['lit'][sel]
    lit=np.unique(fam[w>0])
    rows=[name,bins,len(np.unique(m['source'][sel][w>0])),len(lit),counts.min(1).sum()]
    for gene,v in x.items():
        y=v[sel].astype(float)
        val=y*1e6/d if '+' not in gene else y
        by=np.array([[np.sum(w[(a==i)&(fam==j)]*val[(a==i)&(fam==j)]) for j in lit] for i in range(3)])
        mu=by.sum(1)/rows[-1]
        raw=[y[(a==i)&(w>0)].sum() for i in range(3)]
        stats=[]
        for i in (1,2):
            def ratio(s,t):
                return s/t if t>0 else 'NA'
            z=[ratio(by[0].sum()-s,by[i].sum()-t) for s,t in zip(by[0],by[i])]
            z=[v for v in z if v!='NA']
            stats.extend([ratio(mu[0],mu[i]),min(z,default='NA'),max(z,default='NA')])
        out.append(rows+[gene,*raw,*mu,*stats])


def main(cache,out):
    arm,cell,region,m,x=load(cache)
    fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    def isin(k,names):
        labels=[s for s,n in fields[k]['valCounts']]
        v=np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
        return np.isin(v,[labels.index(s) for s in names])
    keep=isin('gene_target',['Wwox','Non_target','Safe_target']) & isin('region_level2',['HIP','Isocortex']) & isin('neuron_type',['Glut','GABA'])
    genes=[line.split()[1][:-4] for line in Path(__file__).with_name('reserve.sha256').read_text().splitlines()]
    names,y=feature_columns(cache,keep,m['numRNAUMIs'].astype(float),genes,'reserve.sha256')
    assert names==genes
    x.update(dict(zip(names,y.T)))
    for pair in ['Slc6a8+Slc12a5','Slc6a8+Ckmt1','Slc6a8+Nampt','Slc6a8+Gclm','Slc6a8+Bdh1','Gclm+Gclc','Aifm2+Flad1']:
        g,h=pair.split('+')
        x[pair]=(x[g]>0)&(x[h]>0)
    rows=[]
    for reg,c in enumerate(('CTX','HIP')):
        for group,gate in [('Glut',cell==0),('GABA',cell==1),('PV052',(cell==1)&(m['predicted_subclass']==1))]:
            sel=(region==reg)&gate
            if sel.sum()==0:
                continue
            for b in (3,5,10):
                summarize(sel,c+'_'+group,arm,m,x,b,rows)
    save(out/'reserve_cross.tsv','group bins mice litters weight gene raw_w raw_nt raw_safe w nt safe w_nt nt_low nt_high w_safe safe_low safe_high',rows)


if __name__=='__main__':
    main(Path(sys.argv[1]),Path(sys.argv[2]))
