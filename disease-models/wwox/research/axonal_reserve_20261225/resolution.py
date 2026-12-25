"""Post hoc localization checks for the Wwox mosaic screen. See README for scope."""
import argparse
from pathlib import Path
import csv
import gzip
import json
import hashlib
import zlib
import mosaic
from extra_features import EXTRA


def feature_columns(directory, keep, depth, extra=EXTRA, manifest="extra.sha256"):
    import numpy as np
    for line in Path(__file__).with_name(manifest).read_text().splitlines():
        digest, name = line.split()
        if hashlib.sha256((directory/name).read_bytes()).hexdigest() != digest:
            raise ValueError(f'Source version mismatch for {name}')
    index = json.loads((directory/'index.json').read_text())
    genes = [name for name in extra if name in index]
    columns = []
    for gene in genes:
        b = zlib.decompress((directory/(gene+'.bin')).read_bytes())
        pos = 2 + int.from_bytes(b[:2], 'little')
        assert b[2:pos].decode() == gene
        log_values = np.frombuffer(b, '<f4', offset=pos)
        counts = np.expm1(log_values[keep].astype(float)) * depth / 10000
        assert np.min(counts) >= 0 and np.max(np.abs(counts - np.rint(counts))) < 0.001
        columns.append(np.rint(counts))
    return genes, np.column_stack(columns)


def rows(directory, callback=None, extra_genes=EXTRA, manifest="extra.sha256"):
    import numpy as np
    genes, guide, mice, litter, age, depth, kind, batch, counts, masks = mosaic.read(directory)
    meta = json.loads((directory/'dataset.json').read_text())
    fields = {m['name']: m for m in meta['metaFields']}

    def field(name):
        labels = [v for v, n in fields[name]['valCounts']]
        with gzip.open(directory/(name+'.gz')) as f:
            values = np.frombuffer(f.read(), fields[name]['arrType'].lower())
        assert np.array_equal(np.bincount(values), [n for s,n in fields[name]['valCounts']])
        return values, labels

    x, tags = field('gene_target')
    keep = np.isin(x, [tags.index(g) for g in ['Wwox', 'Non_target', 'Safe_target']])
    assert np.array_equal(x[keep] == tags.index('Wwox'), guide == 0)
    region = field('region_level2')[0][keep]
    subclass = field('predicted_subclass')[0][keep]
    extra, v = feature_columns(directory, keep, depth, extra_genes, manifest)
    names = genes + extra
    y = np.column_stack((counts, v))
    masks['other_glut'] = masks['glut'] & ~masks['hip_glut']
    for group, mask in masks.items():
        idx = np.flatnonzero(mask)
        for tag, bins, matched in [
            ('base', 10, [kind]), ('region', 5, [kind, region]),
            ('subclass', 5, [kind, region, subclass]), ('subclass_unbinned', 1, [kind, region, subclass])
        ]:
            bands = np.searchsorted(np.quantile(depth[idx], np.arange(1, bins)/bins), depth[idx])
            keys = np.column_stack([f[idx] for f in [mice, batch] + matched] + [bands])
            _, k = np.unique(keys, axis=0, return_inverse=True)
            k = k.ravel()
            sizes = np.bincount(k*3+guide[idx], minlength=3*(k.max()+1)).reshape(-1,3)
            low = sizes.min(1)
            use = low[k] > 0
            active = idx[use]
            w = low[k[use]]/sizes[k[use], guide[active]]
            assert np.allclose(np.bincount(guide[active], weights=w),low.sum())
            signal = y[active] * (1e4/depth[active,None])
            families, fid = np.unique(litter[active], return_inverse=True)
            totals = np.zeros((len(families), 3, len(names)))
            np.add.at(totals, (fid, guide[active]), signal*w[:,None])
            avg = totals.sum(0)/low.sum()
            if callback is not None:
                callback(group, tag, names, totals)
            ratio = mosaic.div(avg[0], avg[1])
            vs_safe = mosaic.div(avg[0], avg[2])
            raw = y[active[guide[active]==0]].sum(0)
            excluded = totals.sum(0)-totals
            omitted = mosaic.div(excluded[:,0], excluded[:,1])
            lower = (totals[:,0]<totals[:,1]).sum(0)
            ref = np.exp(np.mean(np.log([ratio[names.index(g)] for g in ['Sdha','Mdh2','Vdac1','Tomm20','Ndufs1']])))
            for j,g in enumerate(names):
                values = [ratio[j], vs_safe[j],ratio[j]/ref,omitted[:,j].min(),omitted[:,j].max()]
                yield [group, tag, g, low.sum(), len(np.unique(mice[active])), len(families), lower[j], int(raw[j]),
                       *['NA' if not np.isfinite(a) else round(float(a),5) for a in values]]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    args.output.mkdir(exist_ok=True, parents=True)
    with (args.output/'resolution.tsv').open('w') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow('group match gene weight mice litters lower_litters guide_umi guide_nt guide_safe mitochondrial_ref omit_low omit_high'.split())
        writer.writerows(rows(args.inputs))
