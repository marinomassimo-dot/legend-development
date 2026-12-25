"""Empirical specificity of a post hoc Ckb/Nadk2 contrast across the same mouse mosaic."""
import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path
import zlib
from mosaic import animals

PROBES = ['Wwox','Mecr','Dlat','Pdha1','Mpc1','Ndufs1','Slc12a5','Slc12a2','Atp1a3']
TARGETS = ['Ckb','Nadk2','Nadk',*PROBES]
HERE = Path(__file__).resolve().parent


def read(directory):
    import numpy as np
    for name in ['inputs','extra','chloride']:
        for line in (HERE/(name+'.sha256')).read_text().splitlines():
            digest,f = line.split()
            if hashlib.sha256((directory/f).read_bytes()).hexdigest()!=digest:
                raise ValueError(f'Check release for {f}')
    fields = {v['name']:v for v in json.loads((directory/'dataset.json').read_text())['metaFields']}

    def meta(name):
        with gzip.open(directory/(name+'.gz')) as stream:
            return np.frombuffer(stream.read(),fields[name]['arrType'].lower())

    def labels(name):
        return [s for s,n in fields[name]['valCounts']]

    names = labels('gene_target')
    assert names[:4]==['Unassigned','Multiple','Non_target','Safe_target']
    tag = meta('gene_target')
    glut = meta('neuron_type')==labels('neuron_type').index('Glut')
    hip = meta('region_level2')==labels('region_level2').index('HIP')
    keep = (tag>=2)&glut
    mouse = meta('source')[keep]
    families = animals(directory/'media-3.xlsx')
    lit = np.array([families[name][0] for name in labels('source')])[mouse]
    keys = [mouse]+[meta(k)[keep] for k in ['batch','predicted_group','region_level2','predicted_subclass']]
    fixed = np.unique(np.column_stack(keys), axis=0, return_inverse=True)[1].ravel()
    depth = meta('numRNAUMIs')[keep].astype(float)
    cols = []
    for gene in TARGETS:
        payload = zlib.decompress((directory/(gene+'.bin')).read_bytes())
        pos = 2+int.from_bytes(payload[:2],'little')
        assert payload[2:pos].decode()==gene
        raw = np.expm1(np.frombuffer(payload,'<f4',offset=pos)[keep].astype(float))*depth/1e4
        assert np.min(raw)>=0 and np.max(np.abs(raw-np.rint(raw)))<0.001
        cols.append(np.rint(raw))
    return names,tag[keep],hip[keep],fixed,depth,lit,np.column_stack(cols)


def screen(directory, inspect=None):
    import numpy as np
    names,arm,hip,key,depth,lit,x = read(directory)
    normalized = x*(1e4/depth[:,None])
    # Pooled count and detection checks for three transcripts use identical strata.
    if inspect is not None:
        normalized = np.column_stack((normalized,x[:,:3],x[:,:3]>0,np.ones(len(x))))
    for region,mask in [('hip',hip),('other',~hip)]:
        order = np.flatnonzero(mask)
        order = order[np.argsort(arm[order],kind='stable')]
        byarm = np.split(order,np.cumsum(np.bincount(arm[order],minlength=len(names)))[:-1])
        controls = np.concatenate(byarm[2:4])
        cache = {}
        for label in range(4,len(names)):
            if region=='other' and names[label] not in PROBES:
                continue
            guide = byarm[label]
            if not len(guide):
                continue
            cuts = np.quantile(depth[np.r_[guide,controls]],np.arange(1,5)/5)
            # Cache control-only means, keyed by the observed integer-depth band assignment.
            token = tuple(np.floor(cuts))
            if token not in cache:
                means = []
                for pool in byarm[2:4]:
                    b = key[pool]*5+np.searchsorted(cuts,depth[pool])
                    u,ix,freq = np.unique(b,return_inverse=True,return_counts=True)
                    sums = np.zeros((len(u),normalized.shape[1]))
                    np.add.at(sums,ix.ravel(),normalized[pool])
                    means.append((u,freq,sums/freq[:,None]))
                if len(cache)>24:
                    cache.clear()
                cache[token]=means
            bins = key[guide]*5+np.searchsorted(cuts,depth[guide])
            u,k,freq=np.unique(bins,return_inverse=True,return_counts=True)
            k=k.ravel()
            weight = freq.copy()
            ref = []
            for labels,n,means in cache[token]:
                ix = np.minimum(np.searchsorted(labels,u),len(labels)-1)
                weight = np.minimum(weight,np.where(labels[ix]==u,n[ix],0))
                ref.append(means[ix])
            if not weight.sum():
                continue
            active = guide[weight[k]>0]
            vals = (normalized[guide]*(weight[k]/freq[k])[:,None]).sum(0)
            control = [(v*weight[:,None]).sum(0) for v in ref]
            if inspect is not None and region=='hip' and 75<=weight.sum()<=125:
                fid = lit[guide]
                grouped = []
                for a in range(3):
                    if a==0:
                        chunk = normalized[guide]*(weight[k]/freq[k])[:,None]
                    else:
                        chunk = ref[a-1][k]*(weight[k]/freq[k])[:,None]
                    grouped.append(np.column_stack([np.bincount(fid,weights=v,minlength=lit.max()+1)
                                                    for v in chunk.T]))
                inspect(names[label],int(weight.sum()),len(set(lit[active])),np.array(grouped))
            def folds(v):
                return np.divide(vals,v,out=np.full_like(v,np.nan),where=v>0)
            a,b = map(folds,control)
            j = TARGETS.index(names[label]) if names[label] in PROBES else None
            def ratio(v):
                return v[0]/v[1] if v[1]>0 else np.nan
            raw = x[active].sum(0)
            yield [region,names[label],len(guide),weight.sum(),len(set(lit[active])),int(raw[0]),int(raw[1]),
                   a[0],a[1],b[0],b[1],ratio(a),ratio(b),a[j] if j else np.nan,b[j] if j else np.nan]


if __name__ == '__main__':
    import math
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs',type=Path)
    parser.add_argument('out',type=Path)
    args = parser.parse_args()
    all_rows = list(screen(args.inputs))
    with (args.out/'probes.tsv').open('w',newline='') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow('region guide assigned weight litters Ckb_umi Nadk2_umi Ckb_NT Nadk2_NT Ckb_safe Nadk2_safe ratio_NT ratio_safe self_NT self_safe'.split())
        for row in all_rows:
            if row[1] in PROBES:
                writer.writerow([*row[:7],*[f'{x:.5f}' if math.isfinite(x) else 'NA' for x in row[7:]]])
    with (args.out/'specificity.tsv').open('w',newline='') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow('fraction_below_above total_on_support same_litters estimable eligible up_both extreme_nt extreme_safe extreme_both both_components'.split())
        ref = next(x for x in all_rows if x[:2]==['hip','Wwox'])
        rows = [x for x in all_rows if x[0]=='hip' and x[1]!='Wwox']
        same = [x for x in rows if x[4]==ref[4]]
        usable = [x for x in same if all(math.isfinite(z) and z>0 for z in x[7:13])]
        for width in [.25,.5]:
            use = [x for x in usable if abs(x[3]-ref[3])<=width*ref[3]]
            writer.writerow([width,len(rows),len(same),len(usable),len(use),
                             sum(x[11]>1 and x[12]>1 for x in use),
                             sum(x[11]>=ref[11] for x in use),sum(x[12]>=ref[12] for x in use),
                             sum(x[11]>=ref[11] and x[12]>=ref[12] for x in use),
                             sum(all(x[j]>=ref[j] and x[j+1]<=ref[j+1] for j in (7,9)) for x in use)])
