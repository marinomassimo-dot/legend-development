"""Cross-preparation check. From repository root run python3 glial241.py OUT."""
import sys
from pathlib import Path
import numpy as np
import mix179 as pools
from repeated216 import counts, design, labels, tagsets, write_table, REGIONS


def regional(out):
    names, counts_by_gene = counts()
    tags, common = tagsets(names)
    rows = []
    for group, regions in ((tags, REGIONS[:3]), (common, REGIONS)):
        idx = design(names, group, regions)
        ko, _, _, _ = labels(['CTX_' + t for t in group])
        astro = 'ALDH1L1 AQP4 SOX9 HEPACAM'.split()
        def expr(gene):
            val = counts_by_gene[gene][idx]
            assert np.all(val > 0)
            return np.log2(val)
        for ref in astro + ['mean', 'GJB6']:
            denom = np.mean([expr(x) for x in astro], axis=0) if ref == 'mean' else expr(ref)
            for gene in ['GJA1', 'GJB6']:
                if gene == ref:
                    continue
                contrast = expr(gene) - denom
                for region, values in list(zip(regions, contrast)) + [('joint', contrast.mean(0))]:
                    def fold(drop):
                        keep = np.arange(len(ko)) != drop
                        return 2 ** (values[ko & keep].mean() - values[~ko & keep].mean())
                    loo = [fold(i) for i in range(len(ko))]
                    rows.append([len(group), region, gene, ref, fold(-1), min(loo), max(loo)])
    write_table(out/'regional241.tsv', 'tags region target ref fold min_omit_tag max_omit_tag', rows)


def nuclear(out):
    genes = 'GJA1 GJB6 ATP1A2 SLC1A2 GSR GLUL'.split()
    other = 'SOX9 GLUL ALDOC FGFR3'.split()
    pools.PANEL = genes + [g for g in other if g not in genes]
    depth, arm, x, hits = pools.read()
    rows = []
    for panel in ['original', 'other']:
        pos = hits['Astro'] if panel == 'original' else (x[:, [pools.PANEL.index(g) for g in other]] > 0).sum(1)
        for need in [2, 3]:
            use = pos >= need
            for key, n in hits.items():
                if key != 'Astro':
                    use &= n < need
            for exclude in [False, True]:
                selected = use & ((hits['Exc'] + hits['Inh'] == 0) | (not exclude))
                for nb in (10, 5, 1):
                    if not selected.any():
                        continue
                    bins = np.searchsorted(np.quantile(depth[selected], np.arange(1, nb)/nb), depth)
                    sizes = np.bincount((bins*2 + arm)[selected], minlength=nb*2).reshape(nb, 2)
                    w = sizes.min(1)
                    if w.sum() == 0:
                        continue
                    # Keep only overlapping bins even for the raw support audit.
                    means, raw, sizes_used = [], [], []
                    for g in [0, 1]:
                        i = (arm == g) & selected & (w[bins] > 0)
                        a = w[bins[i]] / sizes[bins[i], g]
                        assert np.isclose(sum(a), sum(w))
                        sizes_used.append(i.sum())
                        means.append(np.average(x[i]/depth[i, None]*1e6, weights=a, axis=0))
                        raw.append(x[i].sum(0))
                    for j, k in [(j, None) for j in range(5)] + [(0, 1), (2, 3)]:
                        name = genes[j]
                        values = [m[j] for m in means]
                        if k is not None:
                            name += '/' + genes[k]
                            values = [m[j]/m[k] if m[k] else np.nan for m in means]
                        ratio = values[1]/values[0] if values[0] else np.nan
                        def show(z):
                            return round(z, 6) if np.isfinite(z) else 'NA'
                        rows.append([panel, need, int(exclude), nb, *sizes_used, sum(w), name,
                                     raw[0][j], raw[1][j], *map(show, values), show(ratio)])
    write_table(out/'nuclei241.tsv',
                'panel need excl_neural bins ctrl ko weight target numerator_ctrl_UMI numerator_ko_UMI ctrl_value ko_value fold',
                rows)


if __name__ == '__main__':
    dest = Path(sys.argv[1])
    regional(dest)
    nuclear(dest)
