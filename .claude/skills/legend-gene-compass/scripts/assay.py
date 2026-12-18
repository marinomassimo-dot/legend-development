"""Shared experimental design and descriptive log-expression contrasts."""
import csv
import math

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


TWO = INPUT[2:4]
FOUR = INPUT[2:]


def design(path, required):
    """Same biological unit in two arms denotes a paired observation."""
    with open(path, newline="", encoding="utf-8-sig") as src:
        reader = csv.DictReader(src, delimiter="\t")
        if reader.fieldnames != ["sample", "unit", "arm"]:
            raise ValueError("Expected sample, unit, arm columns")
        rows = [tuple((r[k] or "").strip() for k in reader.fieldnames) for r in reader
                if _valid_row(r)]
    if not rows or {a for _, _, a in rows} != set(required):
        raise ValueError("Every design must cover exactly the required arms")
    if len({s for s, _, _ in rows}) != len(rows) or any(not all(r) for r in rows):
        raise ValueError("Supply unique sample labels and nonempty fields")
    if len({(u, a) for _, u, a in rows}) != len(rows):
        raise ValueError("Collapse technical repeats within each biological unit and arm")
    return rows


def _valid_row(r):
    if None in r or None in r.values():
        raise ValueError("Malformed design row")
    return True


VEHICLES = (FOUR[0], FOUR[2])
GROUPS = {"baseline": VEHICLES, "reference": TWO, "four": FOUR}


def arms_for(rows, columns, required, omit=None):
    return [[columns[s] for s, u, a in rows if a == arm and u != omit] for arm in required]
