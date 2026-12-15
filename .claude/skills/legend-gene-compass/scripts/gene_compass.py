"""Descriptive four-arm transcript contrasts, in one tissue and on one scale per input."""
import csv
import math
import sys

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


def main(path, stream):
    with open(path, newline='', encoding='utf-8-sig') as file:
        rows = csv.DictReader(file, delimiter='\t')
        if tuple(rows.fieldnames or ()) != INPUT:
            raise ValueError('Expected exact columns ' + repr(INPUT))
        out = []
        seen = set()
        for row in rows:
            gene = row['gene'].strip()
            if not gene or gene in seen or None in row:
                raise ValueError('Missing or duplicate gene, or unexpected fields')
            seen.add(gene)
            out.append(dict(gene=gene, **compare(*(float(row[k]) for k in INPUT[1:]))))
        if not out:
            raise ValueError('No measurements')
        writer = csv.DictWriter(stream, fieldnames=out[0], delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(out)


if __name__ == '__main__':
    main(sys.argv[1], sys.stdout)
