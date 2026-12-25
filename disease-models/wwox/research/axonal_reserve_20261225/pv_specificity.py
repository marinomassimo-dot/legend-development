"""Empirical background for a PV annotation shift and Npy signal in one mosaic data set."""
import argparse
import gzip
import json
import hashlib
from pathlib import Path
import zlib
import numpy as np
from mosaic import animals
from pv_transfer import save


def census(folder,out):
    for name in ['inputs','pv']:
        for row in Path(__file__).with_name(name+'.sha256').read_text().splitlines():
            digest,f=row.split()
            if hashlib.sha256((folder/f).read_bytes()).hexdigest()!=digest:
                raise ValueError(f'Check release for {f}')
    fields={m['name']:m for m in json.loads((folder/'dataset.json').read_text())['metaFields']}
    def get(name):
        with gzip.open(folder/(name+'.gz')) as stream:
            return np.frombuffer(stream.read(),fields[name]['arrType'].lower())
    def names(name):
        return [s for s,n in fields[name]['valCounts']]
    targets=names('gene_target')
    assert targets[:4]==['Unassigned','Multiple','Non_target','Safe_target']
    tag=get('gene_target')
    pick=(tag>=2)&(get('neuron_type')==names('neuron_type').index('GABA'))
    pick &= get('region_level2')==names('region_level2').index('Isocortex')
    tag=tag[pick]
    pv=get('predicted_group')[pick]==names('predicted_group').index('052 Pvalb Gaba')
    depth=get('numRNAUMIs')[pick].astype(float)
    source=get('source')[pick]
    batch=get('batch')[pick]
    lit=animals(folder/'media-3.xlsx')
    lit=np.array([lit[s][0] for s in names('source')])[source]
    cols=[]
    for gene in ['Pvalb','Npy']:
        raw=zlib.decompress((folder/(gene+'.bin')).read_bytes())
        pos=2+int.from_bytes(raw[:2],'little')
        assert raw[2:pos].decode()==gene
        count=np.expm1(np.frombuffer(raw,'<f4',offset=pos)[pick].astype(float))*depth/10000
        assert np.max(abs(count-count.round()))<.001
        cols.append(count.round())
    p,n=cols
    metrics=['label052','Pvalb','Npy','detect_Npy','Npy2plus','Npy_if_detected']
    signals=np.column_stack([pv,p/depth*1e4,n/depth*1e4,n>0,n>=2])
    report=[]
    for pop,mask in [('gaba',np.ones(len(tag),bool)),('pv',pv)]:
        for bins in [1,5,10]:
            selected=np.flatnonzero(mask)
            bands=np.searchsorted(np.quantile(depth[mask],np.arange(1,bins)/bins),depth[mask])
            _,grp=np.unique(np.column_stack([source[mask],batch[mask],bands]),axis=0,return_inverse=True)
            grp=grp.ravel()
            ordered=selected[np.argsort(tag[mask],kind='stable')]
            ind=np.searchsorted(tag[ordered], np.arange(len(targets)+1))
            group=np.full(len(tag),-1)
            group[selected]=grp
            sizes=np.zeros((4,grp.max()+1),int)
            ref=np.zeros((2,grp.max()+1,signals.shape[1]))
            for a in [2,3]:
                i=ordered[ind[a]:ind[a+1]]
                sizes[a]=np.bincount(group[i],minlength=grp.max()+1)
                np.add.at(ref[a-2],group[i],signals[i])
                ref[a-2]/=np.maximum(sizes[a,:,None],1)
            results={}
            for a in range(4,len(targets)):
                i=ordered[ind[a]:ind[a+1]]
                ids=group[i]
                counts=np.bincount(ids,minlength=grp.max()+1)
                weights=np.minimum(counts,sizes[2:].min(0))
                if weights.sum()==0:
                    continue
                common=weights[ids]>0
                ix=i[common]
                w=weights[ids]/counts[ids]
                value=np.vstack([w@signals[i],weights@ref])/weights.sum()
                assert np.isclose(w.sum(),weights.sum())
                with np.errstate(divide='ignore',invalid='ignore'):
                    value=np.column_stack([value,value[:,2]/value[:,3]])
                    ratio=value[0]/value[1:]
                results[a]=(weights.sum(),len(np.unique(lit[ix])),value,ratio,int((n[ix]>0).sum()),
                            int(n[ix].sum()),int(n[ix].max()))
            a=targets.index('Wwox')
            w,nl,av,x,npos,umi,peak=results[a]
            assert nl==8
            others=[row[3] for b,row in results.items() if b!=a and row[1]==nl and .75*w<=row[0]<=1.25*w]
            bg=np.stack(others)
            for k,metric in enumerate(metrics):
                if pop=='pv' and k==0:continue
                ok=np.all(np.isfinite(bg[:,:,k]),axis=1)
                below=np.all(bg[:,:,k]<=x[:,k]+1e-12,axis=1)
                above=np.all(bg[:,:,k]>=x[:,k]-1e-12,axis=1)
                report.append([pop,bins,w,metric,*av[:,k],*x[:,k],int((below&ok).sum()),
                               int((above&ok).sum()),int(ok.sum()),npos,umi,peak])
    save(out/'pv_specificity.tsv','population depth_bins weight measure guide nt safe guide_nt guide_safe below_both above_both peers guide_Npy_detected guide_Npy_total guide_Npy_peak',report)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    census(args.inputs,args.output)
