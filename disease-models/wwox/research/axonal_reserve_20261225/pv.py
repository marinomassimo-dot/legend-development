"""Public postnatal mosaic. Keep annotation share separate from within-label RNA."""
import argparse
import csv
import gzip
import json
from pathlib import Path
import fetch
import mosaic
import resolution

PANEL = 'Pvalb Gad1 Gad2 Slc32a1 Sst Npy Kcnc1 Kcnc2 Gabra1 Gphn Acan'.split()


def census(cache, out):
    import numpy as np
    genes, arm, mice, litter, age, depth, kind, batch, counts, masks = mosaic.read(cache)
    fields = {m['name']: m for m in json.loads((cache/'dataset.json').read_text())['metaFields']}

    def meta(name):
        labels = [v for v, n in fields[name]['valCounts']]
        with gzip.open(cache/(name+'.gz')) as f:
            values = np.frombuffer(f.read(), fields[name]['arrType'].lower())
        assert np.array_equal(np.bincount(values), [n for s,n in fields[name]['valCounts']])
        return values, labels

    x, tags = meta('gene_target')
    keep = np.isin(x, [tags.index(g) for g in ('Wwox','Non_target','Safe_target')])
    area, areas = meta('region_level2')
    area = area[keep]
    sub, subs = meta('predicted_subclass')
    sub = sub[keep]
    extra, added = resolution.feature_columns(cache, keep, depth, PANEL, 'pv.sha256')
    assert extra == PANEL
    select = ['Wwox','Sarm1','Slc25a51','Nmnat2','Ckb','Nadk2']
    names = select + extra
    c = np.column_stack([counts[:,[genes.index(g) for g in select]], added])
    pv = masks['pv_group']
    pv_sub = np.isin(sub, [subs.index(s) for s in ('051 Pvalb chandelier Gaba','052 Pvalb Gaba')])
    assert len(arm) == len(area)
    rows = []
    for region in ['all', 'Isocortex', 'HIP']:
        mask = masks['gaba'].copy()
        if region != 'all':
            mask &= area == areas.index(region)
        for pop in ['all_gaba','group052','sub051_052']:
            idx = np.flatnonzero(mask & {'all_gaba': True, 'group052': pv, 'sub051_052': pv_sub}[pop])
            for bins in [1, 5, 10]:
                bands = np.searchsorted(np.quantile(depth[idx],np.arange(1,bins)/bins),depth[idx])
                keys = [mice[idx],batch[idx],area[idx],bands]
                if pop == 'sub051_052':
                    keys.append(sub[idx])
                _, k = np.unique(np.column_stack(keys),axis=0,return_inverse=True)
                k = k.ravel()
                size = np.bincount(3*k+arm[idx],minlength=3*(k.max()+1)).reshape(-1,3)
                weight = size.min(1)
                ok = weight[k]>0
                ix = idx[ok]
                if not len(ix):
                    raise ValueError(f'No support {region} {pop} {bins}')
                w = weight[k[ok]]/size[k[ok],arm[ix]]
                assert np.allclose(np.bincount(arm[ix],weights=w),weight.sum())
                families, fid = np.unique(litter[ix],return_inverse=True)
                support = [region,pop,bins,int((arm[idx]==0).sum()),int(weight.sum()),
                           len(np.unique(mice[ix])),len(families),*np.bincount(arm[ix])]
                signals = dict(zip(names,(c[ix]*(10000/depth[ix,None])).T))
                signals['Pvalb_detected'] = (signals['Pvalb']>0).astype(float)
                if pop == 'all_gaba':
                    signals.update(label052=pv[ix].astype(float),sub051_052=pv_sub[ix].astype(float))
                for label, signal in signals.items():
                    vals = np.zeros((len(families),3))
                    np.add.at(vals, (fid,arm[ix]),w*signal)
                    v = vals.sum(axis=0)/weight.sum()
                    drop = vals.sum(axis=0)-vals
                    ratios = mosaic.div(drop[:,0,None],drop[:,1:])
                    span = [j for z in ratios.T for j in (np.min(z),np.max(z))]
                    raw = c[ix[arm[ix]==0],names.index(label)].sum() if label in names else signal[arm[ix]==0].sum()
                    numbers = [*v,*mosaic.div(v[0],v[1:]),*span]
                    rows.append(support+[label,int(raw)]+[f'{q:.6f}' if np.isfinite(q) else 'NA' for q in numbers])
    with (out/'pv.tsv').open('w',newline='') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow(('region population depth_bins assigned_guide weight mice litters guide_n nt_n safe_n '
                         'measure raw_guide_umi_or_events guide nt safe guide_nt guide_safe omit_nt_min omit_nt_max '
                         'omit_safe_min omit_safe_max').split())
        writer.writerows(rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs',type=Path)
    parser.add_argument('output',type=Path,nargs='?',help='Omit to fetch and print the manifest only.')
    args = parser.parse_args()
    if args.output:
        census(args.inputs,args.output)
    else:
        lookup = json.loads((args.inputs/'index.json').read_text())
        for gene in PANEL:
            fetch.get(args.inputs,gene+'.bin','exprMatrix.bin',lookup[gene])
