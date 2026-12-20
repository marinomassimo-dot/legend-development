"""Public processed GSE5140 and GPL1261, one exposure contrast. No participant rows."""
import csv
import gzip
from collections import defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import sys
import numpy as np

PANELS = {
    'MAS': 'GOT1 GOT2 MDH1 MDH2 SLC25A11 SLC25A12'.split(),
    'mitochondria': 'CS VDAC1 TOMM20 COX4I1 ATP5F1A'.split(),
    'FAD_users': 'SDHA ETFDH DLD GSR'.split(),
}


def lines(path, digest):
    assert sha256(path.read_bytes()).hexdigest() == digest
    with gzip.open(path, 'rt', encoding='latin1') as f:
        yield from csv.reader(f, delimiter='\t', quoting=csv.QUOTE_MINIMAL)


def load(path):
    probes = defaultdict(list)
    for row in lines(path/'GPL1261.annot.gz', '394c103cf4ca99500d06369e4fb2b9b9bffc2c10fd3cbeb0b0d64c51c3fc95f8'):
        if len(row) >= 4 and row[2] and '///' not in row[2]:
            gene = row[2].upper()
            probes['ATP5F1A' if gene == 'ATP5A1' else gene].append(row[0])
    data = {}
    for row in lines(path/'GSE5140_series_matrix.txt.gz', 'f3b18683812105079038071a580edbc0a73c2528b36398cbfc1b0e44be4c8cd7'):
        if not row:
            continue
        if row[0] == '!Sample_title':
            titles = row[1:]
        elif row[0] == '!Sample_geo_accession':
            arm = dict(zip(row[1:], titles, strict=True))
        elif row[0] == 'ID_REF':
            assert len(arm) == len(set(row[1:])) == 13
            exposed = np.array([arm[s].startswith('Creatine-treated,') for s in row[1:]])
            assert exposed.sum() == 6 and sum(t.startswith('Untreated,') for t in arm.values()) == 7
        elif row[0].endswith('_at'):
            assert row[0] not in data and len(row) == 14
            data[row[0]] = np.array(row[1:], dtype=float)
    return data, probes, exposed


def main(folder):
    data, probes, exposed = load(folder)
    genes = ['GPD2', 'GPD1', 'RFK', 'FLAD1'] + sum(PANELS.values(), [])
    effects = {}
    for gene in genes:
        assert probes[gene], gene
        values = np.stack([data[p] for p in probes[gene]])
        assert np.isfinite(values).all() and (values >= 0).all()
        effects[gene] = np.log2(1 + np.median(values, axis=0))
    assert len(probes['GPD2']) == 4 and '1417434_at' in probes['GPD2']
    for p in sorted(probes['GPD2']):
        effects[p] = np.log2(1 + data[p])
    for key, panel in PANELS.items():
        ref = np.mean([effects[g] for g in panel], axis=0)
        for tag in ('GPD2', '1417434_at'):
            effects[tag+'_vs_'+key] = effects[tag]-ref
    allocation = np.zeros((1716, 13), dtype=bool)
    for i, a in enumerate(combinations(range(13), 6)):
        allocation[i, list(a)] = True
    assert (allocation.sum(axis=1) == 6).all()
    out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    out.writerow('feature probe_sets treated_n control_n shift_log2p1 omit_min omit_max abs_as_extreme allocations'.split())
    for name, vec in effects.items():
        diff = vec[exposed].mean()-vec[~exposed].mean()
        drop = [vec[exposed & (np.arange(13) != j)].mean()-vec[~exposed & (np.arange(13) != j)].mean()
                for j in range(13)]
        null = (allocation/6 - (~allocation)/7) @ vec
        tail = int(np.sum(np.abs(null) >= abs(diff)-1e-10))
        n = len(probes[name]) if name in genes else (1 if name in data else 'NA')
        out.writerow([name, n, 6, 7, f'{diff:.5f}', f'{min(drop):.5f}', f'{max(drop):.5f}', tail, len(null)])


if __name__ == '__main__':
    main(Path(sys.argv[1]))
