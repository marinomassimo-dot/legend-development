"""Re-estimate guide contrasts and distinguish marker filtering from loss of common support."""
from pathlib import Path
import gzip
import json
import sys
import numpy as np
from resolution import feature_columns
from mosaic import animals
from pv_transfer import save
from idh1 import weights
from fetch import get


def run(cache, out):
    index = json.loads((cache/'index.json').read_text())
    fields = {v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}

    def read(f):
        return np.frombuffer(gzip.decompress((cache/(f+'.gz')).read_bytes()),fields[f]['arrType'].lower())

    def names(f):
        return [s for s,n in fields[f]['valCounts']]

    arms=['Wwox','Gclm','Gclc','Pgk1','Non_target','Safe_target']
    target=read('gene_target')
    region=read('region_level2')==names('region_level2').index('Isocortex')
    pv=read('predicted_subclass')==names('predicted_subclass').index('052 Pvalb Gaba')
    gaba=read('neuron_type')==names('neuron_type').index('GABA')
    selected=region & pv & gaba & np.isin(target,[names('gene_target').index(g) for g in arms])
    t=target[selected]
    meta={k:read(k)[selected] for k in ('numRNAUMIs','batch','source','predicted_group','predicted_subclass')}
    d=meta['numRNAUMIs'].astype(float)
    info=animals(cache/'media-3.xlsx')
    lit=np.array([info[name][0] for name in names('source')])[meta['source']]
    cols={}
    for manifest in ('cycle55.sha256','cycle56.sha256'):
        genes=[]
        for line in Path(__file__).with_name(manifest).read_text().splitlines():
            name=line.split()[1]
            get(cache,name,'exprMatrix.bin',index[name[:-4]])
            genes.append(name[:-4])
        labels,y=feature_columns(cache,selected,d,genes,manifest)
        cols.update(dict(zip(labels,y.T)))
    markers='Aldh1l1 Aqp4 Slc1a3 Mbp Plp1 C1qa Apoe Hbb-bs'.split()
    n=sum(cols[g]>0 for g in markers)
    genes='Wwox Pvalb Acan Bcan Hapln1 Adamtsl3 Timp1 Timp2 Mmp2 Mmp9 Has3 Hapln4 Tnr Ncan Gclm Gclc Gpx1 Pgk1 Pfkp Slc23a2 Slc16a7 Gabra1 Gphn Nlgn2'.split()
    y=np.stack([cols[g] for g in genes],axis=1)
    contrasts=[]
    for arm in arms[:-2]:
        tag=np.stack([t==names('gene_target').index(g) for g in [arm,*arms[-2:]]])
        use=tag.any(0)
        a=tag[:,use].argmax(0)
        m={k:v[use] for k,v in meta.items()}
        k,ct,w=weights(a,m,d[use],5,None)
        for label,valid in [('all',n>=0),('lt2',n<2),('none',n==0)]:
            v=valid[use]
            counts=np.bincount(k[v]*3+a[v],minlength=ct.size).reshape(-1,3)
            h=counts.min(1)
            # Same original depth cut points. Reweight all nuclei to the retained
            # stratum mass before comparing with marker-negative nuclei only.
            for sample in ['same_strata','filtered'] if label!='all' else ['original']:
                keep=v if sample=='filtered' else np.ones(len(a),bool)
                denom=counts if sample=='filtered' else ct
                wt=np.zeros(len(a))
                wt[keep]=h[k[keep]]/denom[k[keep],a[keep]]
                assert np.allclose(np.bincount(a,weights=wt),h.sum())
                if h.sum()<5:
                    continue
                x=y[use]*1e6*wt[:,None]/d[use,None]
                units=lit[use]
                ids=np.unique(units[wt>0])
                total=np.array([[x[(units==i)&(a==j)].sum(0) for j in range(3)] for i in ids])
                for i,g in enumerate(genes):
                    raw=y[use][(wt>0)&(a==0),i].sum()
                    z=total[:,:,i]
                    ref=z[:,1:].mean(1)
                    loo=(z[:,0].sum()-z[:,0])/(ref.sum()-ref) if ref.sum()>max(ref) else None
                    contrasts.append([arm,label,sample,h.sum(),g,raw,len(ids),*list(z.sum(0)/h.sum()),
                                      z[:,0].sum()/ref.sum() if ref.sum() else 'NA',
                                      min(loo) if loo is not None else 'NA',max(loo) if loo is not None else 'NA'])
    save(out/'cycle56_support.tsv','target screen sample weight gene guide_umi litters guide nt safe fold omit_min omit_max',contrasts)


if __name__=='__main__':
    run(Path(sys.argv[1]),Path(sys.argv[2]))
