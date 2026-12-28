"""Stress test for the two-class contrast, not an experiment or a replication."""
from branch175 import load_arms, expand, match, save, np, sys, Path, GENES


def draw(mask, u, d, state, src, values, rng, n):
    ix, w, st = match(mask, 5, u, d, state)
    counts = {}
    for k in np.unique(st):
        slots = np.flatnonzero(st == k)
        rows = ix[slots]
        mouse = src[rows[0]]
        assert (src[rows] == mouse).all()
        total, wt = counts.setdefault(mouse, (np.zeros((n+1, 3, values.shape[1])), np.zeros(3)))
        order = np.empty((n+1, len(rows)), dtype=int)
        order[0] = np.arange(len(rows))
        order[1:] = rng.random((n,len(rows))).argsort(axis=1)
        for arm in range(3):
            use = np.flatnonzero(u[rows] == arm)
            # Original slot weights are fixed by the three arm sizes.
            weight = w[slots[use[0]]]
            assert np.allclose(w[slots[use]], weight)
            wt[arm] += weight*len(use)
            total[:,arm] += weight*values[rows][order[:,use]].sum(axis=1)
    return {m: a/w[None,:,None] for m, (a,w) in counts.items()}


def run(cache, out):
    names, _, u, depth, x, source, _, cat, ctx, _, exc, inh, pv, _, _ = load_arms(cache)
    a = {"Wwox": x[:, names.index("Wwox")]}
    a.update(expand(cache, "branch175.sha256", depth))
    state = np.c_[cat, (a["Dcx"]+a["Sox11"]) > 0, a["Calb1"] > 0]
    genes = [g for g in GENES if g not in "Slc17a7 Slc32a1 Gad1 Gad2 Slc38a3 Slc38a5 Glul".split()]
    dat = np.column_stack([a[g]*1e6/depth for g in genes])
    n, rng = 1999, np.random.default_rng(175)
    groups = [draw(mask, u, depth, state, source, dat, rng, n) for mask in [ctx&inh&pv,ctx&exc]]
    shared = sorted(set(groups[0]) & set(groups[1]))
    assert len(shared) == 43
    z = np.stack([np.mean([group[m] for m in shared],axis=0) for group in groups])
    with np.errstate(divide="ignore", invalid="ignore"):
        f = z[:,:,0,:] / z[:,:,1:,:].mean(axis=2)
        r = f[0]/f[1]
    result = []
    for name, vec in zip(["PV","Glut","PV_over_Glut"], [f[0], f[1], r]):
        assert np.all(np.isfinite(vec)) and np.min(vec) > 0
        maxima = np.max(np.abs(np.log(vec[1:])),axis=1)
        for g, v in zip(genes, vec.T):
            hits = int((np.abs(np.log(v[1:])) >= abs(np.log(v[0])) - 1e-12).sum())
            result.append([name,g,v[0],*np.quantile(v[1:],[.025,.975]),hits,int((maxima >= abs(np.log(v[0])) - 1e-12).sum()),n])
    save(out/"shuffle175.tsv", "class gene observed reassigned025 reassigned975 as_extreme any_gene_as_extreme draws",result)


if __name__ == "__main__":
    run(*map(Path,sys.argv[1:]))
