"""Secondary cross-check on public pooled hippocampal nuclei. No independent units."""
import argparse
from pathlib import Path
import numpy as np
from challenge import replay
from inverse import read, dump


def run(files,out):
    for k in range(8,14):
        replay.checked(k,files/"geo/GSE158684")
    extras=[r["gene"] for r in read(out/"extra_genes.tsv") if r["include"]=="1"]
    myelin=[r["gene"] for r in read(out/"coverage.tsv") if "axonal_core" in r["use"]]
    all_g = myelin+extras+["CMTM5"]
    # Mag and Enpp6 overlap the original assignments. Test removing both, then
    # additionally remove Mog and Opalin, as the earlier Mag sensitivity did.
    rows=[]
    for excluded in [(),("Mag","Enpp6"),("Mag","Enpp6","Mog","Opalin")]:
        parts={(arm,cls):(depth,counts) for arm,cls,depth,counts in replay.assigned_nuclei(
             files, [], [], [g.capitalize() for g in all_g], exclude_markers=excluded)}
        for cls in ["OPC","COP","NFOL","MFOL","MOL"]:
            for gene in all_g:
                r=dict(group=cls,gene=gene,role="core" if gene in myelin else "extra" if gene in extras else "support",
                       omit=",".join(excluded) or "none")
                sides=[]
                for arm in ("ctrl","ko"):
                    depth,counts=parts[arm,cls]
                    y=counts[gene.capitalize()]
                    sides.append((depth,y))
                    r[arm+"_n"]=len(y)
                    r[arm+"_positive"]=int(np.sum(y>0))
                    r[arm+"_cpm"]=1e6*y.sum()/depth.sum()
                overlap,x,y=replay.standardized(*sides)
                r.update(overlap=overlap,ctrl_std=x,ko_std=y,
                         sparse=int(overlap<20 or min(r["ctrl_positive"],r["ko_positive"])<10))
                rows.append(r)
    dump(out,"lineage",rows)
    # Duplicating the two uncertain inhibitory markers would overstate support.
    # Ask if any exposure with acceptable guards increases the Kv3.1 marker alone.
    e={x["gsm"]:x for x in read(out/"effects.tsv")}
    comparison=[]
    for r in read(out/"screen.tsv"):
        if r["route"]!="inhibition":
            continue
        bad=set(r["fail"].split(","))-{"core","support","-"}
        a=e[r["gsm"]]
        comparison.append(dict(compound=r["compound"],gsm=r["gsm"],guards=int(not bad),
                kcnc1=a["KCNC1"],gad1=a["GAD1"],slc32a1=a["SLC32A1"],
                arfgef1=a["ARFGEF1"],atp1a2=a["ATP1A2"],
                guards_with_kcnc1=int(not bad and float(a["KCNC1"])>=.25),
                guards_with_delivery=int(not bad and float(a["ARFGEF1"])>=.25),
                guards_with_pump=int(not bad and float(a["ATP1A2"])>=.25)))
    dump(out,"mechanisms",comparison)


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("files",type=Path)
    cli.add_argument("out",type=Path)
    args=cli.parse_args()
    run(args.files,args.out)
