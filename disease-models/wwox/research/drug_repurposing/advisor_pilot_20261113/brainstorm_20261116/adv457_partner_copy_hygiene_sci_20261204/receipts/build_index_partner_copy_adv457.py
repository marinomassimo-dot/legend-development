#!/usr/bin/env python3
"""ADV-457: partner copy of the partner index v3.3 (build script; python3 -I).

Source (frozen, unedited): adv448_joint_plan_v1_4_partner_index_v3_3_sci_20261204/PARTNER_INDEX_V3_3_20261204.md
Copy (new file, beside the source): PARTNER_INDEX_V3_3_20261204_PARTNER_COPY.md

Kept on purpose (not removed, listed in the result file): the decision-sheet ids D, L, PQ and the table names A.2 to C, because the
index says the sheet is available on request and these are the pointers a partner uses to ask for a row of it.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from partner_copy_lib_adv457 import R, build, main_write  # noqa: E402

BRAIN = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(BRAIN, "adv448_joint_plan_v1_4_partner_index_v3_3_sci_20261204", "PARTNER_INDEX_V3_3_20261204.md")
OUT = SRC.replace(".md", "_PARTNER_COPY.md")
SHA = "64a7675b31b8fe027f7e5d81d208363d8f3cd2b6870a236baec124aed3bed905"

OLD_FOOT = (
    "*Lines behind the numbers (programme cross-check only; line numbers of the files in the first column; "
    "RNA, MYE, REP, INT, PUP = those briefs, ADD = the slice addendum, S403 = the slice design-options sheet, "
    "A1 = the replacement addendum):* RNA:318,325; INT:59,75-79,122,139-149,194,198; MYE:54,60,87; S403:22,29-32; ADD:55; "
    "REP:78-81,84,92-103,160-161,165,240-241; A1:15,17,25-31,82-85,134-143; "
    "PUP:31,56,60,62,78,97,105,116-117 and its Section 19 (19.1 reach, 19.2 crosses); slice brief Section 13 (13.1, 13.2)."
)
NEW_FOOT = "*Sections behind the numbers:* pup brief Section 19 (19.1 reach, 19.2 crosses); slice brief Section 13 (13.1, 13.2)."

REPS = [
    R("table-line-reference-INT", "line reference INT:198 (line 198 of the interference brief, the 'at least two wells per condition' sentence)",
      "line 198 of COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST (the version the index was built from): the programme's cross-check of the 'two wells per condition' figure",
      "at least two wells per condition (INT:198); a one-off", "at least two wells per condition; a one-off", 1),
    R("foot-line-references-paragraph", "programme cross-check paragraph: line numbers RNA:, INT:, MYE:, S403:, ADD:, REP:, A1:, PUP: (abbreviations of the briefs)",
      "the line numbers, in the files of the six briefs, behind each count on the index page (RNA brief 318,325; interference 59,75-79,122,139-149,194,198; myelin 54,60,87; slice design-options sheet 22,29-32; slice addendum 55; replacement brief 78-81,84,92-103,160-161,165,240-241; addendum A1 15,17,25-31,82-85,134-143; pup 31,56,60,62,78,97,105,116-117). The two section pointers kept in the copy (pup Section 19, slice Section 13) are the ones a partner can use",
      OLD_FOOT, NEW_FOOT, 1),
]

if __name__ == "__main__":
    mapping = os.path.join(HERE, "..", "MAPPING_partner_index_v3_3_adv457.tsv")
    log = os.path.join(HERE, "..", "LOG_partner_index_v3_3_adv457.txt")
    rep = build("partner_index_v3_3", SRC, OUT, mapping, REPS, SHA)
    main_write(log, rep)
