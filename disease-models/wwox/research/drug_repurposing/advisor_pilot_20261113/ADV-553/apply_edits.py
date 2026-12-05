"""ADV-553: delete the orphan lead-in "Source-reviewed additions of 2026-12-05 (...) ..." on 11 register cards
(continuous_compounds/README.md). KIND B = the sentence is deleted, the dated note keeps it. Each old string must match
exactly once (it carries the first words of the following sentence as context, which are kept in the new string).
usage: apply_edits.py <README.md> [--table]   (--table prints the old / new / kind table as Markdown)
Writes the file in place unless --table is given alone."""
import sys
from pathlib import Path

L1 = "Source-reviewed additions of 2026-12-05, each at its stated depth and none changing the disposition, comparison or next step."
L2 = "Source-reviewed additions of 2026-12-05, each at its stated depth and none changing this disposition."
L3 = "Source-reviewed additions of 2026-12-05, each at its stated depth, none changing the disposition, comparison or next step."
L4 = "Source-reviewed additions of 2026-12-05, each at its stated depth, do not change that disposition."
L5 = "Source-reviewed additions of 2026-12-05 (one paper in open full text, one at abstract depth) do not change this card's deferred status."
L6 = "Source-reviewed additions of 2026-12-05 (open full text) do not change this card's deferred status."
L7 = ("Source-reviewed additions of 2026-12-05 (the full table is the dated note beside the dossier), none changing the "
      "disposition (a conditional ex vivo SIGMAR1 probe; systemic pediatric WWOX priority not advanced; a priority for "
      "laboratory work and not advice about treating anyone), the comparison or the next step.")

# (id, card, kind, lead-in sentence, following words kept as context)
LEADINS = [
    ("S1", "soticlestat", L1, "A second depletion magnitude"),
    ("F1", "fingolimod", L2, None),  # special: also repairs "None of these additions" (see F1b)
    ("B1", "bexicaserin", L3, "In male mice, restoring"),
    ("R1", "relutrigine", L2, "Rows from the sponsor's"),
    ("C1", "carisbamate", L1, "Adult Wwox P47T/P47T mice"),
    ("E1", "felbamate", L1, "Resting potential is a named"),
    ("T1", "stiripentol", L2, "Stiripentol is reported to act"),
    ("N1", "fenfluramine", L4, "Early-treatment mouse pilot"),
    ("U1", "rufinamide", L5, "In lamotrigine-resistant fully kindled"),
    ("A1", "lacosamide", L6, "In a vehicle-controlled crossover"),
    ("P1", "pridopidine", L7, "Level dependence:"),
]

EDITS = []
for eid, card, lead, ctx in LEADINS:
    if eid == "F1":
        EDITS.append(("F1", card, "B+referent",
                      lead + " None of these additions is a WWOX preparation: they come from",
                      "None of the findings below is a WWOX preparation: they come from"))
    else:
        EDITS.append((eid, card, "B", lead + " " + ctx, ctx))


def main():
    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8")
    ok = True
    for eid, card, kind, old, new in EDITS:
        n = text.count(old)
        if n != 1:
            print(f"FAIL {eid} {card}: old string matches {n} times")
            ok = False
    if not ok:
        sys.exit(1)
    if "--table" in sys.argv and len(sys.argv) == 3:
        for eid, card, kind, old, new in EDITS:
            print(f"- {eid} {card} [{kind}]\n  - OLD: {old!r}\n  - NEW: {new!r}")
        return
    for eid, card, kind, old, new in EDITS:
        text = text.replace(old, new, 1)
    path.write_text(text, encoding="utf-8")
    print(f"applied {len(EDITS)} edits")


main()
