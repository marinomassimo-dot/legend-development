"""Compare a bulk RNA target to two prespecified marker sets within each unit."""
import argparse
import csv
import sys
from pathlib import Path
from statistics import median

from assay import FOUR, GROUPS, TWO, VEHICLES, arms_for
from stability import contrast, read_designs, read_units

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


def coordinated(data, columns, rows, mode, sets):
    """Test the state marker set itself, both raw and relative to lineage.

    Mean log expression gives each marker equal weight. Cross each independent
    unit deletion with dropping at most one marker from each active set.
    No marker is silent-imputed. The target set is reserved for a separate check.
    """
    required = GROUPS[mode]
    state, lineage = sets["state"], sets["lineage"]
    if min(len(state), len(lineage)) < 2:
        raise ValueError("Use at least two markers in each set for the crossed check")
    units = [None, *sorted({u for _, u, _ in rows})]
    for axis, controls in (("state", []), ("state_minus_lineage", lineage)):
        missing = [g for g in state + controls if g not in data]
        rec = dict(mode=mode, axis=axis, missing=",".join(missing) or "-")
        if missing:
            yield rec | dict(status="incomplete_markers")
            continue
        full, values = {}, []
        failed = 0
        for omit_s in [None, *state]:
            for omit_l in [None, *controls]:
                a = [g for g in state if g != omit_s]
                b = [g for g in controls if g != omit_l]
                y = [sum(data[g][i] for g in a)/len(a) - sum(data[g][i] for g in b)/max(1, len(b))
                     for i in range(len(columns))]
                for unit in units:
                    groups = arms_for(rows, columns, required, unit)
                    if not all(groups):
                        failed += 1
                        continue
                    d = contrast(y, groups)
                    if mode == "baseline":
                        d = {"baseline": d["drug_shift"]}
                    if unit is omit_s is omit_l is None:
                        full = d
                    values.append(d)
        if not full:
            raise ValueError("Missing complete comparison")
        result = rec | dict(status="incomplete_omissions" if failed else "observed",
                            valid_configurations=len(values), invalid_configurations=failed)
        for k in ("baseline", "drug_shift", "reference_shift", "distance_gain", "interaction"):
            if k in full:
                result[k] = full[k]
                result[k+"_lo"] = min(r[k] for r in values)
                result[k+"_hi"] = max(r[k] for r in values)
        yield result


def main(args=None, stream=None):
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--mode",required=True,choices=GROUPS)
    cli.add_argument("--units",required=True,type=Path)
    cli.add_argument("--design",required=True,type=Path)
    for key in ["target","lineage","state"]:
        cli.add_argument("--"+key,nargs="+",required=True)
    cli.add_argument("--coordinated",action="store_true",help="Challenge the state set as an outcome")
    opt=cli.parse_args(args)
    designs,labels=read_designs([opt.design],GROUPS[opt.mode])
    columns,data=read_units(opt.units,labels)
    sets=panels(opt.target,opt.lineage,opt.state)
    fn = coordinated if opt.coordinated else audit
    results=list(fn(data,columns,designs[0],opt.mode,sets))
    for row in results:
        row["isoform_status"] = "gene_set_only"
    header=list(dict.fromkeys(k for row in results for k in row))
    writer=csv.DictWriter(stream or sys.stdout,fieldnames=header,delimiter="\t",
                          restval="NA",lineterminator="\n")
    writer.writeheader()
    writer.writerows(results)


if __name__=="__main__":
    main()
