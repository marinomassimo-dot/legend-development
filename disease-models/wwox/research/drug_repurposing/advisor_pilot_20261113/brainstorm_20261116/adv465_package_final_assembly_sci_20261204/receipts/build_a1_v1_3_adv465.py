#!/usr/bin/env python3
"""ADV-465 (a): addendum A1 version 1.3 from version 1.2 by asserted replacements (python3 -I build_a1_v1_3_adv465.py).

Only the three ADV host rulings (ADV-461 foot) and the version label are applied:
  W-X6vac : X6, like X2, requires at least one ratio reached; otherwise X9 (step 4, step 5 list, the X6 row of A7, A8's X6 line)
  W-X6amt : PELLETED with the amount label NOT SHOWN goes to X9 (same four places; step 5 already lists the amount label NOT SHOWN)
  W-A5    : the A5 sentence on 1:8 and 1:2 is rewritten to the brief's NO-GO sense (brief v1.3 Section 4 and 9)
  W-ver   : the version label (title, 'This text is version ...' sentence)
Every replacement is asserted at its expected count against the frozen v1.2 (sha-256 pinned). v1.2 is not edited.
Outputs (new files in this folder): the v1.3 text, BUILD_RECEIPT_A1_V1_3.json, CHANGED_LINES_A1_V1_3.md, DIFF_A1_V1_2_VS_V1_3.txt"""
import difflib
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
BRAIN = os.path.abspath(os.path.join(FOLDER, ".."))
NAME12 = "ADDENDUM_A1_V1_2_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md"
NAME13 = NAME12.replace("V1_2", "V1_3")
SRC = os.path.join(BRAIN, "adv461_a1_v1_2_and_partner_copy_sci_20261204", NAME12)
SRC_SHA = "432eddc197c40ca2c191cee056c0b4fff4b18b4b32c741d678ee1ab101d21eb7"
OUT = os.path.join(FOLDER, NAME13)

# (id, ruling, old, new, expected count)
REPS = [
    ("W-X6-step4", "X6vac+X6amt",
     "Otherwise, product PELLETED, every row EQUIVALENT at the ratios reached and Q4 EQUIVALENT → **X6**;",
     "Otherwise, product PELLETED with amount label AT WILD-TYPE LEVEL or LOW, **at least one ratio reached**, every row EQUIVALENT at the ratios reached and Q4 EQUIVALENT → **X6** (a PELLETED product that reaches no ratio, or whose amount label is NOT SHOWN, gives **X9**);",
     1),
    ("W-X6-step5", "X6vac",
     "a LOW product that reaches no ratio, a PELLETED product with nothing confirmed and a row NOT SHOWN,",
     "a LOW or PELLETED product that reaches no ratio, a PELLETED product with nothing confirmed and a row NOT SHOWN,",
     1),
    ("W-X6-table-row", "X6vac+X6amt",
     "| **X6** product PELLETED, no ADVERSE CONFIRMED, every row EQUIVALENT at the ratios reached, Q4 EQUIVALENT,",
     "| **X6** product PELLETED with amount label AT WILD-TYPE LEVEL or LOW, no ADVERSE CONFIRMED, at least one ratio reached, every row EQUIVALENT at the ratios reached, Q4 EQUIVALENT,",
     1),
    ("W-X6-A8-line", "X6vac+X6amt",
     "(every row EQUIVALENT at the ratios reached, V3a passed,",
     "(at least one ratio reached, every row EQUIVALENT at the ratios reached, the amount label AT WILD-TYPE LEVEL or LOW, V3a passed,",
     1),
    ("W-A5-no-go", "A5",
     "(1:8 and 1:2 are treated as inside the band for any statement that rests on a no-effect reading; a statement about all four ratios needs all four)",
     "(as in the brief, 1:8 and 1:2 are treated as inside the band for any NO-GO, so that an effect found at either counts; all four ratios are required for any full GO, that is for any statement of no effect about all four ratios)",
     1),
    ("W-ver-title", "version label",
     "(version 1.2, 2026-12-04)", "(version 1.3, 2026-12-04)", 1),
    ("W-ver-what-this-is", "version label",
     "This text is version 1.2 of the addendum; draft 1 and version 1.1 of the same date are kept unchanged beside it and the changed lines are listed separately.",
     "This text is version 1.3 of the addendum; draft 1 and versions 1.1 and 1.2 of the same date are kept unchanged beside it and the changed lines are listed separately.",
     1),
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    raw = open(SRC, "rb").read()
    assert sha(raw) == SRC_SHA, "v1.2 source changed"
    text = raw.decode("utf8")
    spans, receipt = [], []
    for rid, ruling, old, new, n in REPS:
        cnt = text.count(old)
        assert cnt == n, f"{rid}: expected {n}, found {cnt}"
        i = text.find(old)
        spans.append((i, i + len(old), new, rid))
        receipt.append({"id": rid, "ruling": ruling, "count": cnt, "line": text.count("\n", 0, i) + 1})
    spans.sort()
    for a, b in zip(spans, spans[1:]):
        assert a[1] <= b[0], f"overlap {a[3]} {b[3]}"
    parts, cur = [], 0
    for s, e, new, _ in spans:
        parts.append(text[cur:s])
        parts.append(new)
        cur = e
    parts.append(text[cur:])
    out = "".join(parts)
    assert not os.path.exists(OUT), "output exists: build once, never overwrite a dated file"
    open(OUT, "w", encoding="utf8").write(out)
    a, b = text.split("\n"), out.split("\n")
    diff = list(difflib.unified_diff(a, b, "v1.2", "v1.3", lineterm="", n=0))
    open(os.path.join(FOLDER, "DIFF_A1_V1_2_VS_V1_3.txt"), "w", encoding="utf8").write("\n".join(diff) + "\n")
    changed = sorted({text.count("\n", 0, s) + 1 for s, _, _, _ in spans})
    with open(os.path.join(FOLDER, "CHANGED_LINES_A1_V1_3.md"), "w", encoding="utf8") as f:
        f.write("# Changed lines, A1 v1.2 to v1.3 (ADV-465)\n\nLine numbers are those of v1.2 (the line count is the same in v1.3).\n\n"
                "| id | ruling | v1.2 line |\n|---|---|---|\n")
        for r in receipt:
            f.write(f"| {r['id']} | {r['ruling']} | {r['line']} |\n")
        f.write(f"\nLines changed: {len(changed)} of {len(a)}; v1.2 lines {len(a)}, v1.3 lines {len(b)}.\n")
    json.dump({"source": NAME12, "source_sha256": SRC_SHA, "output": NAME13, "output_sha256": sha(out.encode("utf8")),
               "replacements": receipt, "total_occurrences": sum(r["count"] for r in receipt),
               "lines_v12": len(a), "lines_v13": len(b), "changed_lines": changed},
              open(os.path.join(FOLDER, "BUILD_RECEIPT_A1_V1_3.json"), "w"), indent=1)
    print("built", NAME13, "sha256", sha(out.encode("utf8")))
    print("occurrences", sum(r["count"] for r in receipt), "lines changed", len(changed), "of", len(a), "->", len(b))
    assert sha(open(SRC, "rb").read()) == SRC_SHA


if __name__ == "__main__":
    sys.exit(main())
