"""Public aggregate RNA sensitivity analysis. No estimate of FAD concentration or flux."""
import csv
import gzip
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys
import numpy as np
from handling import wwox
from shuttle import GROUPS

MAS = GROUPS['MAS']
CLIENTS = GROUPS['FAD_users']
NEURAL = GROUPS['neuronal']
GENES = ['GPD2', *MAS, *CLIENTS, *NEURAL, 'RFK', 'FLAD1', 'SLC25A32', 'MCU']
INPUTS = {
    'GSE215425_processed_data.csv.gz': 'd654f6bdd2a4ac5b3e24741f16962503a711575c72aa92a2c729a7a0cf04c18c',
    'GSE171191_normalized_counts.tsv.gz': '8c471deb82d3e54014e81012c3eadea667fd930c00ad81dcb2a4dced51cfde14',
    'GSE264537_raw_counts.csv.gz': '3a5130059b95cd5b81da8e75d96f0753b328b6595f66223fe03eb999e1ef107d',
}


def comparators(folder):
    # GSE171191 sample titles. Match the first token of each title to the count header.
    with gzip.open(folder / list(INPUTS)[1], 'rt') as f:
        reader = csv.reader(f, delimiter='\t')
        ids = next(reader)[2:]
        expected = {f'{i}{"H" if i <= 12 else "C"}_S{i}' for i in range(1, 25)}
        assert len(set(ids)) == len(ids) == 23 and expected - set(ids) == {'19C_S19'}
        data = {}
        for r in reader:
            key = r[0].upper()
            if key in GENES:
                assert key not in data
                data[key] = np.asarray(r[2:], float)
    for region, offset in [('HPC', 0), ('CTX', 12)]:
        het, rec, wt = [[j for j, v in enumerate(ids) if offset+k < int(v.split('_S')[1]) <= offset+k+4]
                        for k in (0, 4, 8)]
        for label, groups in [('het_vs_WT', (wt, het)), ('rec_vs_het', (het, rec)), ('rec_vs_WT', (wt, rec))]:
            yield 'Scn1a_'+region+'_'+label, 'original', data, groups, None
    with gzip.open(folder / list(INPUTS)[2], 'rt') as f:
        reader = csv.reader(f)
        groups = [v.split('.', 1)[1] for v in next(reader)[1:-1]]
        counts = {}
        total = np.zeros(16)
        for r in reader:
            row = np.asarray(r[1:-1], float)
            assert np.isfinite(row).all() and (row >= 0).all()
            total += row
            key = r[-1].upper()
            if key in GENES:
                assert key not in counts
                counts[key] = row
        data = {g: 1e6*row/total for g, row in counts.items()}
    for diet in ('SD', 'KD'):
        arms = [[i for i, g in enumerate(groups) if g == x+'.'+diet] for x in ('WT', 'KO')]
        assert list(map(len, arms)) == [4, 4]
        yield 'Kcna1_'+diet, 'original', data, arms, None


def analyze(data, arms, sex):
    a, b = arms
    def delta(v, i=None, j=None):
        def avg(indices, omit):
            keep = [k for k in indices if k != omit]
            if sex is None:
                return np.mean(v[keep])
            bins = [[k for k in keep if sex[k] == s] for s in ('M', 'F')]
            return np.mean([np.mean(v[r]) for r in bins]) if all(bins) else np.nan
        return avg(b, j) - avg(a, i)

    def summaries(v):
        pairs = [delta(v, i, j) for i, j in product(a,b)]
        valid = [e for e in pairs if np.isfinite(e)]
        single = [delta(v, i, None) for i in a] + [delta(v, None, j) for j in b]
        assert valid and np.isfinite(delta(v))
        return delta(v), np.nanmin(single), np.nanmax(single), min(valid), max(valid), len(valid)

    log = {g: np.log2(1+data[g]) for g in GENES}
    def diff(markers, x):
        return x['GPD2'] - np.mean([x[g] for g in markers], axis=0)
    for g in ['GPD2', *CLIENTS, 'RFK', 'FLAD1', 'SLC25A32', 'MCU']:
        yield (g, *summaries(log[g]), None, None, None)
    panels = [('MAS', MAS), ('clients', CLIENTS), ('neural', NEURAL)]
    for key, group in panels + [(g,[g]) for g in CLIENTS]:
        one = [delta(log['GPD2']-log[g]) for g in group]
        exact = None
        if all((data[g][a+b] > 0).all() for g in ['GPD2', *group]):
            plain = {g: np.log2(np.where(data[g]>0,data[g],1.)) for g in ['GPD2', *group]}
            exact = delta(diff(group, plain))
        yield 'GPD2_vs_'+key, *summaries(diff(group, log)), min(one), max(one), exact


def main(files, other):
    src = files / 'deepening_downloads/gse215425'
    for k, (name, digest) in enumerate(INPUTS.items()):
        assert sha256(((src if k == 0 else other)/name).read_bytes()).hexdigest() == digest
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow('model weighting ref_n test_n measure delta single_min single_max pair_min pair_max valid_pairs marker_min marker_max no_offset'.split())
    for sources in (wwox(files, src), comparators(other)):
        for name, mode, data, arms, sex in sources:
            if mode not in ('original','equal_sex'):
                continue
            assert not set(arms[0]) & set(arms[1])
            for row in analyze(data, arms, sex):
                out.writerow([name,mode,*map(len,arms)]+[
                    'NA' if v is None else f'{v:.5f}' if isinstance(v,float) else v for v in row])


if __name__ == '__main__':
    main(*map(Path,sys.argv[1:]))
