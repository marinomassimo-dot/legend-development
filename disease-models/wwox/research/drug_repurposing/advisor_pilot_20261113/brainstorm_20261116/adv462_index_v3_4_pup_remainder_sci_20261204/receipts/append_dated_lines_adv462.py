#!/usr/bin/env python3
"""ADV-462: append one dated pointer line at the foot of three frozen sources (python3 -I append_dated_lines_adv462.py).

Each source is pinned by sha-256 before the append; the append only adds text after the last line (the text above is kept, byte-identical:
checked after the write by comparing the first len(old) bytes). Re-running refuses (the sha no longer matches). No body line is edited.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BRAIN = os.path.abspath(os.path.join(HERE, "..", ".."))

HEAD = "> **Dated pointer (SCI, 2026-12-04, ADV-462; the text above is kept).** "

PUP = HEAD + (
    "(1) Section 15, last paragraph: \"The margins of Section 6 stay as written\" reads \"The margins of Section 3 stay as written\" "
    "(the margins to documented onset are the last column of the table of Section 3; Section 6 is \"Certifying pre-seizure\"), and in the same paragraph "
    "\"the control classes of Section 3\" reads Section 4; this is the redirection already printed in 19.3 item 7. "
    "(2) Section 19.1, \"(F1 and F2 of Section 16)\": Section 16 names the funder decisions F1 to F4 and does not hold their rows; the rows are in the "
    "pup brief's design-options sheet (DESIGN_OPTIONS_SHEET_PUP_BRIEF.md) and in the Annex of the partner package copy of this brief. "
    "(3) Section 5, tissue map, last row (\"Remaining right hemisphere (hippocampus, cerebellum, rest)\", frozen archive, priority 4): the brief names "
    "these contents; it does not say whether the remainder is stored whole or split, nor whether midbrain, brainstem or cortex other than the assay block "
    "are in \"rest\" (the fronto-parietal cortex block with its white matter goes to aliquots P and L). Question 3 of the partner index v3.4 is written "
    "to match this reading and asks only which regions the laboratory can hold frozen and separated."
)

SLICE = HEAD + (
    "Section 13.1, last sentence of the note after the table (\"its slice animal counts 19, 33, 43 and 58 are the four rows of 13.2\") reads: 19 is the "
    "animal count of 13.1 row 4 (33 slices at 1.75 slices per animal); 33, 43 and 58 are animal counts of 13.2 (57 slices at a correlation of 0.5, "
    "74 slices at a verified share of 0.68, 100 slices at 0.45); 13.2 also derives 46 slices and 27 animals at a correlation of 0, which the sentence "
    "does not name."
)

RNA = HEAD + (
    "Line 145 (\"111 at most with extensions of calls, and at most 159 if a third clone and a second mock-edited clone are also needed\") is read as the "
    "dated ruling above says: neither 111 nor 159 is an upper bound; more is needed if an added clone is needed, and 159 counts neither a further "
    "extension of the third clone nor shared sets. The partner copies of 2026-12-04 carry that wording at line 145. This is the ruling already made, "
    "not a new one."
)

TARGETS = [
    ("adv390_pup_cohort_brief_sci_20261203/COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md",
     "941753e0916e36e7cba4bbc2693900d775f6da16a6f03177b0f597f21a4d12d0", PUP),
    ("adv373_slice_panel_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md",
     "714b251339f3170da4290b1d8e4bc8ab7c7d606bd07911eeab27622156020b0b", SLICE),
    ("adv434_partner_documents_v2_corrections_applied_sci_20261204/ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md",
     "2d744acf84f077633ced6b84c521f2d78391f7f4b5cae2ec29c8e69ca3a191d9", RNA),
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    for rel, expect, line in TARGETS:
        path = os.path.join(BRAIN, rel)
        old = open(path, "rb").read()
        assert sha(old) == expect, f"{rel}: source changed (or already appended): {sha(old)}"
        assert old.endswith(b"\n")
        new = old + b"\n" + line.encode("utf8") + b"\n"
        with open(path, "wb") as f:
            f.write(new)
        chk = open(path, "rb").read()
        assert chk[: len(old)] == old and sha(chk[: len(old)]) == expect
        print(f"appended {len(line)} chars to {rel}; body bytes {len(old)} unchanged; new sha {sha(chk)}")


if __name__ == "__main__":
    main()
