"""Descriptive within-stratum controls. Selection uses untreated samples only."""
import csv
import math
from dataclasses import dataclass
from statistics import median


def add_options(cli):
    cli.add_argument("--background", help="Unfiltered eligible genes in this assay, excluding the signature")
    cli.add_argument("--selection", help="Baseline-only table for targets and controls, separate from evaluation")
    cli.add_argument("--neighbors", type=int, default=100, help="Size of the nearest-gene sensitivity")
    cli.add_argument("--level-window", type=float, default=.5, help="Reference expression tolerance")
    cli.add_argument("--gap-window", type=float, default=.15, help="Signed initial gap tolerance")
    cli.add_argument("--min-gap", type=float, default=.25, help="Minimum absolute initial gap")
    cli.add_argument("--min-controls", type=int, default=20, help="Flag sparse matches below this count")
    cli.add_argument("--pairs-out", help="Write selected comparator identities and contrasts to a new TSV")


@dataclass(frozen=True)
class Baseline:
    level: float
    gap: float

    @classmethod
    def from_means(cls, reference, mutant):
        return cls(reference, mutant - reference)


def at_least(a, b):
    return a >= b or math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12)


def empty(status):
    row = dict(match_status=status, match_mode="NA", select_level="NA", select_gap="NA",
               control_pool="NA", target_gain="NA", target_oriented="NA")
    for group in ("bounded", "nearest"):
        for field in ("n", "level_delta", "gap_delta", "confirmed_n", "closer_n",
                      "gain_median", "gain_excess", "gain_ge", "oriented_median",
                      "oriented_ge", "joint_ge", "within_n"):
            row[group+"_"+field] = "NA"
    return row


def summarize(group, matches, target, sign, min_gap):
    """Retain the selected denominator even when the evaluation gap fails to replicate."""
    if not matches:
        return {group+"_n": 0}
    out = {"n": len(matches), "within_n": sum(r["within"] for r in matches),
           "level_delta": median(r["level_delta"] for r in matches),
           "gap_delta": median(r["gap_delta"] for r in matches)}
    oriented = [r["oriented"] for r in matches]
    out["oriented_median"] = median(oriented)
    out["oriented_ge"] = sum(at_least(x, target["target_oriented"]) for x in oriented)
    if target["target_gain"] != "NA":
        gains = [r["gain"] for r in matches]
        out.update(confirmed_n=sum(at_least(sign*r["eval_gap"], min_gap) for r in matches),
                   closer_n=sum(x > 0 for x in gains), gain_median=median(gains),
                   gain_excess=target["target_gain"]-median(gains),
                   gain_ge=sum(at_least(x, target["target_gain"]) for x in gains),
                   joint_ge=sum(at_least(x, target["target_gain"]) and
                                at_least(y, target["target_oriented"]) for x, y in zip(gains, oriented)))
    return {group+"_"+k: v for k, v in out.items()}


def match(gene, sign, target, baselines, controls, opt, audit):
    """The sign is fixed before scoring. A positive oriented shift opposes the lesion."""
    four = "interaction" in target
    mode = ("separate_baseline" if opt.selection else "same_baseline") if four else "projection"
    row = empty("matched")
    row["match_mode"] = mode
    if not sign:
        return dict(row, match_status="no_stable_anchor")
    start = baselines[gene]
    row.update(select_level=start.level, select_gap=start.gap)
    if not at_least(sign*start.gap, opt.min_gap):
        return dict(row, match_status="discordant_or_small_baseline")
    metric = "interaction" if four else "drug_shift"
    row["target_oriented"] = -sign*target[metric]
    if four:
        row["target_gain"] = target["distance_gain"]
    # Fix all memberships and ranks without looking at the drug or held-out arms.
    ranked = []
    for key in controls:
        ref = baselines[key]
        if not at_least(sign*ref.gap, opt.min_gap):
            continue
        dl, dg = ref.level-start.level, ref.gap-start.gap
        within = at_least(opt.level_window, abs(dl)) and at_least(opt.gap_window, abs(dg))
        ranked.append((math.hypot(dl/opt.level_window, dg/opt.gap_window), key, within, dl, dg))
    ranked.sort()  # deterministic symbol tie-break
    row["control_pool"] = len(ranked)
    bounded, nearest = [], []
    for rank, (distance, key, within, dl, dg) in enumerate(ranked, 1):
        if not within and rank > opt.neighbors:
            continue
        effect = controls[key]
        pair = dict(gene=gene, control=key, rank=rank, distance=distance, within=int(within),
                    nearest=int(rank <= opt.neighbors), level_delta=dl, gap_delta=dg,
                    eval_gap=effect.get("baseline", "NA"), gain=effect.get("distance_gain", "NA"),
                    oriented=-sign*effect[metric])
        if audit is not None:
            audit.append(pair)
        if within:
            bounded.append(pair)
        if rank <= opt.neighbors:
            nearest.append(pair)
    for name, group in (("bounded", bounded), ("nearest", nearest)):
        row.update(summarize(name, group, row, sign, opt.min_gap))
    if not bounded:
        row["match_status"] = "no_close_controls"
    elif len(bounded) < opt.min_controls:
        row["match_status"] = "sparse_controls"
    if four and not at_least(sign*target["baseline"], opt.min_gap):
        row["match_status"] = "baseline_not_confirmed"
    return row


def read_values(path, header):
    values = {}
    with open(path, newline="", encoding="utf-8-sig") as src:
        reader = csv.DictReader(src, delimiter="\t")
        if tuple(reader.fieldnames or ()) != header:
            raise ValueError(f"{path} expected columns {header}")
        for row in reader:
            name = (row["gene"] or "").strip().upper()
            if not name or name in values or None in row or None in row.values():
                raise ValueError(f"{path} row {reader.line_num} missing or duplicate gene or malformed fields")
            nums = tuple(float(row[k]) for k in header[1:])
            if not all(map(math.isfinite, nums)):
                raise ValueError(f"{path} non-finite value for {name}")
            values[name] = nums
    if not values:
        raise ValueError(f"{path} contains no data")
    return values


PAIR_FIELDS = ("gene", "control", "rank", "distance", "within", "nearest",
               "level_delta", "gap_delta", "eval_gap", "gain", "oriented")


def write_rows(rows, stream, fields=None):
    writer = csv.DictWriter(stream, fieldnames=fields or rows[0], delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
