"""Descriptive library label check conditional on pooled-level matching."""
import csv
import itertools
from profiles177 import readtissue, Path, sys, np, save


def run(out):
    table = []
    with (out/"compare177.tsv").open() as f:
        rows = list(csv.DictReader(f,delimiter="\t"))
    genes = sorted({g for x in rows for g in x["names"].split(",")+[x["gene"]]})
    for study,scope,t,ctrl,_ in readtissue(genes):
        if study not in ("GSE158681","GSE158682") or scope!="coding":
            continue
        group = [x for x in rows if x["study"]==study]
        design = np.array([np.isin(np.arange(len(ctrl)),s) for s in itertools.combinations(range(len(ctrl)),sum(ctrl))])
        weights = (~design)/(~ctrl).sum()-design/ctrl.sum()
        true = np.flatnonzero((design==ctrl).all(1)).item()
        gaps = []
        for x in group:
            ids = [x["gene"]]+x["names"].split(",")
            y = weights@np.log2(np.stack([t[i] for i in ids])).T
            gaps.append(y[:,0]-np.median(y[:,1:],axis=1))
        gaps = np.array(gaps)
        highest = np.abs(gaps).max(0)
        for x,g in zip(group,gaps):
            assert abs(2**g[true]-float(x["relative"]))<1e-6
            table.append([study,x["gene"],2**g[true],len(g),len(group),sum(abs(g)>=abs(g[true])-1e-10),
                          sum(highest>=abs(g[true])-1e-10)])
    save(out/"labels177.tsv","study gene relative assignments panel at_least_abs at_least_panel_max",table)


if __name__=="__main__":
    run(Path(sys.argv[1]))
