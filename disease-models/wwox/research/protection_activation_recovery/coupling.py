"""Public WWOX baseline, expressed genes only. Run at repository root with output directory."""
import csv
import gzip
import hashlib
import re
import sys
from pathlib import Path
from collections import defaultdict

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / ".claude/skills/legend-gene-compass/scripts"))
sys.path.insert(0, str(HERE.parent / "axonal_reserve_20261225"))
import marker_axes as gc
import astrostate
from pv_transfer import save

# The two reference panels in each row are sensitivity controls, not cell estimates.
SETS = [
    ("glial", "ADRA1A ADRB2 GYS1 GBE1 PYGB AGL PGM1 LDHA SLC16A3 SLC16A1 ADK NT5E",
     "ALDH1L1 SOX9 HEPACAM", "SLC1A2 KCNJ10 GJB6 SLC4A4"),
    ("neural", "HCRTR1 HCRTR2 ADRA2A ADORA1 SLC16A7 LDHB MPC1 MPC2 KCNJ11 KCNJ8 ABCC8",
     "SYN1 SNAP25 SYT1 MAP2", "RBFOX3 NEFL NEFM TUBB3"),
    ("inhibition", "PVALB KCNC1 KCNC2 GJD2", "GAD1 GAD2 SLC32A1", "SYN1 SNAP25 SYT1 MAP2")
]
COHORTS = [("GSE158681","S_Ctrl_","S_KO_"), ("GSE158682","CRTX_S_Ctrl_","CRTX_S_KO_"),
           ("GSE156243","cwt","cko")]


def bulk(paths, out):
    coding = {}
    with gzip.open(next(p for p in paths if p.name.endswith(".fa.gz")), "rt") as f:
        for s in f:
            if s.startswith(">") and "transcript_biotype:protein_coding " in s:
                name = re.search(r"gene_symbol:(\S+)", s)
                if name:
                    coding[s[1:].split(".")[0]] = name[1].upper()
    result = []
    for study, ctrl, ko in COHORTS:
        human = study == "GSE156243"
        with gzip.open(next(p for p in paths if p.name.startswith(study)), "rt") as f:
            tab = csv.reader(f, delimiter="\t")
            start = 1 if human else 3
            header = next(tab)
            take = [i for i,n in enumerate(header) if i >= start and n.startswith((ctrl,ko))]
            labels = [header[i] for i in take]
            loss = np.array([s.startswith(ko) for s in labels])
            assert len(set(labels)) == len(take) and min(loss.sum(), (~loss).sum()) >= 2
            x = defaultdict(lambda:np.zeros(len(take)))
            for row in tab:
                g = row[0] if human else coding.get(row[0].split(".")[0])
                if g:
                    x[g] += np.array([float(row[i]) for i in take])
        scale = sum(x.values()) / 1e6 if human else 1
        data = {g:np.log2(v/scale) for g,v in x.items() if min(v)>0}
        cols = {s:i for i,s in enumerate(labels)}
        rows = [(s,s,gc.GROUPS["baseline"][int(flag)]) for s,flag in zip(labels,loss)]
        for kind, targets, markers, alternative in SETS:
            for g in targets.split():
                panels = gc.panels([g], markers.split(), alternative.split())
                for rec in gc.audit(data, cols, rows, "baseline", panels):
                    folds = [2**rec[k] if k in rec else "NA"
                             for k in ("baseline","baseline_lo","baseline_hi")]
                    raw = x[g]/scale if g in x else None
                    means = ["NA","NA"] if raw is None else [raw[~loss].mean(),raw[loss].mean()]
                    result.append([study,kind,g,rec["axis"],rec["axis_used"],rec["status"],
                                   (~loss).sum(),loss.sum(),*means,*folds])
    save(out/"coupling_bulk.tsv",
         "study comparison gene axis markers status controls loss ctrl_mean loss_mean fold omit_min omit_max",result)


def variant(path, out):
    """Independent model. Check within-library ratios and sex balance."""
    digest = "d654f6bdd2a4ac5b3e24741f16962503a711575c72aa92a2c729a7a0cf04c18c"
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("Check GSE215425 input")
    needed = {g for group in SETS for field in group[1:] for g in field.split()}
    x = {}
    with gzip.open(path,"rt") as f:
        tab = csv.reader(f,delimiter="\t")
        labels = next(tab)[2:]
        for row in tab:
            g = row[1].upper()
            if g in needed:
                if g in x:
                    raise ValueError(g)
                x[g] = np.array(row[2:],dtype=float)
    results = []
    for region in ("HPC","CTX","PFC","CB"):
        keep = np.array([s.startswith(region+"_") for s in labels])
        names = np.array(labels)[keep]
        loss = np.array(["P47T/P47T" in n for n in names])
        male = np.array(["_M" in n for n in names])
        data = {g:np.log2(v[keep]) for g,v in x.items() if min(v[keep])>0}
        for kind, targets, markers, alternative in SETS:
            for g in targets.split():
                for panel in [markers,alternative]:
                    ref = panel.split()
                    meta = [region,g,",".join(ref),sum(~loss),sum(loss)]
                    if not all(t in data for t in [g]+ref):
                        results.append(meta+["NA"]*6)
                        continue
                    a = data[g] - np.median([data[t] for t in ref],axis=0)

                    def delta(k):
                        return a[k&loss].mean()-a[k&~loss].mean()

                    omit = [delta(names!=n) for n in names]
                    results.append(meta+[2**v for v in (delta(male|~male),min(omit),max(omit),
                                                        delta(male),delta(~male),
                                                        (delta(male)+delta(~male))/2)])
    save(out/"coupling_variant.tsv",
         "region gene markers ctrl_n loss_n fold omit_min omit_max male female sex_balanced",results)


def neurons(r, depth, x, arm, out):
    """Match excitatory profiles as in feedback.py, including the state check."""
    panels = {k:np.column_stack([x[g]>0 for g in group.split()]) for k,group in r.CLASSES.items()}
    flags = panels.pop("exc")
    other = np.any([f.sum(1)>=2 for f in panels.values()],axis=0)
    state = np.column_stack([(x["DCX"]+x["SOX11"])>0]+[x[g]>0 for g in "CALB1 PROX1 WFS1 GRIK4".split()])
    result = []
    for minimum in [2,3]:
        keep = (flags.sum(1)>=minimum)&(~other)&(depth>=500)
        b = np.searchsorted(np.quantile(depth[keep], np.arange(1,10)/10),depth[keep],side="right")
        y = arm[keep]
        for scheme,keys in [("identity",np.c_[b,flags[keep]]),("state",np.c_[b,flags[keep],state[keep]])]:
            _, idx = np.unique(keys,axis=0,return_inverse=True)
            idx = idx.ravel()
            sizes = np.bincount(idx*2+y,minlength=2*(idx.max()+1)).reshape(-1,2)
            w = sizes.min(1)[idx]/sizes[idx,y]
            for g in SETS[1][1].split():
                if g not in x:
                    continue
                v = x[g][keep]
                total = np.bincount(y[w>0],weights=v[w>0]).astype(int)
                m = np.bincount(y,weights=w*v*1e6/depth[keep])/w.sum()*2
                result.append([minimum,scheme,g,*np.bincount(y[w>0]),int(sizes.min(1).sum()),
                               *total,*m,m[1]/m[0] if min(m)>0 else "NA"])
    save(out/"coupling_exc.tsv",
         "min scheme gene ctrl_n loss_n overlap umi0 umi1 cpm0 cpm1 fold",result)


def main(out, variant_path):
    out.mkdir(exist_ok=True,parents=True)
    genes = sorted({g for _,targets,_,_ in SETS for g in targets.split()})
    astrostate.PANEL = sorted(set(astrostate.PANEL + genes + "DCX SOX11 CALB1 PROX1 WFS1 GRIK4".split()))
    r, paths, depth, x, arm = astrostate.read()
    bulk(paths,out)
    variant(variant_path,out)
    neurons(r,depth,x,arm,out)
    result = []
    for name,a,y,w in astrostate.designs(r,depth,x,arm):
        if name not in ("raw","exact","strict","state","alternate","high_depth"):
            continue
        for g in SETS[0][1].split():
            if g not in x:
                continue
            u = x[g][a]
            total = np.bincount(y[w>0],weights=u[w>0]).astype(int)
            weights = np.bincount(y,weights=w)
            mean = np.bincount(y,weights=w*u*1e6/depth[a])/weights
            pooled = np.bincount(y,weights=w*u*1e6)/np.bincount(y,weights=w*depth[a])
            ratios = [v[1]/v[0] if min(v)>0 else "NA" for v in (mean,pooled)]
            result.append([name,g,*np.bincount(y[w>0]),*weights,*total,*mean,*ratios])
    save(out/"coupling_astro.tsv",
         "scheme gene ctrl_n loss_n w0 w1 umi0 umi1 cpm0 cpm1 fold pooled_fold",result)


if __name__ == "__main__":
    main(Path(sys.argv[1]),Path(sys.argv[2]))
