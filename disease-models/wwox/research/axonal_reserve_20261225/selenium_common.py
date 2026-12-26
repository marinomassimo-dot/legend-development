"""Reweight public Wwox, safe and nontargeting nuclei. Output aggregate contrasts only."""
from pathlib import Path
import sys
import gzip
import json
import numpy as np
from resolution import feature_columns
from mosaic import animals
from pv_transfer import save
from fetch import get


def run(cache, out):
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
    groups = ['Wwox','Non_target','Safe_target','Lrp8','Gclc','Gclm','Slc12a5','Acsl4']
    shared=(match('predicted_subclass','052 Pvalb Gaba') & match('neuron_type','GABA')
            & match('region_level2','Isocortex') & np.isin(read('gene_target'),[names('gene_target').index(g) for g in groups]))
    keep = shared
    tag = np.argmax(np.stack([match('gene_target',g)[keep] for g in groups]),axis=0)
    m = {k:read(k)[keep] for k in ('numRNAUMIs','batch','source','predicted_group','predicted_subclass','pct_mt','guideUMIs')}
    d=m['numRNAUMIs'].astype(float)
    info=animals(cache/'media-3.xlsx')
    lit=np.array([info[name][0] for name in names('source')])[m['source']]
    genes=['Gpx1','Wwox','Gclc','Gclm','Slc12a5','Lrp8','Acsl4','Selenow']
    manifest=Path(__file__).with_name('selenium.sha256')
    panel=[line.split()[1][:-4] for line in manifest.read_text().splitlines()]
    labels,y=feature_columns(cache,keep,d,panel,manifest.name)
    y=y[:,[labels.index(g) for g in genes]]
    rows=[]
    for j in range(3,len(groups)):
        sel=(tag<3)|(tag==j)
        a=np.minimum(tag[sel],3)
        for depth in [1,3,5]:
            bins=np.searchsorted(np.quantile(d[sel],np.arange(1,depth)/depth),d[sel])
            codes=[m[k][sel] for k in ('source','batch','predicted_group','predicted_subclass')]
            k=np.unique(np.column_stack(codes+[bins]),axis=0,return_inverse=True)[1].ravel()
            count=np.bincount(k*4+a,minlength=4*(k.max()+1)).reshape(-1,4)
            wt=count.min(1)[k]/count[k,a]
            h=count.min(1).sum()
            assert h and np.allclose(np.bincount(a,weights=wt),h)
            u=lit[sel]
            ids=np.unique(u[wt>0])
            v=wt[:,None]*y[sel]*1.e6/d[sel,None]
            x=np.array([[v[(u==i)&(a==t)].sum(0) for t in range(4)] for i in ids])
            for i,g in enumerate(genes):
                totals=x[:,:,i].sum(0)
                c=totals[1:3].mean()
                both=x[:,0,i]-x[:,3,i]
                denom=totals[3]-x[:,3,i]
                loo=(totals[0]-x[:,0,i])/denom if denom.min()>0 else None
                raw=[y[sel][:,i][(wt>0)&(a==q)].sum() for q in (0,3)]
                rows.append([groups[j],depth,h,g,len(ids),*raw,*(totals/h),totals[0]/c if c else 'NA',totals[3]/c if c else 'NA',
                             (both<0).sum(),(both==0).sum(),min(loo) if loo is not None else 'NA',max(loo) if loo is not None else 'NA'])
    save(out/'selenium_common.tsv','rival depth_bins weight gene litters Wwox_umi rival_umi Wwox nt safe rival_cpm Wwox_fold rival_fold Wwox_lower ties omit_min_ratio omit_max_ratio',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
