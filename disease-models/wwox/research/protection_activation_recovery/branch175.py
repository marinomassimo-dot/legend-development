"""Descriptive public Wwox mosaic contrasts. Same sources, separate populations.
Usage: python3 branch175.py CACHE OUTDIR. See supply.py for metadata and counts.
"""
import json
import sys
from pathlib import Path
import numpy as np
from supply import load_arms, expand, match, save

# Precursor handling, carbon transfer, transmitter, phosphagen and electrical controls.
GENES = ("Wwox Mpc1 Mpc2 Pdha1 Slc16a7 Gls Glul Slc38a1 Slc38a3 Slc38a5 "
         "Got1 Got2 Gpt2 Slc17a7 Slc32a1 Gad1 Gad2 Slc6a8 Ckb Ckmt1 "
         "Kcnq2 Kcnq3 Gclc Gclm").split()


def sources(mask, bins, u, depth, metadata, source, values):
    ix, weight, _ = match(mask, bins, u, depth, metadata)
    means = {}
    for mouse in np.unique(source[ix]):
        select = source[ix] == mouse
        k, w = ix[select], weight[select]
        means[mouse] = np.stack([
            np.average(values[k][u[k] == arm], weights=w[u[k] == arm], axis=0)
            for arm in range(3)])
    return ix, means


def fold(cube):
    # Average within each control arm across animals before equal pooling.
    t, n, s = cube.mean(axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):
        return t / ((n+s)/2), t/n, t/s


def run(cache, out):
    names, _, u, depth, x, src, lit, cat, ctx, _, exc, inh, pv, _, nn = load_arms(cache)
    a = {"Wwox": x[:, names.index("Wwox")]}
    for gene, val in expand(cache, "branch175.sha256", depth):
        a[gene] = val
    labels = next(m for m in json.loads((cache/"dataset.json").read_text())["metaFields"]
                  if m["name"] == "predicted_subclass")["valCounts"]
    astro = [i for i, (name, _) in enumerate(labels) if name.startswith("319 Astro-TE ")]
    assert len(astro) == 1
    masks = {"PV": ctx & inh & pv, "Glut": ctx & exc, "Astro": ctx & nn & (cat[:, 3] == astro[0])}
    state = np.c_[cat, (a["Dcx"]+a["Sox11"]) > 0, a["Calb1"] > 0]
    # Secondary sensitivity to cell labels, independent of the Pvalb transcript.
    fast = sum((a[g] > 0).astype(int) for g in ("Kcnc1", "Kcnc2", "Syt2"))
    masks["Fast"] = ctx & ((a["Gad1"]+a["Gad2"]) > 0) & (a["Slc17a7"] == 0) & (fast>=2) & (a["Sst"]==0)
    masks["Pyr"] = ctx & (a["Slc17a7"]>0) & (a["Camk2a"]>0) & ((a["Gad1"]+a["Gad2"])==0)
    values = np.column_stack([a[g]*1e6/depth for g in GENES])
    rows = []
    for mode, bins, meta in [("state", 5, state), ("base", 5, cat),
                              ("state", 3, state), ("state", 10, state)]:
        marker_meta = state[:, [0,1,4,5]] if mode == "state" else cat[:, :2]
        metadata = {"Astro": cat, "Fast": marker_meta, "Pyr": marker_meta}
        data = {k: sources(v, bins, u, depth, metadata.get(k, meta), src, values)
                for k, v in masks.items() if v.any()}
        for comparison in [("PV", "Glut"), ("Astro",), ("PV", "Glut", "Astro"), ("Fast", "Pyr")]:
            if any(k not in data for k in comparison):
                continue
            common = sorted(set.intersection(*(set(data[k][1]) for k in comparison)))
            if len(common) < 3:
                continue
            families = np.array([lit[np.flatnonzero(src == m)[0]] for m in common])
            if len(set(families)) < 2:
                continue
            cubes = [np.stack([data[k][1][s] for s in common]) for k in comparison]
            def estimates(keep):
                return np.stack([np.stack(fold(c[keep])) for c in cubes])
            all_f = estimates(families == families)
            loo = np.stack([estimates(families != f) for f in np.unique(families)])
            prefix = [mode, bins, "_".join(comparison), len(common), len(set(families))]
            for i, k in enumerate(comparison):
                idx = data[k][0]
                z = idx[np.isin(src[idx], common)]
                ns = np.bincount(u[z], minlength=3)
                for j, g in enumerate(GENES):
                    counts = [int(a[g][z[u[z] == h]].sum()) for h in range(3)]
                    f = all_f[i, :, j]
                    samples = loo[:, i, 0, j]
                    both = np.r_[f, samples]
                    valid = np.isfinite(both).all() and np.min(both) > 0
                    stats = [*f, samples.min(), samples.max()] if valid else ["NA"]*5
                    rows.append([*prefix, k, g, *ns, *counts, *stats])
            if len(comparison) == 2:
                for j, g in enumerate(GENES):
                    with np.errstate(divide="ignore", invalid="ignore"):
                        q = all_f[0, :, j]/all_f[1, :, j]
                        l = loo[:, 0, 0, j]/loo[:, 1, 0, j]
                    if np.isfinite(np.r_[q,l]).all() and np.min(np.r_[q,l]) > 0:
                        rows.append([*prefix, "_over_".join(comparison), g, *(["NA"]*6), *q, l.min(), l.max()])
    assert rows
    save(out/"branch175.tsv", "mode bins shared sources litters class gene nT nN nS umiT umiN umiS fold vsN vsS omit_litter_lo omit_litter_hi", rows)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
