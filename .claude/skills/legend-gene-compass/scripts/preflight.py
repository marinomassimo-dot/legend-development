"""Measure overlap with control genes before opening any treated response.

Uses the complete baseline panel as an exclusion set, including when a subset
of targets is reported. The diagnostic radius never changes the matching rule.
"""
import argparse
import csv
import math
import sys
import direction
import matched_controls as mc
import isoforms


def overlap(gene, panel, starts, opt):
    if (not all(math.isfinite(x) and x > 0 for x in
                (opt.level_window, opt.gap_window, opt.min_gap)) or
            not isinstance(opt.min_controls, int) or opt.min_controls < 1):
        raise ValueError("Invalid baseline matching requirements")
    sign = panel[gene]
    target = starts.get(gene)
    row = dict(gene=gene, direction=sign,
               reference_level=target.level if target else "NA",
               gap=target.gap if target else "NA",
               eligible="NA", level_only="NA", gap_only="NA", bounded="NA",
               radius_at_minimum="NA", match_status="NA")
    if not sign:
        return dict(row, match_status="no_stable_anchor")
    if not target:
        return dict(row, match_status="unmeasured")
    if not mc.at_least(sign * target.gap, opt.min_gap):
        return dict(row, match_status="discordant_or_small_baseline")
    radii = []
    level = gap = joint = 0
    for g, ref in starts.items():
        if g in panel or not mc.at_least(sign * ref.gap, opt.min_gap):
            continue
        dl, dg = abs(ref.level - target.level), abs(ref.gap - target.gap)
        a, b = mc.at_least(opt.level_window, dl), mc.at_least(opt.gap_window, dg)
        level += a
        gap += b
        joint += a and b
        radii.append(max(dl / opt.level_window, dg / opt.gap_window))
    radius = sorted(radii)[opt.min_controls-1] if len(radii) >= opt.min_controls else "NA"
    state = "matched" if joint >= opt.min_controls else ("sparse_controls" if joint else "no_close_controls")
    return dict(row, eligible=len(radii), level_only=level, gap_only=gap, bounded=joint,
                radius_at_minimum=radius, match_status=state)


def main(args=None, stream=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--context", required=True, choices=direction.CONTEXTS)
    cli.add_argument("--selection", required=True, help="Untreated baseline TSV including non-panel genes")
    cli.add_argument("--genes", nargs="+")
    cli.add_argument("--min-controls", type=int, default=20)
    cli.add_argument("--min-gap", type=float, default=.25)
    cli.add_argument("--level-window", type=float, default=.50)
    cli.add_argument("--gap-window", type=float, default=.15)
    isoforms.add_options(cli)
    opt = cli.parse_args(args)
    try:
        table = mc.read_values(opt.selection, ("gene", "reference_vehicle", "mutant_vehicle"))
        starts = {g: mc.Baseline.from_means(*v) for g, v in table.items()}
        panel = direction.directions(opt.context)
        targets = [g.upper() for g in opt.genes] if opt.genes else sorted(panel)
        if len(set(targets)) != len(targets) or set(targets) - set(panel):
            raise ValueError("Select distinct panel genes")
        if not (set(starts) - set(panel)):
            raise ValueError("Supply the eligible gene background")
        rows = [overlap(g, panel, starts, opt) for g in targets]
        isoforms.attach(rows, opt.isoforms, "baseline", context=opt.context, levels=table)
    except (OSError, ValueError) as e:
        cli.error(str(e))
    writer = csv.DictWriter(stream or sys.stdout, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


if __name__ == "__main__":
    main()
