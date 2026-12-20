"""Descriptive GSE247339. Supply an extracted GEO folder and a family SOFT file."""
import csv
import gzip
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np

PANEL = 'TUBB3 MAP2 RBFOX3 SYN1 SNAP25'.split()


def labels(path):
    reader = gzip.open if path.suffix == '.gz' else open
    with reader(path, 'rt') as f:
        for line in f:
            if line.startswith('^SAMPLE = '):
                sample = line.strip().split()[-1]
                meta = {}
            if line.startswith('!Sample_title = '):
                title = line.strip().split(' = ', 1)[1].replace('21d,', ',21d,')
            if line.startswith('!Sample_characteristics_ch1 = '):
                key, value = line.strip().split(' = ', 1)[1].split(': ', 1)
                meta[key] = value
            if line.startswith('!Sample_platform_id'):
                yield sample, (meta['tissue'], meta['time point'], meta['treatment']), tuple(title.split(',')[:3])


def aggregate(folder, sample, digest):
    genes, = folder.glob(sample + '_*.genes.tsv.gz')
    matrix = Path(str(genes).replace('.genes.tsv.gz', '.matrix.mtx.gz'))
    for f in (genes, matrix):
        digest.update(sha256(f.read_bytes()).digest())
    with gzip.open(genes, 'rt') as f:
        names = [s.rstrip().split('\t')[1].upper() for s in f]
    with gzip.open(matrix) as f:
        assert f.readline().startswith(b'%%MatrixMarket matrix coordinate integer')
        rows, cells, entries = map(int, f.readline().split())
        a = np.fromstring(f.read().decode('ascii'), dtype=np.int32, sep=' ').reshape(-1, 3)
    assert rows == len(names) and len(a) == entries and a[:, 2].min() > 0
    x, y, value = a.T
    assert 1 <= x.min() <= x.max() <= rows and 1 <= y.min() <= y.max() <= cells

    def counts(gene=None):
        keep = slice(None)
        if gene:
            if names.count(gene) != 1:
                raise ValueError(f'{sample}: unresolved {gene}')
            keep = x == (names.index(gene) + 1)
        return np.bincount(y[keep] - 1, weights=value[keep], minlength=cells)

    total, target, partner = counts(), counts('GPD2'), counts('GPD1')
    marks = sum((counts(g) > 0).astype(int) for g in PANEL)
    for k in range(4):
        keep = marks >= k
        if not total[keep].sum():
            raise ValueError('Empty subset')
        yield [np.log2(1 + 1e6 * target[keep].sum() / total[keep].sum()),
               100 * (target[keep] > 0).mean(), keep.sum(), target[keep].sum(),
               np.log2(1 + 1e6 * partner[keep].sum() / total[keep].sum()), partner[keep].sum()]


def main(folder, meta):
    ids = list(labels(meta))
    assert len(ids) == len({x[0] for x in ids}) == 41
    arms = defaultdict(lambda: defaultdict(list))
    fingerprint = sha256()
    title_hash = sha256()
    for sample, key, title in sorted(ids):
        fingerprint.update(('|'.join((sample,) + key) + '\n').encode())
        title_hash.update(('|'.join((sample,) + title) + '\n').encode())
        file, = folder.glob(sample + '_*.genes.tsv.gz')
        label = file.name.split('_')[1]
        named = ('hippocampus' if label.lower().startswith('h') else 'cortex',
                 '21d' if '21d' in label else '24h' if '24' in label else '7d',
                 'T4' if 'T4' in label else 'sham' if 'Sham' in label else 'TBI')
        values = list(aggregate(folder, sample, fingerprint))
        assert key[1] == title[1] == named[1]
        if key[1] != '21d':
            assert key == title == named
            arms['agreed'][key].append(values)
        else:
            for field, group in zip(('characteristics', 'title', 'filename'), (key, title, named)):
                arms[field][group].append(values)
            if key == title == named:
                arms['agreed'][key].append(values)
    assert fingerprint.hexdigest() == '9a2824cda850ba92bc913474d47234ed67cb06de264ad868d29a3b74cd27d791'
    print('Archive fingerprint', fingerprint.hexdigest(), file=sys.stderr)
    assert title_hash.hexdigest() == '4dfe131bf2241a21f9f920d58cc9b1312252a9de5ea609f4dcf7b18b9ed90900'
    print('Title hash', title_hash.hexdigest(), file=sys.stderr)
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow('rule region time contrast min_markers n_a n_b min_cells min_gpd2_umi delta omit_min omit_max detection_pp min_gpd1_umi gpd1_delta'.split())
    for field, grouping in arms.items():
        for reg in ('cortex', 'hippocampus'):
            for time in ('24h', '7d', '21d'):
                if time != '21d' and field != 'agreed':
                    continue
                for first, second in [('T4', 'TBI')] + ([('TBI', 'sham')] if time == '21d' else []):
                    a, b = [np.array(grouping[reg, time, group]) for group in (first, second)]
                    if min(len(a), len(b)) < 2:
                        assert field == 'agreed' and time == '21d' and second == 'sham'
                        continue
                    diff = a.mean(0) - b.mean(0)
                    omits = np.stack([np.delete(a, i, 0).mean(0) - b.mean(0) for i in range(len(a))]
                                     + [a.mean(0) - np.delete(b, j, 0).mean(0) for j in range(len(b))])
                    for k, row in enumerate(diff):
                        lows = np.vstack([a, b])[:, k, 2:4].min(0)
                        out.writerow([field, reg, time, first + '-' + second, k, len(a), len(b), *map(int, lows),
                                      *[round(v, 4) for v in (row[0], omits[:, k, 0].min(), omits[:, k, 0].max(), row[1])],
                                      int(np.vstack([a, b])[:, k, 5].min()), round(row[4], 4)])


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:]))
