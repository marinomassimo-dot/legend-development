"""Preserve repeated tags across regions. Post hoc shared-direction screen.
An equal-weight mean of male and female contrasts is computed within region.
"""
from variant178 import counts, labels, Path, sys, np, save, itertools, csv
from collections import defaultdict


def run(out):
    names,data = counts()
    with (out/"variant178.tsv").open() as f:
        rows = list(csv.DictReader(f,delimiter="\t"))
    regs = ["CTX","HPC","PFC"]
    tags = [[q.split("_")[-1] for q in names if q.startswith(reg+"_")] for reg in regs]
    assert tags[0]==tags[1]==tags[2] and len(set(tags[0]))==10
    mut,male,w,z = labels([q for q in names if q.startswith("CTX_")])
    stats = []
    for method in sorted({s["match"] for s in rows}):
        folds = defaultdict(list)
        for reg in regs:
            keep = np.array([s.startswith(reg+"_") for s in names])
            for s in rows:
                if s["match"]!=method or s["region"]!=reg:
                    continue
                g = s["gene"]
                y = np.log2(np.stack([data[t][keep] for t in [g]+s["peers"].split(",")]))
                delta = w@y.T
                gap = delta[:,0]-np.median(delta[:,1:],axis=-1)
                assert abs(2**gap[z]-float(s["relative"]))<1e-6
                folds[g].append(gap)
        keys = sorted(folds)
        a = np.array([folds[g] for g in keys])
        assert a.shape==(30,3,100)
        # Least absolute same-direction deviation, zero for discordant signs.
        concord = np.maximum(0,np.maximum(a.min(1),-a.max(1)))
        for stat,x in [("min_consistent",concord),("abs_mean_contrast",abs(a.mean(1)))]:
            # Adjust for heterogeneous expression noise using assignment ranks.
            p = (x[:,:,None]>=x[:,None,:]-1e-10).sum(1)
            for i,g in enumerate(keys):
                stats.append([method,stat,g,2**a[i,:,z].mean(),x[i,z],p[i,z],
                              (p.min(0)<=p[i,z]).sum(),len(w)])
    save(out/"shared178.tsv","match stat gene geometric_fold abs_log2 count_ge panel_min_rank_ge assignments",stats)


if __name__=="__main__":
    run(Path(sys.argv[1]))
