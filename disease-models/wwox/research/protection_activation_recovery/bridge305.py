"""Public P17 analysis · run from repo root with python3 -B path/to/bridge305.py OUT.
Input pins via branch276 and nucleus276. Classification of plausible coding paths
is a sensitivity analysis. One pool per genotype is not biological replication.
"""
import argparse
import csv
import gzip
import re
from collections import Counter
from pathlib import Path

import numpy as np
from branch276 import design, fold, pinned
from nucleus276 import load

PANEL = ("NPTN SLC12A5 GABRA1 GABRA2 GABRG2 GPHN ATP2B2 SLC12A2 "
         "KCNC1 KCNC2 GAD1 GAD2 SLC32A1 PVALB SLC17A7 CAMK2A SATB2 SV2A SYT1").split()


def save(out, tag, columns, rows):
    with (out / (tag + '305.tsv')).open('w', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(columns.split())
        for row in rows:
            assert len(columns.split()) == len(row)
            writer.writerow([('NA' if not np.isfinite(x) else round(float(x), 6))
                             if isinstance(x, (float, np.floating)) else x for x in row])


def paths_for_kcc(paths, out):
    seq, coding = {}, []
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')), 'rt') as f:
        for line in f:
            if line.startswith('>'):
                use = 'gene_symbol:Slc12a5 ' in line
                if use:
                    tid = line[1:].split('.')[0]
                    seq[tid] = ''
                    if 'transcript_biotype:protein_coding ' in line:
                        coding.append(tid)
            elif use:
                seq[tid] += line.strip().upper()
    # Longest complete AUG-to-stop reading frame. Within-locus uniqueness
    # is only a necessary condition for a unique exact transcript match.
    lengths = {}
    for tid in coding:
        lengths[tid] = max((m[1] for m in re.finditer('(?=(ATG(?:...)*?)(?:TGA|TAA|TAG))', seq[tid])), key=len)
    anchor = lengths['ENSMUST00000099092']
    shortest = min(lengths.values(), key=len)
    assert len(anchor) == 1115 * 3 and len(shortest) == 231 * 3
    groups = {k: ('B' if dna.startswith(anchor[:48]) else 'A') for k, dna in lengths.items()}
    assert len({d[:48] for d in lengths.values()}) == 2
    table = []
    for span in (50, 75, 100):
        windows = {tid: {s[i:i+span] for i in range(len(s)-span+1)} for tid, s in seq.items()}
        count = Counter(x for group in windows.values() for x in group)
        for k, dna in lengths.items():
            n_only = sum(count[x] == 1 for x in windows[k])
            start = seq[k].index(dna)
            n_coding = sum(count[seq[k][i:i+span]] == 1
                           for i in range(start, start + len(dna) - span + 1))
            table.append([k, groups[k], len(dna)//3, dna[:24], dna[-18:], span,
                          len(windows[k]), n_only, n_coding])
    save(out, 'windows', 'path start_family ORF_aa coding_start coding_end length distinct unique_in_locus coding_unique_positions', table)
    return {k: (groups[k], len(dna)//3) for k, dna in lengths.items()}


def bulk(out):
    _, paths = pinned()
    classes = paths_for_kcc(paths, out)
    rows, values = [], []
    for study, c, data in design(paths, PANEL):
        ids = {tid: x for tid, (g, k, _, x) in data.items() if k == 'protein_coding'}
        def total(keys):
            return sum((ids[k] for k in sorted(keys)), np.zeros(len(c)))
        gene = {g: total(k for k in ids if data[k][0] == g) for g in PANEL}
        sub = {'Ig1': ids['ENSMUST00000177292'], 'G2L': ids['ENSMUST00000070735']}
        assert set(k for k in ids if data[k][0] == 'SLC12A5') == set(classes)
        for name, group, lo, hi in [('long', 'AB', 1000, 1200), ('A_long', 'A', 1000, 1200),
                                    ('B_long', 'B', 1000, 1200), ('short', 'AB', 0, 999)]:
            sub[name] = total(k for k, (p, n) in classes.items() if p in group and lo <= n <= hi)
        assert np.allclose(sub['long'] + sub['short'], gene['SLC12A5'])
        measures = {**gene, **sub}
        for j in range(len(c)):
            values.append([study, j+1, 'control' if c[j] else 'loss', *[a[j] for a in measures.values()]])
        for ref, genes in [('TPM', []), ('E', ['SLC17A7', 'CAMK2A', 'SATB2']),
                           ('syn', ['SV2A', 'SYT1']), ('I', ['GAD1', 'GAD2', 'SLC32A1'])]:
            scale = np.exp(np.mean([np.log(gene[g]) for g in genes], axis=0)) if genes else np.ones(len(c))
            for name, x in measures.items():
                v = x / scale
                omit = np.array([fold(v[k], c[k]) for k in ~np.eye(len(c), dtype=bool)])
                rows.append([study, ref, name, v[c].mean(), v[~c].mean(), fold(v,c),
                             min(omit), max(omit), int(v[~c].max() < v[c].min())])
    save(out, 'libraries', 'study column group ' + ' '.join(measures), values)
    save(out, 'tissue', 'study reference target ctrl_mean loss_mean geometric_ratio omit_low omit_high separated_lower', rows)


def nuclei(out):
    genes = PANEL[:10]
    want, z, depth, ko, markers, unique, state = load(genes)
    assert want[:len(genes)] == genes
    data = z[:, :len(genes)]
    rows, joint = [], []
    for typ in ('exc', 'inh'):
        m = markers[typ]
        for threshold in (2, 3):
            use = (depth >= 500) & unique & (m.sum(1) >= threshold)
            for bins in (3, 5, 10):
                for states in ([False, True] if typ == 'exc' else [False]):
                    strata = np.searchsorted(np.quantile(depth[use], np.arange(1,bins)/bins), depth, side='right')
                    strata = strata * 16 + m @ (2**np.arange(m.shape[1]))
                    if states:
                        strata = strata * 32 + state @ (2**np.arange(state.shape[1]))
                    counts = [np.bincount(strata[arm & use], minlength=strata.max()+1) for arm in [~ko, ko]]
                    support = np.minimum(*counts)
                    n = support.sum()
                    if not n:
                        continue
                    key = [typ, threshold, bins, int(states), n]
                    groups = []
                    for arm, freq, label in zip([~ko, ko], counts, ['control','loss']):
                        take = use & arm & (support[strata] > 0)
                        s = strata[take]
                        w = support[s] / freq[s] / n
                        assert np.isclose(sum(w), 1)
                        u = data[take]
                        d = depth[take]
                        norm = (w/d) @ u * 1e6
                        groups.append((u.sum(0), norm, (w @ u) / (w @ d) * 1e6))
                        flag = u > 0
                        for nam, partner in [('Nptn',flag[:,0]), ('Nptn_receptor',flag[:,0] & flag[:,2:5].any(1))]:
                            # Conditional independence of Slc12a5 and the other event as a joint block.
                            a = np.bincount(s, weights=flag[:,1], minlength=len(freq))
                            b = np.bincount(s, weights=partner, minlength=len(freq))
                            expected = (a*b/np.maximum(freq,1)).sum()
                            obs = flag[:,1] & partner
                            joint.append([*key, label, nam, len(s), int(obs.sum()), expected, w @ obs])
                    for j, gene in enumerate(genes):
                        a, b = groups
                        rows.append([*key, gene, int(a[0][j]), int(b[0][j]), a[1][j], b[1][j],
                                     *[b[q][j]/a[q][j] if a[q][j] else np.nan for q in (1, 2)]])
    key = 'group threshold bins state support '
    save(out, 'matched', key+'gene ctrl_UMI loss_UMI ctrl_CPM loss_CPM ratio pooled_ratio', rows)
    save(out, 'joint_detection', key+'arm partner n observed expected matched_fraction', joint)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    target = parser.parse_args().out
    target.mkdir(parents=True, exist_ok=True)
    bulk(target)
    nuclei(target)
