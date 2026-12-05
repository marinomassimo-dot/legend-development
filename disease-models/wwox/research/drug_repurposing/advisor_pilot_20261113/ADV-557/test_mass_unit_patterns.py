#!/usr/bin/env python3
"""ADV-557 test. Fails if dose_scan.find_mass_unit_hits is missing or stops seeing a unit class, and documents that
the older find_hits() does not see these units (the gap ADV-557 closes). Run: python3 -I test_mass_unit_patterns.py"""
import importlib.util, sys
from pathlib import Path

here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ds", here.parent / "ADV-476" / "dose_scan.py")
ds = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ds)

# Synthetic strings, not taken from any card; the figures are placeholders, not amounts of any drug.
MUST_FIND = {
    "mass_per_volume": ["plasma was 7 ng/mL in adults", "serum 3 µg/mL", "bath of 2 micrograms per millilitre", "medium 5 mg/L", "CSF 1 pg/mL", "3 ng per mL"],
    "mass_per_mass": ["brain 4 µg/g tissue", "liver 2 ng/g", "tissue 8 pg/mg"],
    "per_gram_of_x": ["activity per milligram of lysate", "4 nmol per gram of tissue"],
    "mass_percent_of_diet": ["fed 1% in the diet", "2 percent w/w"],
    "ppm_ppb": ["water contained 3 ppm"],
    "mg_percent": ["blood level 9 mg %"],
}
MUST_NOT_FIND = ["a 5 µM bath", "IC50 of 3 nM", "an amount of 4 mg was given", "plasma 7 nmol/L", "the programme's question", "gramicidin perforated patch"]

fail = []
if not hasattr(ds, "find_mass_unit_hits"):
    fail.append("dose_scan.find_mass_unit_hits is missing")
else:
    for kind, texts in MUST_FIND.items():
        for t in texts:
            got = {k for _, _, k, _ in ds.find_mass_unit_hits(t)}
            if kind not in got:
                fail.append(f"{kind} not found in {t!r}: {sorted(got)}")
    for t in MUST_NOT_FIND:
        if ds.find_mass_unit_hits(t):
            fail.append(f"false positive on {t!r}")
    for _, _, _, ctx in ds.find_mass_unit_hits("plasma was 7 ng/mL in 12 adults"):
        if any(c.isdigit() for c in ctx):
            fail.append("a digit survives masking")
# the older scan does not know the new kinds: this is the gap the new function closes
old = [k for _, _, k, _ in ds.find_hits("plasma was 7 ng/mL in adults, serum 3 µg/mL, medium 5 mg/L")]
if old:
    fail.append(f"older find_hits unexpectedly reports {old} on a bare mass-per-volume string")
if fail:
    print("FAIL")
    for f in fail:
        print(" -", f)
    sys.exit(1)
print("OK:", sum(len(v) for v in MUST_FIND.values()), "positive strings found;", len(MUST_NOT_FIND), "negative strings clean; older find_hits blind to the bare units")
