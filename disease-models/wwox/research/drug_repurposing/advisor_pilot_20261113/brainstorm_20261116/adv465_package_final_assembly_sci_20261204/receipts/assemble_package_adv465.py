#!/usr/bin/env python3
"""ADV-465 (d): assemble the partner package as one new folder, partner_package_v2/ (python3 -I assemble_package_adv465.py).

Eight partner copies + READ_ME_FIRST + files_that_travel/:
  unchanged from the ADV-459 package (byte-identical, sha-256 asserted against the ADV-459 package files): RNA brief, RNA addendum, interference brief,
  slice brief, AMPAR addendum, pup brief, and the five travelling files;
  new: the index copy (v3.5, this window), the A1 copy (v1.3, this window), READ_ME_FIRST (ADV-459's, by asserted replacements).
No file of the ADV-459 folder or of any other folder is edited."""
import hashlib
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
BRAIN = os.path.abspath(os.path.join(FOLDER, ".."))
OLD = os.path.join(BRAIN, "adv459_partner_package_self_contained_sci_20261204", "partner_package")
NEW = os.path.join(FOLDER, "partner_package_v2")
A1_PKG = "ADDENDUM_A1_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md"
IDX_PKG = "PARTNER_INDEX_V3_5_20261204.md"
A1_COPY = os.path.join(FOLDER, "ADDENDUM_A1_V1_3_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204_PARTNER_COPY.md")
IDX_COPY = os.path.join(FOLDER, "partner_package_index_v3_5", IDX_PKG)

UNCHANGED = [
    "COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md",
    "ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md",
    "COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md",
    "COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md",
    "ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md",
    "COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md",
    "files_that_travel/delta_counts_adv452.py",
    "files_that_travel/design_table.py",
    "files_that_travel/design_table.txt",
    "files_that_travel/design_table_adv431.txt",
    "files_that_travel/design_table_adv431_standalone.py",
]

README_REPS = [
    ("index-file-name", "| 1 | `PARTNER_INDEX_V3_3_20261204.md` |", "| 1 | `" + IDX_PKG + "` |", 1),
    ("interference-not-in-package", "an optional addendum on in-frame exon-deleted products (not in this version of the package); versions 1.1 and 1.2 of this brief |",
     "versions 1.1 and 1.2 of this brief |", 1),
    ("row-4a", "| 5 | `COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md` |",
     "| 4a | `" + A1_PKG + "` | after 4, optional (named A1-INT) | the interference brief (its sections are cited); the Annex at its end keys D23, D24, L13, PQ6 and the sharing numbers | the sender's joint plan (its Section A10 is context and asks nothing of you) |\n"
     "| 5 | `COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md` |", 1),
    ("words-A1", "see the Annex of the index page. Only the laboratory's items are yours.",
     "see the Annex of the index page. Only the laboratory's items are yours.\n"
     "- **A1 and A1-INT**: on the index page A1 is the replacement brief's optional late-arm addendum (not in this package); A1-INT is the optional addendum in row 4a of the table above (in-frame exon-deleted products). "
     "The \"arms A1 and A2\" of the pup brief are arms, not addenda, and \"Section A1\" of the addendum is one of its own sections.", 1),
    ("not-contained", "The myelin Stage 1 brief, the replacement time-course brief with its optional late-arm addendum and the optional addendum to the sixth brief are not in this version. The index page lists them because it describes the full set.",
     "The myelin Stage 1 brief and the replacement time-course brief with its optional late-arm addendum (A1 on the index page) are not in this version. The index page lists them because it describes the full set.", 1),
]


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    assert not os.path.exists(NEW), "build once"
    os.makedirs(os.path.join(NEW, "files_that_travel"))
    rec = {}
    for rel in UNCHANGED:
        s, d = os.path.join(OLD, rel), os.path.join(NEW, rel)
        shutil.copyfile(s, d)
        assert sha(s) == sha(d)
        rec[rel] = {"made_from": "ADV-459 package file, byte-identical", "sha256": sha(d)}
    shutil.copyfile(A1_COPY, os.path.join(NEW, A1_PKG))
    rec[A1_PKG] = {"made_from": "A1 v1.3 partner copy (this window)", "sha256": sha(os.path.join(NEW, A1_PKG))}
    shutil.copyfile(IDX_COPY, os.path.join(NEW, IDX_PKG))
    rec[IDX_PKG] = {"made_from": "index v3.5 partner copy with the re-derived Annex (this window)", "sha256": sha(os.path.join(NEW, IDX_PKG))}
    text = open(os.path.join(OLD, "READ_ME_FIRST.md"), encoding="utf8").read()
    for rid, old, new, n in README_REPS:
        assert text.count(old) == n, (rid, text.count(old))
        text = text.replace(old, new)
    open(os.path.join(NEW, "READ_ME_FIRST.md"), "w", encoding="utf8").write(text)
    rec["READ_ME_FIRST.md"] = {"made_from": "ADV-459 READ_ME_FIRST by %d asserted replacements" % len(README_REPS), "sha256": sha(os.path.join(NEW, "READ_ME_FIRST.md"))}
    json.dump(rec, open(os.path.join(FOLDER, "PACKAGE_FILES_SHA256_adv465.json"), "w"), indent=1, sort_keys=True)
    print(json.dumps({k: v["sha256"][:12] for k, v in sorted(rec.items())}, indent=1))


if __name__ == "__main__":
    sys.exit(main())
