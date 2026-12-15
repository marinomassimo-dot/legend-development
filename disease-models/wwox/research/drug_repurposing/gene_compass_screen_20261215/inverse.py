"""Descriptive reference-only screen. Inputs and controls from the public 2026-12-14 screen."""
import argparse
import csv
import sys
from pathlib import Path
from collections import defaultdict

import numpy as np

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "arc_egr1_screen_20261214"
SKILL = HERE.parents[4] / ".claude/skills/legend-gene-compass/scripts"
sys.path[:0] = [str(OLD), str(SKILL)]
import screen
import direction as gc

# Components are constrained to the active Gene Compass cards at this revision.
ROUTES = {
    "inhibition": ("inhibition", ["receptor_delivery", "ionic_reserve"]),
    "axonal": ("myelin", ["axons"]),
    "plasticity": ("plasticity", ["energy", "creatine"]),
}
# Broad identity shifts are rivals, not covariates to subtract automatically.
BACK = {
    "neuronal": "RBFOX3 MAP2 STMN2 TUBB3 NEFL NEFM ELAVL3 ELAVL4",
    "glial": "SOX10 OLIG1 OLIG2 PDGFRA CSPG4 NKX2-2 GPR17 BCAS1",
    "astrocytic": "ALDH1L1 AQP4 SLC1A3 GLUL GFAP S100B",
    "interneuron": "DLX1 DLX2 DLX5 DLX6 GAD2 SLC6A1 LHX6",
}
SEED = 2181215


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def dump(out, name, rows):
    screen.write(out, name, rows)


def matrix(folder):
    ids, names, gsms, vehicle, small, cp, rat, _ = screen.load(folder)
    it = screen.data(folder / "GSE110256_combined.count.txt.gz", screen.COUNTS)
    if next(it)[8:] != ids:
        raise ValueError("library order")
    by_gene = defaultdict(float)
    all_rows = []
    for r in it:
        values = np.asarray(r[8:], float)
        all_rows.append(values)
        by_gene[r[3].strip().upper()] += values
    genes = sorted(by_gene)
    idx = {g:i for i,g in enumerate(genes)}
    raw = np.stack(all_rows)
    common = raw[(raw>0).all(axis=1)]
    ratio = np.median(common/np.exp(np.mean(np.log(common),axis=1))[:,None],axis=0)
    den = ratio/np.median(ratio)*np.median(raw.sum(axis=0))
    counts = np.stack([by_gene[g] for g in genes])
    cpm = counts*1e6/raw.sum(axis=0)
    y = np.log2(1 + cpm)
    alt = np.log2(1 + counts*1e6/den)
    for i,g in enumerate(small):
        np.testing.assert_allclose([y[idx[g]], alt[idx[g]]], [cp[i],rat[i]],atol=1e-10)
    doses = {(r["gsm"],r["compound"]):float(r["nominal_uM"]) for r in read(OLD/"exposures.tsv")}
    if len(doses)!=218 or set(doses)!={(gsms[j],n) for j,n in enumerate(names) if j not in vehicle}:
        raise ValueError("exposure labels")
    return ids, names, gsms, doses, vehicle, genes, idx, cpm, y, alt


def groups(idx, med, out):
    report = gc.report("ctx")
    by_module = defaultdict(list)
    symbols = sorted(gc.directions("ctx"))
    if len(symbols)!=107:
        raise ValueError("Revisit scope after changing catalogue")
    def eligible(g):
        return g in idx and med[idx[g]] >= 1
    for r in report:
        g = r["gene"]
        if not eligible(g):
            continue
        if r["severity"] and r["direction"]==-1:
            by_module[r["module"]].append(g)
        if r["role"]=="protect_hypothesis" and r["direction"]==1:
            by_module["guard"].append(g)
    panels = {k: v.split() for k,v in screen.PANELS.items()}
    for key,gs in BACK.items():
        panels[key]=[g for g in gs.split() if eligible(g)]
    if not all(panels.values()):
        raise ValueError("uncovered reference panel")
    routes = {route:(sorted(by_module[k]),sorted(g for s in subs for g in by_module[s]))
              for route,(k,subs) in ROUTES.items()}
    if [tuple(map(len,r)) for r in routes.values()] != [(3,2),(5,1),(2,2)]:
        raise ValueError("changed route coverage")
    guard = sorted(by_module["guard"])
    if guard != ["HSPB6","NPTX2","NPY","SLC2A4"]:
        raise ValueError("changed guard coverage")
    coverage = []
    for g in sorted(set(symbols) | set(sum(panels.values(),[]))):
        rr = [r for r in report if r["gene"]==g]
        use = [k+"_"+label for k,pair in routes.items() for label,gs in zip(["core","support"],pair) if g in gs]
        use += [k for k,gs in panels.items() if g in gs]
        if g in guard:
            use.append("guard")
        coverage.append(dict(gene=g,compass=int(g in symbols),median_cpm=med[idx[g]] if g in idx else "NA",
                             usable=int(eligible(g)),direction=rr[0]["direction"] if rr else "NA",
                             modules=",".join(r["module"] for r in rr) or "comparator",
                             roles=",".join(r["role"] for r in rr) or "comparator",use=",".join(use) or "audit"))
    dump(out,"coverage",coverage)
    return symbols, routes, guard, panels


def evaluate(e, route, pair, guard, panels, threshold=.25, tolerance=.15):
    core, support = [[e[g] for g in gs] for gs in pair]
    mean = {k:np.mean([e[g] for g in gs]) for k,gs in panels.items()}
    c = min(core) if route=="plasticity" else np.median(core)
    s = max(support)
    early = mean["other_IEG"]
    specific = route!="plasticity" or c-early >= .15
    gates = dict(core=c>=threshold and min(core)>=-.15 and specific,
                 support=s>=.6*threshold and min(support)>=-.15,
                 compensation=min(e[g] for g in guard)>=-tolerance,
                 physiology=min(mean[k] for k in ("glycolysis","respiration","synapse"))>=-.15,
                 activity=-.25<=early<=.5 and max(e["ARC"],e["EGR1"])>=-.25,
                 stress=max(mean["heat"],mean["ISR"])<=.25)
    safe = all(v for k,v in gates.items() if k not in ("core","support"))
    stages = {}
    ok = True
    for k,v in gates.items():
        ok = ok and v
        stages["through_"+k]=int(ok)
    return dict(core_value=c,support_best=s,bottleneck=min(c,s/.6),
                core_min=min(core),support_min=min(support),core_guarded=int(gates["core"] and safe),
                protected_min=min(e[g] for g in guard),below=",".join(g for g in guard if e[g]<-tolerance) or "-",
                high=",".join(g for g in guard if e[g]>.50) or "-",
                early_drop=",".join(g for g in ("ARC","EGR1") if e[g]<-.25) or "-",
                fail=",".join(k for k,v in gates.items() if not v) or "-",
                passes=int(ok),**stages,**mean)


def views(i, y, z, veh, ids):
    ref = [j for j in veh if j!=i]
    block = [j for j in ref if ids[j].split('.')[1]==ids[i].split('.')[1]]
    def diff(x,base):
        return x[:,i]-np.median(x[:,base],axis=1)
    result = {"primary":diff(y,ref),"ratio":diff(z,ref)}
    for j in ref:
        result["omit_"+str(j)]=diff(y,[k for k in ref if k!=j])
    if block:
        result["block"]=diff(y,block)
    return result, len(block)


def matched(out, Y, med, idx, veh, genes, panels, routes, gc_symbols, rows, n=2000):
    """Match individual markers by baseline abundance and vehicle MAD.
    Each draw uses the same genes across all drugs. This is a specificity stress
    test. It breaks coexpression, and is not a calibrated error probability.
    """
    allowed = np.array([i for i,g in enumerate(genes) if med[i]>=1 and g and
                        g not in gc_symbols and g not in panels and g!="NA"],int)
    ctr = np.median(Y[:,veh],axis=1)
    mad = np.median(np.abs(Y[:,veh]-ctr[:,None]),axis=1)
    candidates = [i for i in range(Y.shape[1]) if i not in veh]
    delta = (Y-ctr[:,None])[:,candidates]
    result = []
    rng = np.random.default_rng(SEED)
    for route,(core,_) in routes.items():
        pick = []
        for g in core:
            j=idx[g]
            dist=((ctr[allowed]-ctr[j])/.5)**2+((mad[allowed]-mad[j])/.1)**2
            choices=allowed[np.argsort(dist,kind="stable")[:100]]
            sampled=rng.choice(choices,n)
            if pick:
                clash= (np.stack(pick)==sampled).any(axis=0)
                while clash.any():
                    sampled[clash]=rng.choice(choices,int(clash.sum()))
                    clash=(np.stack(pick)==sampled).any(axis=0)
            pick.append(sampled)
        sample=delta[np.stack(pick)]
        null_core = sample.min(axis=0) if route=="plasticity" else np.median(sample,axis=0)
        obs=np.array([r["core_value"] for r in rows if r["route"]==route])
        if len(obs)!=len(candidates):
            raise ValueError("matched drug order")
        peak=null_core.max(axis=1)
        for k,r in enumerate(r for r in rows if r["route"]==route):
            result.append(dict(route=route,gsm=r["gsm"],compound=r["compound"],core_value=obs[k],
                     same_drug_ge=np.mean(null_core[:,k]>=obs[k]),any_drug_ge=np.mean(peak>=obs[k]),
                     draws=n,pool_per_gene=100))
    dump(out,"matched",result)

def run(folder,out):
    out.mkdir(exist_ok=True,parents=True)
    ids,names,gsms,doses,veh,genes,idx,cpm,Y,Z=matrix(folder)
    med=np.median(cpm[:,veh],axis=1)
    symbols,routes,guard,panels=groups(idx,med,out)
    use=sorted(set(symbols) | set(sum(panels.values(),[])))
    sub=[g for g in use if g in idx]
    si=[idx[g] for g in sub]
    drugs,controls,shifts,summary=[],[],[],[]
    sampled=[]
    all_tests={}
    for i,name in enumerate(names):
        ref = i in veh
        data,n=views(i,Y[si],Z[si],veh,ids)
        eff={k:dict(zip(sub,d,strict=True)) for k,d in data.items()}
        meta=dict(compound=name,gsm=gsms[i],nominal_uM=doses.get((gsms[i],name),"NA"))
        e=eff["primary"]
        record=gc.report("ctx", effects={g:(None,{"drug_shift":e[g]}) for g in symbols
                                        if g in idx and med[idx[g]]>=1}, model="reference")
        warned={r["gene"] for r in record if "check_loss_of_compensation" in r["assessment"]}
        if warned!={g for g in guard if e[g]<0}:
            raise ValueError("unmatched guard signs")
        if not ref:
            shifts.append(dict(**meta,**{g:e.get(g,"NA") for g in symbols}))
        for route,pair in routes.items():
            tests={k:evaluate(x,route,pair,guard,panels) for k,x in eff.items()}
            a=tests["primary"]
            omissions=[v for k,v in tests.items() if k.startswith("omit_")]
            result=dict(**meta,route=route,**a,
                 compensation_alert=",".join(sorted(warned)) or "-",
                 ratio=tests["ratio"]["passes"],omit=sum(x["passes"] for x in omissions),
                 ratio_core=tests["ratio"]["core_guarded"],omit_core=sum(x["core_guarded"] for x in omissions),
                 block_n=n,block=tests.get("block",{}).get("passes","NA"),
                 block_core=tests.get("block",{}).get("core_guarded","NA"),
                 block_fail=tests.get("block",{}).get("fail","NA"),
                 robust=int(all(x["passes"] for x in tests.values()) and n>0),
                 robust_core=int(all(x["core_guarded"] for x in tests.values()) and n>0))
            (controls if ref else drugs).append(result)
            if ref:
                continue
            all_tests[gsms[i],route]=[(k,x) for k,x in tests.items()]
            for threshold,tolerance in ((.15,.15),(.35,.15),(.25,.05),(.25,.25),(.15,.25)):
                b=evaluate(e,route,pair,guard,panels,threshold,tolerance)
                sampled.append(dict(**meta,route=route,threshold=threshold,tolerance=tolerance,
                                    core_guarded=b["core_guarded"],passes=b["passes"]))
    dump(out,"screen",drugs)
    dump(out,"vehicles",controls)
    dump(out,"effects",shifts)
    for route in routes:
        for unit,rows in [("drug",drugs),("vehicle",controls)]:
            data=[r for r in rows if r["route"]==route]
            keys=[k for k in data[0] if k.startswith("through_")]+["core_guarded","robust","robust_core"]
            summary.append(dict(route=route,unit=unit,n=len(data),**{k:sum(r[k] for r in data) for k in keys}))
    dump(out,"funnel",summary)
    cutoffs=[]
    for route in routes:
        for t,u in sorted({(x["threshold"],x["tolerance"]) for x in sampled}):
            rr=[x for x in sampled if x["route"]==route and x["threshold"]==t and x["tolerance"]==u]
            cutoffs.append(dict(route=route,threshold=t,tolerance=u,core_guarded=sum(x["core_guarded"] for x in rr),
                            passes=sum(x["passes"] for x in rr),hits="|".join(sorted(x["compound"] for x in rr if x["passes"])) or "-"))
    dump(out,"sensitivity",cutoffs)
    focus=[]
    for r in drugs:
        if r["through_core"] or r["passes"] or r["robust_core"]:
            for key,x in all_tests[r["gsm"],r["route"]]:
                focus.append(dict(compound=r["compound"],route=r["route"],method=key,
                                  **{k:x[k] for k in ("core_value","support_best","protected_min","below","fail","passes")}))
    if focus:
        dump(out,"challenges",focus)
    matched(out,Y,med,idx,veh,genes,set(sum(panels.values(),[])),routes,set(symbols),drugs)


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("inputs",type=Path)
    cli.add_argument("out",type=Path)
    args=cli.parse_args()
    run(args.inputs,args.out)
