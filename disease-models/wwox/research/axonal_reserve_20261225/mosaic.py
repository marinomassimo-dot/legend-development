"""Sensitivity of targeted Wwox RNA comparisons in a postnatal mosaic mouse screen."""
import argparse
import csv
import gzip
import hashlib
from pathlib import Path
import xml.etree.ElementTree as ET
import zipfile
import zlib


def animals(path):
    with zipfile.ZipFile(path) as archive:
        strings = [''.join(x.itertext()) for x in ET.fromstring(archive.read('xl/sharedStrings.xml'))]
        sheet = ET.fromstring(archive.read('xl/worksheets/sheet1.xml'))
    result = {}
    for row in sheet.findall('.//{*}row')[2:]:
        data = {x.get('r')[0]: (strings[int(x.findtext('{*}v'))] if x.get('t') == 's'
                                 else x.findtext('{*}v')) for x in row}
        if (data.get('A') or '').isdigit():
            result['mouse' + data['A']] = (int(data['B']), data['D'], int(data['I']) - int(data['C']))
    return result


def read(directory):
    import numpy as np
    import json
    from fetch import GENES
    for line in Path(__file__).with_name('inputs.sha256').read_text().splitlines():
        digest, name = line.split()
        if hashlib.sha256((directory / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f'Source version mismatch for {name}')
    data = json.loads((directory / 'dataset.json').read_text())
    fields = {m['name']: m for m in data['metaFields']}

    def meta(name):
        field = fields[name]
        with gzip.open(directory / (name + '.gz')) as stream:
            v = np.frombuffer(stream.read(), dtype=field['arrType'].lower())
        assert len(v) == data['sampleCount']
        if 'valCounts' in field:
            assert np.array_equal(np.bincount(v), [n for s, n in field['valCounts']])
        return v

    def labels(name):
        return [s for s, n in fields[name]['valCounts']]

    arms = [labels('gene_target').index(g) for g in ('Wwox', 'Non_target', 'Safe_target')]
    code = meta('gene_target')
    keep = np.isin(code, arms)
    group = np.array([arms.index(int(x)) for x in code[keep]])
    mice = animals(directory / 'media-3.xlsx')
    source = meta('source')
    sex = np.array(labels('sex'))[meta('sex')]
    for j, name in enumerate(labels('source')):
        assert (sex[source == j] == mice[name][1]).all()
    mouse = source[keep]
    litter = np.array([mice[s][0] for s in labels('source')])[mouse]
    age = np.array([mice[s][2] for s in labels('source')])[mouse]
    depth = meta('numRNAUMIs')[keep].astype(float)
    cols = []
    for gene in GENES:
        content = zlib.decompress((directory / (gene + '.bin')).read_bytes())
        pos = 2 + int.from_bytes(content[:2], 'little')
        assert content[2:pos].decode() == gene
        values = np.frombuffer(content, '<f4', offset=pos)
        assert len(values) == data['sampleCount']
        counts = np.expm1(values[keep].astype(float)) * depth / 10000
        assert np.min(counts) >= 0 and np.max(np.abs(counts - np.rint(counts))) < 0.001
        cols.append(np.rint(counts))
    counts = np.column_stack(cols)
    neuron = meta('neuron_type')[keep]
    kind = meta('predicted_group')[keep]
    glut = neuron == labels('neuron_type').index('Glut')
    gaba = neuron == labels('neuron_type').index('GABA')
    hip = meta('region_level2')[keep] == labels('region_level2').index('HIP')
    pv = kind == labels('predicted_group').index('052 Pvalb Gaba')
    masks = dict(glut=glut, gaba=gaba, hip_glut=hip & glut, pv_group=pv & gaba)
    return GENES, group, mouse, litter, age, depth, kind, meta('batch')[keep], counts, masks


def div(x, y):
    import numpy as np
    return np.divide(x, y, out=np.full(np.broadcast(x, y).shape, np.nan), where=y != 0)


def analyze(directory, output):
    import numpy as np
    genes, arm, mouse, litter, age, depth, kind, batch, counts, masks = read(directory)
    table, checks = [], []
    for name, mask in masks.items():
        idx = np.flatnonzero(mask)
        for bins in (1, 5, 10):
            bands = np.searchsorted(np.quantile(depth[idx], np.arange(1, bins) / bins), depth[idx])
            keys = np.column_stack((mouse[idx], batch[idx], kind[idx], bands))
            _, k = np.unique(keys, axis=0, return_inverse=True)
            k = k.ravel()
            sizes = np.bincount(k * 3 + arm[idx], minlength=3*(k.max()+1)).reshape(-1, 3)
            # All three arms refer to identical strata. No extrapolation across mice.
            weight = np.min(sizes, axis=1)
            use = weight[k] > 0
            active = idx[use]
            w = weight[k[use]] / sizes[k[use], arm[active]]
            assert np.allclose(np.bincount(arm[active], weights=w), weight.sum())
            families, fid = np.unique(litter[active], return_inverse=True)
            rng = np.random.default_rng(20261225)
            samples = rng.multinomial(len(families), np.ones(len(families))/len(families), 4000)
            totals = np.zeros((len(families), 3, len(genes)+1))
            signal = counts[active] * (1e4 / depth[active, None])
            np.add.at(totals, (fid, arm[active]), np.column_stack((signal, depth[active]))*w[:, None])
            value = totals.sum(0)/weight.sum()
            assert len(np.unique(mouse[active])) > 1
            checks.append([name, bins, int((arm[idx] == 0).sum()), int(weight.sum()),
                           len(np.unique(mouse[active])), len(families), *np.round(value[:, -1], 1),
                           *[int(((arm[active] == i)).sum()) for i in range(3)]])
            for j, gene in enumerate(genes):
                groups = totals[:, :, j]
                boot = samples @ groups
                rem = groups.sum(0) - groups
                day = []
                for a in [37, 42]:
                    use_age = (age[active] == a)
                    sums = np.bincount(arm[active][use_age],
                                       weights=(w * signal[:, j])[use_age], minlength=3)
                    day.append(div(sums[0], sums[1]))
                t = value[:, j]
                ratios = div(boot[:, 0], boot[:, 1])
                jack = div(rem[:, 0], rem[:, 1])
                ci = np.quantile(ratios, [.025, .975]) if np.isfinite(ratios).all() else [np.nan]*2
                numbers = [*t, div(t[0],t[1]), div(t[0],t[2]), div(t[2],t[1]),
                           jack.min(), jack.max(), *ci, *day]
                table.append([name, bins, gene, int(counts[active[arm[active] == 0], j].sum()),
                              *['NA' if not np.isfinite(x) else round(float(x), 5) for x in numbers]])
    output.mkdir(exist_ok=True, parents=True)
    for fname, fields, rows in [
        ('support', 'group bins n_guide weight mice litters guide_depth nt_depth safe_depth on_guide on_nt on_safe', checks),
        ('mosaic', 'group bins gene guide_raw_UMI guide_cp10k nt_cp10k safe_cp10k guide_nt guide_safe safe_nt omit_low omit_high boot_low boot_high day37_nt day42_nt', table)
    ]:
        with (output / (fname+'.tsv')).open('w') as stream:
            writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
            writer.writerow(fields.split())
            writer.writerows(rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    analyze(args.inputs, args.output)
