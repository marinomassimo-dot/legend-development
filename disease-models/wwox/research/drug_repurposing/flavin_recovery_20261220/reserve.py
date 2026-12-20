"""Small sensitivity audit using the existing WWOX readers. No new read alignment."""
import csv
from itertools import islice
from pathlib import Path
import sys
import numpy as np
from handling import wwox, NEURONAL
from handling import nuclei
from isoforms import fasta, CODE

BASE = ['GAMT', 'GATM', 'SLC6A8', 'CKB', 'CKMT1']
MITO = ['TOMM20', 'VDAC1', 'CS', 'SDHA']
SYNAPSE = 'SNAP25 SYT1 SYP STX1A MAP2 NEFL RBFOX3'.split()
# Ensembl 99, zero-based coding start. Verify protein identity before counting windows.
STARTS = {'ENST00000413453.6': ('CKMT1A', 524), 'ENST00000434505.5': ('CKMT1A', 392),
          'ENST00000300283.10': ('CKMT1B', 392), 'ENST00000441322.5': ('CKMT1B', 360)}


def coding(reference):
    dna = {}
    seen = set()
    for header, seq in fasta(reference):
        tx = header.split()[0]
        if tx in STARTS:
            seen.add(tx)
            gene, start = STARTS[tx]
            assert 'gene_symbol:' + gene + ' ' in header
            s = seq[start:start+1251]
            assert len(s) == 1251 and s.startswith('ATG') and CODE[seq[start+1251:start+1254]] == '*'
            assert dna.setdefault(gene, s) == s
    assert seen == set(STARTS)
    a, b = dna['CKMT1A'], dna['CKMT1B']
    assert [CODE[a[j:j+3]] for j in range(0, 1251, 3)] == [CODE[b[j:j+3]] for j in range(0, 1251, 3)]
    diff = [i for i in range(len(a)) if a[i] != b[i]]
    print('nt', [i+1 for i in diff])
    print('total starts, distinct, two differences, percent distinct')
    for n in (31, 86):
        windows = [sum(i <= d < i+n for d in diff) for i in range(1251-n+1)]
        print(n, len(windows), sum(x > 0 for x in windows), windows.count(2),
              round(100 * sum(x > 0 for x in windows) / len(windows), 3))


def bulk(root):
    w = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    w.writerow('context marker reference_n ko_n delta omission_min omission_max log_no_offset neuronal synaptic mito'.split())
    for name, _, mat, (controls, ko), _ in islice(wwox(root, None), 5):
        def difference(vec, drop=None):
            def avg(ids):
                return vec[[j for j in ids if j != drop]].mean()
            return avg(ko) - avg(controls)

        def ref(panel):
            return np.mean([np.log2(1 + mat[g]) for g in panel], axis=0)

        panel = BASE[:]
        if name == 'organoid':
            panel.extend(['CKMT1A', 'CKMT1B'])
            mat = dict(mat, CKMT1=mat['CKMT1A'] + mat['CKMT1B'])
        for g in panel:
            v = np.log2(1 + mat[g])
            omissions = [difference(v, j) for j in controls+ko]
            raw = difference(np.log2(mat[g])) if np.all(mat[g] > 0) else None
            values = [difference(v), min(omissions), max(omissions), raw,
                      difference(v - ref(NEURONAL)), difference(v - ref(SYNAPSE)), difference(v - ref(MITO))]
            w.writerow([name, g, len(controls), len(ko), *[round(x, 5) if x is not None else 'NA' for x in values]])


def nuclear(root):
    # Keep both background comparisons returned by the shared reader.
    nuclei.PANEL = [g.capitalize() for g in BASE + MITO]
    nuclei.EXCLUDE.update(nuclei.PANEL)
    names, ctrl = nuclei.load(root, 'ctrl')
    other, ko = nuclei.load(root, 'ko')
    assert names == other
    arms = [ctrl, ko]
    markers, scores = nuclei.classes(arms, False)
    w = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    w.writerow(('class mode gene ref_n ko_n weight ref_umi ko_umi ref_cpm ko_cpm '
                'ref_detection_pct ko_detection_pct delta_log2p1 matched_median excess '
                'matched_n as_far_n both_ge20 pooled_n pooled_as_far_n').split())
    for mode in ('primary', 'fine', 'depth', 'two'):
        for kind in range(3):
            w.writerows(nuclei.compare(arms, markers, scores, names, kind, mode))


if __name__ == '__main__':
    {'bulk': bulk, 'coding': coding, 'nuclei': nuclear}[sys.argv[1]](Path(sys.argv[2]))
