"""Replay WWOX gene-level directions using the published LEGEND input hashes.
Python 3.10+ and NumPy. Public archives only. See README for the design.
"""
import argparse
import csv
import gzip
import hashlib
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DRUG = HERE.parent
SKILL = DRUG.parents[3] / ".claude/skills/legend-gene-compass"
PREVIOUS = DRUG / "arc_egr1_screen_20261214/extension13"
META = (DRUG / "pioglitazone_20261215/inputs.sha256").read_text().splitlines()
sys.path[:0] = [str(SKILL / "scripts"), str(DRUG / "ganaxolone_20261123")]
from gene_compass import compare
from analyze import assigned_nuclei

STRATA = [
    ("GSE156243", "cwt", "cko", (2, 4)),
    ("GSE158682", "CRTX_S_Ctrl_", "CRTX_S_KO_", (4, 3)),
    ("GSE158681", "S_Ctrl_", "S_KO_", (2, 3)),
]
MYELIN = "MBP PLP1 MOG MAG MOBP CNP".split()
FOCUS = {
    "MFOL": MYELIN + ["MYRF"],
    "MOL": MYELIN + ["MYRF", "KCNJ10", "SLC16A1"],
    "astro": "SLC1A2 SLC1A3 SLC7A11 ATP1A2 KCNJ10 AQP4 GFAP VIM CRYAB".split(),
    "exc": "ARC EGR1 NPTX2 NPY SLC1A1 SLC12A5 KCNA1 KCNA2 SLC16A7 GRIN2C SATB2 NEUROD6 NDUFS4".split(),
    "inh": "SLC16A7 PVALB NPY GAD1 GAD2 SLC32A1 KCNC1 KCNC2 KCNA2 SLC12A5".split(),
}
EXTRA = "WWOX MYC SOX2 TUBB3 NFIB GSK3B CTNNB1 AXIN2 LEF1 GCLC GCLM GSS HMOX1 NQO1".split()
RESP = "UQCRC1 UQCRC2 UQCRFS1 UQCRB UQCRQ UQCRH UQCR10 UQCR11 CYC1".split()
PANEL = sorted(set(EXTRA + RESP + sum(FOCUS.values(), [])))
# Follow-up after inspecting the five-contrast intersection. Never count these as prespecified.
FOLLOW = {
    "exc": "ARFGEF1 ARHGAP33 SLC2A4 DOC2B AP5Z1 PCYT2",
    "inh": "ARFGEF1 ARHGAP33 SLC2A4 DOC2B",
    "astro": "GAMT GPNMB SLC2A4",
    "microglia": "GPNMB CD68",
    "MFOL": "GAMT CMTM5 DHCR24",
    "MOL": "GAMT CMTM5 DHCR24",
}
EXTENDED = {cls: FOCUS.get(cls, []) + FOLLOW.get(cls,"").split()
            for cls in sorted(set(FOCUS) | set(FOLLOW))}
SECOND = sorted(set(sum(EXTENDED.values(), [])) - set(PANEL))
# Secondary review after seeing the 0.50 sensitivity result. Freeze its own list separately.
STRICT = ["ARC", "GPNMB", "HSPB6", "RAB7B", "SETD7"]
EXPOSURE = sorted(set(PANEL + SECOND + STRICT))


def checked(i, folder):
    digest, name = META[i].split()
    if name != Path(name).name:
        raise ValueError("Unexpected filename")
    path = folder / name
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("Public input checksum mismatch: " + name)
    return path


def write(out, name, rows):
    with (out / (name + ".tsv")).open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: round(float(v), 6) if isinstance(v, (np.floating, float))
                             else v for k, v in row.items()})


def bulk(files, k, symbols, contrast=None, centered=False):
    geo, ref, ko, sizes = STRATA[k]
    if contrast is not None:
        ref, ko, sizes = contrast
    offset = 1 if k == 0 else 3
    d = defaultdict(float)
    with gzip.open(checked(k + 2, files / "geo" / geo), "rt") as source:
        names = next(source).rstrip().split("\t")[offset:]
        for row in csv.reader(source, delimiter="\t"):
            g = row[0].upper() if k == 0 else symbols.get(row[0].split(".")[0])
            if g:
                d[g] += np.array(row[offset:], float)
    a, b = ([i for i, name in enumerate(names) if name.startswith(prefix)] for prefix in (ref, ko))
    if (len(a), len(b)) != sizes:
        raise ValueError("Unexpected design")
    x = np.stack(list(d.values()))
    if k == 0:
        x = x * 1e6 / x.sum(axis=0)
    y = np.log2(1 + x)

    def shift(i):
        return y[:, [j for j in b if j != i]].mean(1) - y[:, [j for j in a if j != i]].mean(1)

    loo = np.stack([shift(i) for i in a + b])
    abundance = x[:, a+b].mean(1)
    raw = shift(None)
    if centered:
        # Alternative only. Freeze the expressed universe for each stratum.
        # Recenter even the leave-out contrasts, using their own medians.
        use = abundance >= 1
        raw = raw - np.median(raw[use])
        loo = loo - np.median(loo[:, use], axis=1, keepdims=True)
    return dict(zip(d, zip(abundance, raw, loo.min(0), loo.max(0))))


def direction(row, threshold=.25):
    if row is None or row[0] < 1 or abs(row[1]) < threshold or row[2] * row[3] <= 0:
        return 0
    return 1 if row[1] > 0 else -1


def common(group, threshold):
    covered = set.intersection(*(set(data) for data in group))
    return {g for g in covered if g != "WWOX"
            and abs(sum(direction(d[g], threshold) for d in group)) == len(group)}


def survey(files, out, wide):
    symbols = {}
    with gzip.open(checked(1, files / "reference_ensembl_r92"), "rt") as source:
        for s in source:
            if s.startswith(">") and (match := re.search(r"gene_symbol:(\S+)", s)):
                symbols[s[1:].split(".")[0]] = match[1].upper()
    with checked(0, PREVIOUS).open() as source:
        prior = {r["gene"]: float(r["org"]) for r in csv.DictReader(source, delimiter="\t")}
    org, ctx, hip = data = [bulk(files, k, symbols) for k in range(3)]
    both = common([org, ctx], .25)
    mouse = common([ctx, hip], .25)
    three = common(data, .25)
    if not set(prior) <= both or not all(abs(org[g][1]-v) < 1e-6 for g, v in prior.items()):
        raise ValueError("Prior signature did not reproduce")
    variants = [hip, bulk(files, 2, symbols, ("N_Ctrl_", "N_KO_", (2, 2))),
                bulk(files, 2, symbols, ("WT_", "KO_", (3, 2)))]
    extended = [org, ctx, *variants]
    centered = [bulk(files, i, symbols, centered=True) for i in range(3)] + [
        bulk(files, 2, symbols, ("N_Ctrl_", "N_KO_", (2, 2)), True),
        bulk(files, 2, symbols, ("WT_", "KO_", (3, 2)), True)]
    cross = []
    for threshold in (.15, .25, .50):
        base, shifted = (common(block, threshold) for block in (extended, centered))
        kept = {g for g in base & shifted if extended[0][g][1]*centered[0][g][1] > 0}
        if threshold == .50 and sorted(kept) != STRICT:
            raise ValueError("Check secondary selection against unrounded inputs")
        if threshold == .25:
            stable_genes = kept
        cross.append(dict(threshold=threshold, eligible=sum(
            all(g in d and d[g][0] >= 1 for d in extended)
            for g in org if g != "WWOX"), raw=len(base), centered=len(shifted),
            stable_both=len(kept), down=sum(org[g][1]<0 for g in kept),
            panel_raw=",".join(sorted(set(PANEL) & base)) or "none",
            panel_both=",".join(sorted(set(PANEL) & kept)) or "none"))
    write(out, "cross", cross)
    respiratory(out, extended, centered)
    contrasts = []
    for name, d in zip(("S", "N", "null"), variants):
        for g in PANEL:
            if g in d:
                avg, change, lo, hi = d[g]
                contrasts.append(dict(gene=g, model=name, abundance=avg, delta=change, omit_min=lo,
                                      omit_max=hi, direction=direction(d[g])))
    write(out, "hippocampus", contrasts)
    rows = []
    for t in (0, .25, .50):
        shared = common(data, t)
        rows.append(dict(threshold=t, fixed_panel=len(prior),
                         hip_eligible=sum(g in hip and hip[g][0] >= 1 for g in prior),
                         hip_agrees=sum(direction(hip.get(g), t)*v > 0 for g, v in prior.items()),
                         hip_opposes=sum(direction(hip.get(g), t)*v < 0 for g, v in prior.items()),
                         all_three=len(shared), retained=len(shared & prior.keys()),
                         added=len(shared - prior.keys()), mouse_pair=len(common([ctx, hip], t)),
                         organoid_cortex=len(common([org, ctx], t))))
    write(out, "coverage", rows)

    def table(genes, extra=False):
        result = []
        for g in sorted(genes):
            row = dict(gene=g, prior=int(g in prior), all_three=int(g in three),
                       mouse_pair=int(g in mouse))
            for name, d in zip(("org", "ctx", "hip"), data):
                row.update({name + "_" + label: v for label, v in
                            zip(("abundance", "delta", "min", "max"), d.get(g, ("NA",)*4))})
                row[name+"_direction"] = direction(d.get(g))
            if extra:
                for name, d in zip(("nestin","null"), variants[1:]):
                    row[name+"_direction"] = direction(d.get(g))
                    row[name+"_delta"] = d[g][1] if g in d else "NA"
                row["stable_five"] = int(g != "WWOX" and abs(sum(
                    direction(d.get(g)) for d in extended+centered)) == 10)
            result.append(row)
        return result

    write(out, "panel", table(PANEL))
    write(out, "strong_context", table(STRICT + ["SIRT5", "GLS"], True))
    stable_rows = []
    for gene in sorted(stable_genes):
        row = dict(gene=gene, original_panel=int(gene in PANEL), followed=int(gene in SECOND))
        for name, d, adjusted in zip(("org","ctx","hip","nestin","null"), extended, centered):
            row[name] = d[gene][1]
            row[name+"_centered"] = adjusted[gene][1]
        stable_rows.append(row)
    write(out, "stable", stable_rows)
    if wide:
        write(out, "universe", table(set.union(*(set(d) for d in data)), True))
    return data


def respiratory(out, extended, centered):
    # Reuse the full prespecified nuclear-subunit definitions and aliases.
    import runpy
    prior = runpy.run_path(str(DRUG / "pioglitazone_20261215/replay.py"))
    rows = []
    for group in ("I", "II", "III", "IV", "V"):
        genes = prior["SUB"][group].split()
        def mapped(d):
            return {g: d.get(g, d.get(prior["ALIAS"].get(g, g))) for g in genes}
        observed = [mapped(d) for d in extended]
        adjusted = [mapped(d) for d in centered]
        keep = [g for g in genes if all(d[g] is not None and d[g][0] >= 1 for d in observed)]
        stable = [g for g in keep if all(direction(d[g]) == -1 for d in observed)]
        stable_both = [g for g in stable if all(direction(d[g]) == -1 for d in adjusted)]
        row = dict(group=group, eligible=len(keep), total=len(genes),
                   five_down=",".join(stable) or "none", centered_too=",".join(stable_both) or "none")
        for name, d in zip(("org","ctx","hip","nestin","null"), observed):
            row[name] = np.median([d[g][1] for g in keep])
        rows.append(row)
    write(out, "respiration", rows)


def standardized(ctrl, ko):
    """Common UMI-bin weights using the smaller nucleus count in each bin."""
    pieces = []
    for low, high in ((500, 1000), (1000, 2000), (2000, 4000), (4000, 8000), (8000, np.inf)):
        values, n = [], []
        for depth, counts in (ctrl, ko):
            mask = (depth >= low) & (depth < high)
            n.append(int(mask.sum()))
            if n[-1]:
                values.append(1e6*counts[mask].sum()/depth[mask].sum())
        if min(n):
            pieces.append((min(n), values))
    if not pieces:
        return 0, "NA", "NA"
    weights, pairs = zip(*pieces)
    return sum(weights), *np.average(pairs, axis=0, weights=weights)


def nuclear(files, out, *, targets_by_class=EXTENDED, prefix=""):
    # Reuse the repository classifier. Remove overlap for a given focal gene
    # without removing every marker of a class. A gene's arm always uses the same rule.
    for i in range(8, 14):
        checked(i, files / "geo/GSE158684")
    wanted = sorted(set(sum(targets_by_class.values(), [])))
    symbols = {g: g.capitalize() for g in wanted}
    full = totals(files, symbols.values())
    # Each pass uses all nine classes. GAD1, GAD2 and SLC32A1 need separate exclusions.
    passes = [(), ("Slc1a2", "Satb2", "Mog", "Mag", "Gad1"), ("Aqp4", "Gad2"), ("Slc32a1",)]
    rows, mixtures = [], []
    for excluded in passes:
        relevant = [g for g in wanted if not excluded or symbols[g] in excluded]
        if not relevant:
            continue
        parts = {(arm, group): (depth, counts)
                 for arm, group, depth, counts in assigned_nuclei(
                     files, [], [], [symbols[g] for g in relevant], exclude_markers=excluded)}
        groups = [cls for arm, cls in parts if arm == "ctrl"]
        for g in relevant:
            name = symbols[g]
            rule = ",".join(excluded) or "original"
            if not all(name in counts for depth, counts in parts.values()):
                raise ValueError("No matching nuclear feature " + name)
            for cls, targets in targets_by_class.items():
                if g not in targets:
                    continue
                row = dict(gene=g, group=cls, markers_removed=rule)
                sides = []
                for arm in ("ctrl", "ko"):
                    depth, counts = parts[arm, cls]
                    v = counts[name]
                    sides.append((depth, v))
                    row[arm + "_n"] = len(depth)
                    row[arm + "_positive"] = int((v > 0).sum())
                    row[arm + "_umi"] = int(v.sum())
                    row[arm + "_cpm"] = 1e6*v.sum()/depth.sum()
                n, ref, mut = standardized(*sides)
                row.update(overlap=n, ctrl_std=ref, ko_std=mut,
                           sparse=int(n < 20 or min(row["ctrl_positive"], row["ko_positive"]) < 10))
                rows.append(row)
            # Fixed class weights over assigned nuclei, plus the raw retained population.
            ab = []
            for arm in ("ctrl", "ko"):
                depth = np.array([parts[arm, c][0].sum() for c in groups])
                signal = np.array([parts[arm, c][1][name].sum() for c in groups])
                total, by_gene = full[arm]
                if depth.sum() > total or signal.sum() > by_gene[name]:
                    raise ValueError("nuclei counted more than once")
                if depth.sum() < total:
                    depth = np.append(depth, total - depth.sum())
                    signal = np.append(signal, by_gene[name] - signal.sum())
                else:
                    raise ValueError("expected retained but unassigned nuclei")
                ab.append((depth/depth.sum(), 1e6*signal/depth))
            (a, x), (b, y) = ab
            ref, mut = a@x, b@y
            change = ((a+b)/2)@(y-x)
            mix = ((x+y)/2)@(b-a)
            if not np.isclose(mut-ref, change+mix):
                raise ValueError("mixture decomposition failed")
            mixtures.append(dict(gene=g, markers_removed=rule, ctrl_retained=ref, ko_retained=mut,
                                 within=change, composition=mix))
    write(out, prefix + "pools", rows)
    write(out, prefix + "composition", mixtures)


def strongest(files, out):
    """Secondary analysis of the five hits from the 0.50 sensitivity check."""
    # Rab7 and Rab7b are separate features. Retain the former as an assay comparator.
    classes = "exc inh astro microglia OPC COP NFOL MFOL MOL".split()
    nuclear(files, out, targets_by_class={k: STRICT + ["RAB7"] for k in classes},
            prefix="strong_")


def totals(files, wanted):
    """Include every retained nucleus, even those below the assignment threshold."""
    result = {}
    for arm in ("ctrl", "ko"):
        prefix = files / "geo/GSE158684" / ("GSE158684_" + arm + "_filtered_")
        with gzip.open(str(prefix)+"features.tsv.gz", "rt") as f:
            names = [s.split("\t")[1] for s in f]
        with gzip.open(str(prefix)+"matrix.mtx.gz", "rt") as f:
            dim = next(s for s in f if not s.startswith("%"))
            ng, nc, nt = map(int, dim.split())
            matrix = np.fromstring(f.read(), dtype=np.int64, sep=" ").reshape(-1, 3)
        if ng != len(names) or nt != len(matrix):
            raise ValueError("input shape")
        depth = np.bincount(matrix[:, 1]-1, weights=matrix[:, 2], minlength=nc)
        sel = depth[matrix[:, 1]-1] >= 500
        counts = np.bincount(matrix[sel, 0]-1, weights=matrix[sel, 2], minlength=ng)
        result[arm] = (depth[depth >= 500].sum(),
                       {g: sum(x for name, x in zip(names, counts) if name == g) for g in wanted})
        del matrix
    return result


def strata_check(files, out):
    """Test within excitatory assignments with alternate marker bins, no inferred lineage."""
    markers = ["Prox1", "Wfs1", "Grik4"]
    probes = ["Slc16a7", "Npy", "Arc", "Egr1", "Nptx2", "Arfgef1", "Arhgap33", "Slc2a4"]
    controls = ["Map2", "Rbfox3", "Snap25", "Syn1", "Syt1", "Dlg4", "Tubb3", "Slc17a7"]
    rows = []
    for arm, cls, depth, counts in assigned_nuclei(files, [], [], markers+probes+controls+["Cyc1","Uqcr10","Uqcr11"]):
        if cls != "exc":
            continue
        masks = {g: counts[g] > 0 for g in markers}
        masks["any"] = depth > 0
        for label, sel in masks.items():
            total = depth[sel].sum()
            if total == 0:
                raise ValueError("empty stratum")
            for g in probes+controls+["Cyc1","Uqcr10","Uqcr11"]:
                x = counts[g][sel]
                rows.append(dict(group=label, arm=arm, gene=g.upper(), role="reference" if g in controls else "probe",
                                 n=len(x), positive=int((x > 0).sum()), umi=int(x.sum()), cpm=1e6*x.sum()/total))
    write(out, "sensitivity", rows)


def transfer(folder, out, data):
    """Independent genotype. Descriptive only, two libraries per arm and region."""
    counts = defaultdict(float)
    with gzip.open(checked(5, folder), "rt") as source:
        rows = csv.reader(source, delimiter="\t")
        names = next(rows)[3:]
        for row in rows:
            counts[row[2].upper()] += np.array(row[3:], float)
    denom = sum(counts.values()) / 1e6
    results = []
    for region, d in zip(("COR", "HIP"), data[1:]):
        groups = [[i for i, name in enumerate(names) if name.startswith(region+g+"_"+t)]
                  for g in ("WT", "KO") for t in ("V", "P")]
        if list(map(len, groups)) != [2]*4:
            raise ValueError("Unexpected arm sizes")
        wt, _, ko, kop = groups
        for gene in EXPOSURE:
            if gene not in counts or np.mean((counts[gene]/denom)[sum(groups, [])]) < 1:
                continue
            y = np.log2(1+counts[gene]/denom)
            vals = [y[idx].mean() for idx in groups]
            sign = direction(d.get(gene))
            res = compare(sign, *vals)
            if not sign:
                res["concordant"] = "NA"
            min_aligned = min((y[i]-y[j])*sign for i in ko for j in wt) if sign else None
            results.append(dict(region=region, gene=gene, wwox_direction=sign, **res,
                                aligned_all=int(min_aligned >= .25) if sign else "NA",
                                rises_all=int(min(y[kop]) > max(y[ko])),
                                closer_all=int(all(abs(y[i]-y[j]) > abs(y[t]-y[j])
                                                   for i in ko for j in wt for t in kop))))
    write(out, "transfer", results)


def reference_only(folder, out):
    """Stress-test guard interpretation in the existing screen. No mutant arm."""
    sys.path.insert(0, str(PREVIOUS.parent))
    import screen
    ids, names, _, vehicle, *_ = screen.load(folder)
    rows = screen.data(folder / "GSE110256_combined.count.txt.gz", screen.COUNTS)
    if next(rows)[8:] != ids:
        raise ValueError("Reference sample order")
    counts = defaultdict(float)
    total = np.zeros(len(ids))
    for row in rows:
        values = np.array(row[8:], float)
        total += values
        if row[3].upper() in EXPOSURE:
            counts[row[3].upper()] += values
    with (PREVIOUS.parent / "profiles.tsv").open() as f:
        selected = {r["compound"] for r in csv.DictReader(f, delimiter="\t") if r["selective"] == "1"}
    active = [j for j in range(len(ids)) if j not in vehicle]
    if len(active) != 218 or not selected <= set(names):
        raise ValueError("Previous screen identity")
    results = []
    for gene in EXPOSURE:
        row = dict(gene=gene, vehicle_median_cpm="NA", usable=0, floor="NA",
                   below_0_15="NA", below_floor="NA", prior_three_below="NA",
                   pioglitazone_shift="NA")
        if gene in counts:
            x = 1e6*counts[gene]/total
            row["vehicle_median_cpm"] = np.median(x[vehicle])
            if row["vehicle_median_cpm"] >= 1:
                y = np.log2(1+x)
                shifts = y - np.median(y[vehicle])
                floor = min(-.15, min(y[j] - np.median(y[vehicle[vehicle != j]]) for j in vehicle))
                pio, = [j for j in active if names[j].lower().startswith("pioglitazone")]
                row.update(usable=1, floor=floor,
                           below_0_15=sum(shifts[active] < -.15),
                           below_floor=sum(shifts[active] < floor),
                           prior_three_below=sum(shifts[j] < floor for j in active if names[j] in selected),
                           pioglitazone_shift=shifts[pio])
        results.append(row)
    write(out, "reference", results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path)
    parser.add_argument("exposure", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("reference", type=Path, help="GSE110256 public cortical screen")
    parser.add_argument("--wide", action="store_true", help="Also write all symbol-level contrasts")
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    data = survey(args.files, args.out, args.wide)
    transfer(args.exposure, args.out, data)
    reference_only(args.reference, args.out)
    nuclear(args.files, args.out)
    strata_check(args.files, args.out)
    strongest(args.files, args.out)


if __name__ == "__main__":
    main()
