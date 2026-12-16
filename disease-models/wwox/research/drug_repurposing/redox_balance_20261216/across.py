"""Descriptive organoid and mouse comparisons. Same-symbol matches are approximate."""
from itertools import islice
from pathlib import Path
import sys
import csv
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent/"gene_compass_discovery_20261216"),
                str(HERE.parents[4]/".claude/skills/legend-gene-compass/scripts"),
                str(HERE.parent/"arc_egr1_screen_20261214")]
from transfer import wwox

INDEX = ["GSR", "G6PD", "PGD"]
OMIT = set(INDEX + ("GCLC GCLM GSS ME1 IDH1 IDH2 ME3 NNT GPX1 GPX4 SLC25A39 PFKFB3 "
                    "COQ2 COQ4 COQ7 COQ9 TXNRD2 PRDX3 NADK NADK2 ATP1A2").split())


def main(cache):
    models = {}
    with (HERE/"across.tsv").open("w") as f:
        out = csv.writer(f, delimiter="\t", lineterminator="\n")
        out.writerow("model ctrl_n ko_n feature delta_log2p1 omit_min omit_max ko_above_ctrl pairs".split())
        for model,_,mat,(a,b),_ in islice(wwox(cache,None),5):
            if "G6PD" not in mat:
                mat["G6PD"] = mat.pop("G6PDX")
            log = {g:np.log2(1+v) for g,v in mat.items() if min(v[a].mean(),v[b].mean())>=1}
            def change(x,skip=None):
                return np.mean([x[i] for i in b if i!=skip])-np.mean([x[i] for i in a if i!=skip])
            score = log["GSR"] - (log["G6PD"]+log["PGD"])/2
            target = {k:log[k] for k in sorted(OMIT) if k in log}
            target["contrast"] = score
            target["synthesis"] = np.mean([log[k] for k in ("GCLC","GCLM","GSS")],axis=0)
            for k,x in target.items():
                omit = [change(x,j) for j in a+b]
                out.writerow([model,len(a),len(b),k,*np.round([change(x),min(omit),max(omit)],6),
                              sum(x[j]>x[i] for j in b for i in a),len(a)*len(b)])
            models[model] = ({g:(v[a].mean(),v[b].mean()-v[a].mean()) for g,v in log.items()},change(score))
    (h,x),(m,y) = models["organoid"],models["cortex"]
    ref = sorted((set(h)&set(m))-OMIT)
    with (HERE/"background.tsv").open("w") as f:
        out = csv.writer(f,delimiter="\t",lineterminator="\n")
        out.writerow("width gsr_peers g6pd_peers pgd_peers distinct_draws directional_joint absolute_gap_ge observed_gap".split())
        for width in (.5,.75):
            rng = np.random.default_rng(16)
            sets = [[t for t in ref if all(abs(s[t][0]-s[g][0])<=width for s in (h,m))] for g in INDEX]
            i,j,k = [rng.choice(v,100000) for v in sets]
            keep = (i!=j)&(j!=k)&(i!=k)
            def contrast(s):
                a,b,c = [np.array([s[g][1] for g in v[keep]]) for v in [i,j,k]]
                return a-(b+c)/2
            r,t = contrast(h),contrast(m)
            out.writerow([width,*map(len,sets),keep.sum(),((r>=x)&(t<=y)).sum(),
                          (abs(r-t)>=abs(x-y)).sum(),round(x-y,6)])


if __name__=="__main__":
    main(Path(sys.argv[1]))
