"""Direct-distance verification for retained targets, independent of the batched lookup.
Run from the root with an output folder containing the three context179 tables.
"""
from context179 import collect, TARGET, Path, sys, np, itertools, csv, PRIMARY, SETTINGS, EXTRA


def check(out):
    genes,raw,y = collect()
    positions = [list(genes).index(g) for g in TARGET]
    rules = [None,*itertools.product([0,1],repeat=7)]
    lookup = {}
    for pick in rules:
        source = raw.mean(2) if pick is None else raw[:,np.arange(7),pick]
        p = source/source.sum(1,keepdims=True)
        for g,i in zip(TARGET,positions):
            h = np.square(np.sqrt(p)-np.sqrt(p[i])).sum(1)/2
            h[i] = np.inf
            for r,(values,level) in y.items():
                legal = np.flatnonzero(np.isfinite(values))
                for kind in ("shape","shape_level"):
                    distance = h if kind=="shape" else h+np.square((level-level[i])/8)
                    ordered = legal[np.argsort(distance[legal],kind="stable")[:100]]
                    assert i not in ordered and len(ordered)==100
                    for method,n in SETTINGS:
                        if method==kind:
                            lookup.setdefault((method,n,g,r),[]).append(values[i]-np.median(values[ordered[:n]]))
    tested = 0
    for name in ("single","held","pair"):
        with (out/(name+"179.tsv")).open() as f:
            for a in csv.DictReader(f,delimiter="\t"):
                for r in ([a["region"]] if name=="held" else PRIMARY):
                    def value(g):
                        return np.array(lookup[(a["method"],int(a["n"]),g,r)])
                    vals = value(a["numerator"])-value(a["denominator"]) if name=="pair" else value(a["gene"])
                    x = vals[1:]
                    for pre,expected in zip(["","min_","median_","max_"],[vals[0],x.min(),np.median(x),x.max()]):
                        actual = float(a[pre+("contrast" if name=="held" else r)])
                        assert abs(actual-expected)<1.1e-6,(name,r,a,expected)
                        tested += 1
    print(tested,"summaries of retained contrasts match direct distances to 1.1e-6")


if __name__=="__main__":
    check(Path(sys.argv[1]))
