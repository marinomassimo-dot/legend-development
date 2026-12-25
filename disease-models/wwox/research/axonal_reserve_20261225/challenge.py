"""Exploratory conditional reassignment and litter sensitivity for a selected expression panel."""
import argparse
import csv
from pathlib import Path
import itertools
import mosaic


def compare(x, strata, labels, mice, litters, age, seed):
    import numpy as np
    # Compare Wwox and Non_target while conditioning on safe-target coverage.
    repeats = 4000
    rng = np.random.default_rng(seed)
    n = np.bincount(strata*3 + labels, minlength=(strata.max()+1)*3).reshape(-1, 3)
    weights = n.min(axis=1)
    keep = (weights[strata] > 0) & (labels < 2)
    order = np.argsort(strata[keep], kind='stable')
    ii = np.flatnonzero(keep)[order]
    take = np.flatnonzero(weights)
    blocks = np.split(ii, n[take, :2].sum(1).cumsum()[:-1])
    contributions = np.zeros((len(np.unique(litters)), 2, x.shape[1]))
    _, family = np.unique(litters, return_inverse=True)
    var = np.zeros(x.shape[1])
    simulated = np.zeros((repeats, x.shape[1]))
    for j, b in zip(take, blocks, strict=True):
        assert np.all(strata[b] == j)
        assert np.unique(mice[b]).size == np.unique(age[b]).size == 1
        g, c = n[j, :2]
        w = weights[j]
        for a in range(2):
            contributions[family[b[0]], a] += w*x[b[labels[b] == a]].mean(0)
        values = x[b] - x[b].mean(0)
        var += w*w*(1/g + 1/c)*values.var(axis=0, ddof=1)
        if g == 1:
            sample = values[rng.integers(len(b), size=repeats)]
        else:
            choice = np.argpartition(rng.random((repeats, len(b))), g-1, axis=1)[:, :g]
            sample = values[choice].sum(1)
        simulated += sample * w * (1/g + 1/c)
    differences = contributions[:, 0] - contributions[:, 1]
    obs = differences.sum(0)
    # Litter flips are a separate symmetry check, with no cell-level independence assumption.
    signs = np.array(list(itertools.product([-1, 1], repeat=len(differences))))
    flip = np.mean(np.abs(signs @ differences) >= np.abs(obs)-1e-10, axis=0)
    crit = np.abs(obs) - 1e-10
    panel_max = np.abs(mosaic.div(simulated[:, 1:], np.sqrt(var[1:])) )
    extreme = np.nanmax(panel_max, axis=1)
    for i in range(len(obs)):
        if var[i] <= 0:
            yield ['NA']*6
            continue
        z = obs[i]/np.sqrt(var[i])
        raw = (1 + (np.abs(simulated[:, i]) >= crit[i]).sum())/(repeats+1)
        joint = (1 + (extreme >= abs(z)-1e-10).sum())/(repeats+1)
        yield [int((differences[:, i] < 0).sum()), int((differences[:, i] > 0).sum()),
               round(flip[i], 5), round(z, 4), round(raw, 5), round(joint, 5) if i else 'NA']


def audit(inputs, output):
    import numpy as np
    genes, guide, mice, fam, age, dep, kind, batch, counts, masks = mosaic.read(inputs)
    assert genes[0] == 'Wwox'
    output.mkdir(exist_ok=True, parents=True)
    with (output/'challenge.tsv').open('w') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow('group gene litters_lower litters_higher flip_fraction z_conditional tail_conditional tail_panel'.split())
        for i, (name, m) in enumerate(masks.items()):
            depth = dep[m]
            bands = np.searchsorted(np.quantile(depth, np.arange(1, 10)/10), depth)
            keys = np.column_stack((mice[m], batch[m], kind[m], bands))
            _, k = np.unique(keys, axis=0, return_inverse=True)
            rows = compare(counts[m]*(1e4/depth[:, None]), k.ravel(), guide[m], mice[m],
                           fam[m], age[m], 20261225+i)
            for gene, stats in zip(genes, rows, strict=True):
                writer.writerow([name, gene, *stats])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    audit(args.inputs, args.output)
