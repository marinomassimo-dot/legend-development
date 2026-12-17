"""Post-selection tests. Use the original reference assay plus P17 mouse bulk data."""
import argparse
import gzip
import re
import sys
from pathlib import Path
import numpy as np
from inverse import matrix, groups, views, evaluate, dump, HERE

sys.path.insert(0,str(HERE.parent/"gene_compass_20261215"))
import replay

EXTRA = "MAL OPALIN UGT8A FA2H ERMN PLLP ASPA CLDN11 GJC2 SIRT2 ENPP6 TRF TSPAN2 CD9".split()
TARGET = "CYP19A1 PDE5A SRD5A1 SRD5A2".split()
FOCUS = ["Letrozole","Anastrozole","Tadalafil","Sildenafil Citrate","Finasteride",
         "Ondansetron","Ramipril","Methsuximide","Omeprazole","Pioglitazone·HCl"]


def context(files,idx,med,out):
    symbols={}
    with gzip.open(replay.checked(1,files/"reference_ensembl_r92"),"rt") as source:
        for line in source:
            if line.startswith(">") and (m:=re.search(r"gene_symbol:(\S+)",line)):
                symbols[line[1:].split(".")[0]]=m[1].upper()
    c,h=[replay.bulk(files,i,symbols) for i in [1,2]]
    rows=[]
    for g in EXTRA+TARGET:
        ok=g in idx and med[idx[g]]>=1
        row=dict(gene=g,kind="extra" if g in EXTRA else "target",
                 median_cpm=med[idx[g]] if g in idx else "NA")
        for code,data in [("ctx",c),("hip",h)]:
            row[code]=data[g][1] if g in data else "NA"
            row[code+"_direction"]=replay.direction(data.get(g))
        row["include"]=int(g in EXTRA and ok and row["ctx_direction"]==row["hip_direction"]==-1)
        rows.append(row)
    dump(out,"extra_genes",rows)
    keep=[r["gene"] for r in rows if r["include"]]
    if not keep:
        raise ValueError("no second myelin panel")
    return keep


def run(folder,files,out):
    ids,names,gsms,doses,veh,genes,idx,cpm,Y,Z=matrix(folder)
    med=np.median(cpm[:,veh],axis=1)
    symbols,routes,guard,panels=groups(idx,med,out)
    extra=context(files,idx,med,out)
    needed=sorted(set(symbols+sum(panels.values(),[])+extra+TARGET).intersection(idx))
    cut=Y[[idx[g] for g in needed]]
    ratio=Z[[idx[g] for g in needed]]
    def named(delta):
        return dict(zip(needed,delta,strict=True))
    veff=[named(cut[:,i]-np.median(cut[:,veh[veh!=i]],axis=1)) for i in veh]
    noise={g:float(np.median(np.abs([x[g] for x in veff]))) for g in guard}
    dump(out,"guard_noise",[dict(gene=g,median_abs_loo=noise[g],
              n_below=sum(e[g]<-.15 for e in veff),
              low=min(e[g] for e in veff),high=max(e[g] for e in veff)) for g in guard])
    results=[]
    detail=[]
    for i,name in enumerate(names):
        block=ids[i].split('.')[1]
        peers=[j for j in range(len(names)) if j!=i and j not in veh and ids[j].split('.')[1]==block]
        raw,n=views(i,cut,ratio,veh,ids)
        vv={k:named(val) for k,val in raw.items()}
        for j in veh:
            if j!=i:
                vv["single_"+gsms[j]]=named(cut[:,i]-cut[:,j])
        if peers:
            vv["active_block"]=named(cut[:,i]-np.median(cut[:,peers],axis=1))
        if name=="Letrozole":
            vv["vs_anastrozole"]=named(cut[:,i]-cut[:,names.index("Anastrozole")])
        if name=="Tadalafil":
            vv["vs_sildenafil"]=named(cut[:,i]-cut[:,names.index("Sildenafil Citrate")])
        def more(e):
            return float(np.median([e[g] for g in extra]))
        for route,pair in routes.items():
            tests={k:evaluate(e,route,pair,guard,panels) for k,e in vv.items()}
            a=tests["primary"]
            e=vv["primary"]
            bad=set(a["fail"].split(","))-{"compensation","-"}
            fits=all(e[g]>=-max(.15,noise[g]) for g in guard)
            single=[k for k in vv if k.startswith("single_")]
            result=dict(compound=name,gsm=gsms[i],vehicle=int(i in veh),block_id=block,
                       local_vehicles=n,other_exposed=len(peers),route=route,primary=a["passes"],
                       noise_floor_pass=int(not bad and fits),individual_n=len(single),
                       individual_pass=sum(tests[k]["passes"] for k in single),
                       single_core=sum(tests[k]["through_core"] for k in single),
                       single_support=sum(tests[k]["through_support"] for k in single),
                       peers_pass=tests.get("active_block",{}).get("passes","NA"),
                       core=a["core_value"],extra_median=more(e),
                       extra_min=min(e[g] for g in extra),extra_positive=sum(e[g]>0 for g in extra),
                       extra_all_omissions_min=min(more(x) for k,x in vv.items() if k.startswith("omit_")),
                       single_extra=sum(more(vv[k])>=.25 for k in single),
                       glia=a["glial"],extra_minus_glia=more(e)-a["glial"],
                       omissions_pass=sum(tests[k]["passes"] for k in tests if k.startswith("omit_")),
                       without_trf=np.median([e[g] for g in extra if g!="TRF"]),
                       without_mag_myrf=np.median([e[g] for g in ["MBP","PLP1","CNP"]]),
                       extra_vs_block=more(vv["block"]) if n else "NA",
                       extra_vs_peers=more(vv["active_block"]) if peers else "NA")
            results.append(result)
            if name in FOCUS:
                for k,x in vv.items():
                    if k.startswith(("omit_","single_")):
                        continue
                    b=tests[k]
                    combined=dict(compound=name,gsm=gsms[i],route=route,method=k,block_id=block,
                               **{g:x[g] for g in pair[0]+pair[1]+guard},
                               extra=more(x),extra_positive=sum(x[g]>0 for g in extra),
                               **{l:b[l] for l in ("core_value","support_best","glial","neuronal","synapse","other_IEG","glycolysis","respiration","ISR","heat","fail")})
                    for g in sum([gs for subset in routes.values() for gs in subset],[])+extra:
                        combined[g]=x[g]
                    detail.append(combined)
    # Keep one consistent column order across routes.
    dump(out,"followup",results)
    diagnostic(results,out)
    dump(out,"focus",detail)


def diagnostic(results,out):
    """Post hoc cell-state sensitivity, descriptive with one sample per agent."""
    data=[r for r in results if r["route"]=="axonal"]
    glia=np.array([r["glia"] for r in data])
    treated=np.array([not r["vehicle"] for r in data])
    X=np.column_stack([np.ones(len(data)),glia])
    table=[]
    for i,r in enumerate(data):
        if not treated[i]:
            continue
        row=dict(compound=r["compound"],gsm=r["gsm"],glial=glia[i])
        for set_name,key in [("primary","core"),("additional","extra_median")]:
            score=np.array([x[key] for x in data])
            row[set_name+"_raw"]=score[i]
            row[set_name+"_rank"]=1+int(np.sum(score[treated]>score[i]))
            for label,group in [("vehicle",~treated),("exposures",treated)]:
                train=group.copy()
                train[i]=False
                fit,_,rank,_=np.linalg.lstsq(X[train],score[train],rcond=None)
                if rank!=2:
                    raise ValueError("unidentifiable glia contrast")
                z=score-X@fit
                row[set_name+"_"+label+"_residual"]=z[i]
                row[set_name+"_"+label+"_within_range"]=int(min(glia[train])<=glia[i]<=max(glia[train]))
        table.append(row)
    for row in table:
        for key in list(row):
            if key.endswith("_residual"):
                row[key+"_rank"]=1+sum(x[key]>row[key] for x in table)
    dump(out,"glial_check",table)


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("inputs",type=Path)
    cli.add_argument("files",type=Path)
    cli.add_argument("out",type=Path)
    args=cli.parse_args()
    args.out.mkdir(exist_ok=True,parents=True)
    run(args.inputs,args.files,args.out)
