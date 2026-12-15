"""Descriptive four-arm transcript contrasts, in one tissue and on one scale per input."""
import argparse
import math
import sys

import matched_controls as mc

INPUT = ('gene', 'loss', 'reference_vehicle', 'reference_drug', 'mutant_vehicle', 'mutant_drug')


def compare(loss, reference_vehicle, reference_drug, mutant_vehicle, mutant_drug):
    """loss is an independently anchored disease minus reference expression difference."""
    if not all(map(math.isfinite, (loss, reference_vehicle, reference_drug, mutant_vehicle, mutant_drug))):
        raise ValueError('Missing or non-finite value. Use a separate coverage list.')
    before = mutant_vehicle - reference_vehicle
    after = mutant_drug - reference_vehicle
    drug = mutant_drug - mutant_vehicle
    drift = reference_drug - reference_vehicle
    # A symmetric crossing can differ only by floating-point rounding.
    gain = (0.0 if math.isclose(abs(before), abs(after), rel_tol=1e-12, abs_tol=1e-12)
            else abs(before) - abs(after))
    return dict(concordant=int(loss * before > 0), baseline=before, drug_shift=drug,
                reference_shift=drift, interaction=drug-drift, residual=after,
                distance_gain=gain, treated_gap=mutant_drug-reference_drug,
                crosses=int(after*before < 0))


def means(path):
    return {gene: (loss, dict(reference_level=arms[0], **compare(loss, *arms)))
            for gene, (loss, *arms) in mc.read_values(path, INPUT).items()}


def controls(options, targets, anchors=None, *, projection=False, universe=None):
    """Match once per gene, before any endpoint or reporting subset is applied."""
    if options.neighbors < 1 or options.min_controls < 1 or not all(
            x > 0 and math.isfinite(x) for x in
            (options.min_gap, options.gap_window, options.level_window)):
        raise ValueError("Matching tolerances and counts must be positive and finite")
    if not options.background and universe is None:
        if options.selection or options.pairs_out:
            raise ValueError("--selection and --pairs-out require a matrix or --background")
        return {}
    if not targets:
        raise ValueError("Supply the measured assay with --means or --shifts")
    if projection and not options.selection:
        raise ValueError("Shifts require independent disease means in --selection for matching")
    if options.selection:
        header = ("gene", "reference_vehicle", "mutant_vehicle")
        starts = {g: mc.Baseline.from_means(*v)
                  for g, v in mc.read_values(options.selection, header).items()}
    else:
        starts = {g: mc.Baseline(o["reference_level"], o["baseline"]) for g, (_, o) in targets.items()}
    fields = ("gene", "drug_shift") if projection else ("gene", *INPUT[2:])
    pool = {}
    excluded = set(targets) | set(anchors or {})
    if universe is None:
        universe = mc.read_values(options.background, fields)
    for gene, arms in universe.items():
        if gene in excluded:
            continue
        if not options.selection:
            starts[gene] = mc.Baseline.from_means(arms[0], arms[2])
        pool[gene] = {"drug_shift": arms[0]} if projection else compare(0, *arms)
    missing = (set(targets) | set(pool)) - starts.keys()
    if missing:
        raise ValueError(f"Missing selection measurements for {len(missing)} genes. Reconcile coverage.")
    audit = [] if options.pairs_out else None
    results = {}
    for gene, (loss, obs) in targets.items():
        anchor = loss if anchors is None else anchors.get(gene)
        if not projection and anchor and anchor*loss <= 0:
            results[gene] = mc.empty("anchor_mismatch")
            continue
        sign = 0 if not anchor else 1 if anchor > 0 else -1
        results[gene] = mc.match(gene, sign, obs, starts, pool, options, audit)
    if audit is not None:
        with open(options.pairs_out, "x", newline="", encoding="utf-8") as file:
            mc.write_rows(audit, file, mc.PAIR_FIELDS)
    return results


def main(path, stream, options=None):
    data = means(path)
    matches = controls(options, data) if options else {}
    rows = []
    for gene, (_, obs) in data.items():
        row = dict(gene=gene, **obs)
        del row["reference_level"]
        row.update(matches[gene] if matches else mc.empty("needs_background"))
        rows.append(row)
    mc.write_rows(rows, stream)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("means")
    mc.add_options(cli)
    opt = cli.parse_args()
    main(opt.means, sys.stdout, opt)
