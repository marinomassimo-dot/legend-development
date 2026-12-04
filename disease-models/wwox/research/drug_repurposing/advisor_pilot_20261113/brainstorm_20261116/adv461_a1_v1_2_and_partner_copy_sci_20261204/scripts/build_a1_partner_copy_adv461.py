#!/usr/bin/env python3
"""ADV-461: eighth partner copy (addendum A1 version 1.2), same method as ADV-457 / ADV-459 (python3 -I).

Source (frozen, unedited): ADDENDUM_A1_V1_2_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md (this folder)
Library (ADV-457, imported, not copied): partner_copy_lib_adv457 : asserted counts, no overlaps, new file, mapping TSV, own number and label check.
Key data (ADV-459, imported): the glosses of D23, D24, L13 and the PQ6 row, shown by the ADV-459 check to match Table C of the joint sheet.
Output: ..._PARTNER_COPY.md (replacements, then the appended Annex), MAPPING_A1_V1_2_adv461.tsv, LOG_build_adv461.txt, ANNEX_A1_V1_2_adv461.txt"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
BRAIN = os.path.abspath(os.path.join(FOLDER, ".."))
sys.path.insert(0, os.path.join(BRAIN, "adv457_partner_copy_hygiene_sci_20261204", "receipts"))
sys.path.insert(0, os.path.join(BRAIN, "adv459_partner_package_self_contained_sci_20261204", "receipts"))
from partner_copy_lib_adv457 import R, build, main_write  # noqa: E402
import key_data_adv459 as K  # noqa: E402

NAME = "ADDENDUM_A1_V1_2_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md"
SRC = os.path.join(FOLDER, NAME)
OUT = SRC.replace(".md", "_PARTNER_COPY.md")
SHA = "432eddc197c40ca2c191cee056c0b4fff4b18b4b32c741d678ee1ab101d21eb7"
BRIEF_PKG_SHA = "1b19fd738aafc34cca48f65541defe1429cc207b6e4c09956387a6566f309ff1"   # package copy of brief v1.3 (ADV-457 copy)
BRIEF_ORIG_SHA = "db6b1ea7f67d08a557a5c4280076b891987ebc008d6230c9a4ea9de2656620da"  # the sender's frozen v1.3

REPS = [
    R("h-class-table-text", "ADV-447", "the programme's class table of in-frame exon-level alleles (analysis result, with its counts)",
      "counts in Section A2) [H:ADV-447].", "counts in Section A2) [H: the programme's class table].", 1),
    R("a2-row1-class-table", "ADV-447", "the same class-table analysis, with its table T1",
      "[H:ADV-447 result and table T1;", "[H: the programme's result note and its class table T1;", 1),
    R("a2-mahajan-geometry", "ADV-416 (and 'script in this folder')", "the programme's exon-geometry analysis, section 5 (exon lengths on NM_016373.4); its script does not travel",
      "(exon lengths of ADV-416 section 5, script in this folder)", "(exon lengths of the programme's exon-geometry analysis, section 5)", 1),
    R("a2-exon7-row", "ADV-416", "the same exon-geometry analysis, section 5",
      "[H:ADV-416 result section 5;", "[H: the programme's exon-geometry analysis, section 5;", 1),
    R("a4-exon-lengths", "ADV-416", "the same exon-geometry analysis",
      "by the exon lengths of the programme's ADV-416 on the reference transcript", "by the exon lengths of the programme's exon-geometry analysis on the reference transcript", 1),
    R("a6-count-script", "adv451 (script and output file names, ticket token in both)", "the arm's count script and its output; neither travels",
      "(script `arm_counts_adv451.py`, output `OUTPUT_ARM_COUNTS_ADV451.txt`; the script first reproduces",
      "(the sender's count script and its output file, which do not travel with this text; the script first reproduces", 1),
    R("a8-oth-if-class", "ADV-447", "the programme's class table",
      "(the in-frame exon-level class of the OTHER column, ADV-447)", "(the in-frame exon-level class of the OTHER column of the programme's class table)", 1),
    R("a8-skipping-lead", "ADV-416, ADV-421", "the exon-geometry analysis and the decision map",
      "**exon-7 skipping lead** (ADV-416, ADV-421)", "**exon-7 skipping lead** (the programme's exon-geometry analysis and decision map)", 1),
    R("a12-s17", "ADV-447", "the class-table analysis", "through the programme's ADV-447 counts", "through the programme's class-table counts", 1),
    R("a12-h-row", "ADV-447, ADV-416, ADV-421, ADV-436, ADV-449", "class table; exon geometry and exon-7 product; decision map; readout limits; the cold read of the brief",
      "The programme's own records: ADV-447 (class table, counts), ADV-416 (exon geometry, exon-7 product), ADV-421 (decision map), "
      "ADV-436 (readout limits), ADV-449 (cold read of the brief), the antibody epitope census (2026-09-22)",
      "The programme's own records: the class table and counts, the exon geometry and exon-7 product, the decision map, the readout limits, "
      "the cold read of the brief, the antibody epitope census (2026-09-22)", 1),
    R("brief-file-sha", "sha-256 of the sender's frozen brief v1.3", "the package copy of the brief (`COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md`) has its own sha-256 after the id removal",
      "(sha256 `" + BRIEF_ORIG_SHA + "`; called",
      "(the file `COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md` of this package, sha256 `" + BRIEF_PKG_SHA + "`; called", 1),
    R("h-earlier-drafts", "none (no id): the earlier drafts and the changed-lines list do not travel", "earlier versions of this addendum exist in the sender's folders",
      "draft 1 and version 1.1 of the same date are kept unchanged beside it and the changed lines are listed separately.",
      "earlier drafts of the same date exist and are not part of this package.", 1),
    R("a10-annex-pointer", "pointer to the Annex (no id removed)", "the four codes of the partner index page that Section A10 uses are keyed in the Annex below",
      "D23 (M) and D24 (k) apply unchanged;", "D23 (M) and D24 (k) apply unchanged (keyed in the Annex of this text);", 1),
]


def annex():
    codes = {c[0]: c for c in K.CODES}
    out = ["", "---", "", "## Annex: the codes and numbers of Section A10", "",
           "Added for the partner; nothing above this line changes meaning except the removal of internal ids, the file reference in the first "
           "paragraph and one pointer in Section A10. Section A10 uses four codes of the partner index page (`PARTNER_INDEX_V3_3_20261204.md` "
           "of this package, whose own Annex keys every code) and a numbering of sharing candidates. Nothing in Section A10 asks anything of "
           "the laboratory; the table below says who answers each code on the index page.", "",
           "| Code | Kind | Who answers | What it is |", "|---|---|---|---|"]
    for k in ("D23", "D24", "L13"):
        c = codes[k]
        out.append(f"| {k} | {'decision' if c[1] == 'D' else 'information request'} | {c[2]} | {c[4]} |")
    out.append("| PQ6 | question | laboratory | question 6 of the eight questions of the index page; it asks the information request L13 |")
    out += ["", "**The measurement brief** to which this addendum belongs is the one the index page calls the sixth brief. **Section A10** is context about the "
            "sender's other planning (the joint plan and its sharing candidates); it asks nothing of the laboratory. **The operator** is the "
            "sender's own decision-maker on the register of this text and on the programme's choices; nothing here asks the laboratory to act as operator. "
            "The words \"funder\" and \"buy\" in the table are those of the index page's key (they name whoever decides what is paid for and ordered); "
            "this addendum states no funding term.", "", "**SC21 to SC24** are the sender's numbering of four possibilities for sharing work between briefs; Section A10 states each in "
            "words, and none needs an answer. The heading \"Item (v1.4 ids)\" of that table names the version of the sender's joint plan "
            "in which the candidates are numbered.", ""]
    return "\n".join(out)


if __name__ == "__main__":
    mapping = os.path.join(FOLDER, "MAPPING_A1_V1_2_adv461.tsv")
    log = os.path.join(FOLDER, "LOG_build_adv461.txt")
    rep = build("a1_v1_2", SRC, OUT, mapping, REPS, SHA)
    a = annex()
    with open(os.path.join(FOLDER, "ANNEX_A1_V1_2_adv461.txt"), "w", encoding="utf8") as f:
        f.write(a)
    with open(OUT, "a", encoding="utf8") as f:
        f.write(a)
    main_write(log, rep)
