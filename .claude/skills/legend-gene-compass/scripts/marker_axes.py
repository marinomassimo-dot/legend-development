"""Compare a bulk RNA target to two prespecified marker sets within each unit."""
import argparse
import csv
import sys
from pathlib import Path
from statistics import median

from stability import FOUR, TWO, arms_for, contrast, read_designs, read_units

VEHICLES = (FOUR[0], FOUR[2])
GROUPS = {"baseline": VEHICLES, "reference": TWO, "four": FOUR}


def panels(target, lineage, state):
    used = set()
    sets = {}
    for label, genes in (("target",target), ("lineage",lineage), ("state",state)):
        names = [g.strip().upper() for g in genes]
        if (not names or not all(names) or used.intersection(names)
                or len(names) != len(set(names))):
            raise ValueError("Supply three nonempty, disjoint lists of unique genes")
        used.update(names)
        sets[label] = names
    return sets


def summarize(genes, data):
    present = [g for g in genes if g in data]
    coverage = f"{len(present)}/{len(genes)}"
    values = [median(v) for v in zip(*(data[g] for g in present), strict=True)]
    return values, coverage, ",".join(present) or "-", len(present)


def audit(data, columns, rows, mode, sets):
    """Fixed membership, equal weight per unit. Never impute an undetected axis."""
    required = GROUPS[mode]
    summary = {k:summarize(genes,data) for k,genes in sets.items()}
    y, cov, names, n = summary["target"]
    for axis in ("raw","lineage","state"):
        z, acov, anames, m = ([0]*len(y),"-","-",0) if axis=="raw" else summary[axis]
        rec = dict(mode=mode, target_coverage=cov, target_used=names, axis=axis,
                   axis_coverage=acov, axis_used=anames)
        if n != len(sets["target"]):
            yield rec | dict(status="incomplete_target")
            continue
        if axis!="raw" and m*2 < len(sets[axis]):
            yield rec | dict(status="low_axis_coverage")
            continue
        values = [a-b for a,b in zip(y,z,strict=True)]
        full, omitted, failed = {}, [], 0
        for unit in [None, *sorted({u for _,u,_ in rows})]:
            groups = arms_for(rows,columns,required,unit)
            if not all(groups):
                failed+=1
                continue
            result = contrast(values,groups)
            if mode=="baseline":
                result = {"baseline":result["drug_shift"]}
            if unit is None:
                full = result
            else:
                omitted.append(result)
        fields = [k for k in ("baseline","drug_shift","reference_shift","distance_gain",
                              "interaction") if k in full]
        result = rec | dict(status="incomplete_omissions" if failed else "observed",
                            valid_omissions=len(omitted), invalid_omissions=failed)
        for k in fields:
            result[k] = full[k]
            result[k+"_lo"] = min((r[k] for r in omitted),default="NA")
            result[k+"_hi"] = max((r[k] for r in omitted),default="NA")
        yield result


def main(args=None, stream=None):
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--mode",required=True,choices=GROUPS)
    cli.add_argument("--units",required=True,type=Path)
    cli.add_argument("--design",required=True,type=Path)
    for key in ["target","lineage","state"]:
        cli.add_argument("--"+key,nargs="+",required=True)
    opt=cli.parse_args(args)
    designs,labels=read_designs([opt.design],GROUPS[opt.mode])
    columns,data=read_units(opt.units,labels)
    sets=panels(opt.target,opt.lineage,opt.state)
    results=list(audit(data,columns,designs[0],opt.mode,sets))
    header=list(dict.fromkeys(k for row in results for k in row))
    writer=csv.DictWriter(stream or sys.stdout,fieldnames=header,delimiter="\t",
                          restval="NA",lineterminator="\n")
    writer.writeheader()
    writer.writerows(results)


if __name__=="__main__":
    main()
