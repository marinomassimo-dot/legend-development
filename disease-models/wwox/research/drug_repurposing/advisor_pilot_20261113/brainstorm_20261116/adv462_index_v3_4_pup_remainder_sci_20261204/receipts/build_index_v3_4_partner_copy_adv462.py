#!/usr/bin/env python3
"""ADV-462: partner copy of the partner index v3.4, by the ADV-457 then ADV-459 method (python3 -I build_index_v3_4_partner_copy_adv462.py).

Step 1 (ADV-457 method, its library imported unchanged): PARTNER_INDEX_V3_4_20261204.md (frozen, sha pinned) -> PARTNER_INDEX_V3_4_20261204_PARTNER_COPY.md
   (the two ADV-457 replacements: the INT line reference and the programme cross-check paragraph).
Step 2 (ADV-459 method, its Annex builder imported unchanged): step-1 copy -> partner_package_index/PARTNER_INDEX_V3_4_20261204.md
   (the ADV-459 pointer replacements, minus the two that v3.4 now makes at the source: the duplicate "(4)" and the order-sheet gloss text; plus the appended Annex).
No package file is edited; the ADV-459 package still holds the v3.3 copy. Everything new is a NEW file in this folder.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
BRAIN = os.path.abspath(os.path.join(FOLDER, ".."))
sys.path.insert(0, os.path.join(BRAIN, "adv457_partner_copy_hygiene_sci_20261204", "receipts"))
sys.path.insert(0, os.path.join(BRAIN, "adv459_partner_package_self_contained_sci_20261204", "receipts"))
from partner_copy_lib_adv457 import R, build, sha256  # noqa: E402
import key_data_adv459 as K  # noqa: E402,F401
import build_package_adv459 as B459  # noqa: E402  (import only: its main() is guarded)

SRC = os.path.join(FOLDER, "PARTNER_INDEX_V3_4_20261204.md")
SRC_SHA = os.environ.get("ADV462_SRC_SHA") or open(os.path.join(HERE, "SRC_SHA.txt")).read().strip()
STEP1 = os.path.join(FOLDER, "PARTNER_INDEX_V3_4_20261204_PARTNER_COPY.md")
PKGDIR = os.path.join(FOLDER, "partner_package_index")
STEP2 = os.path.join(PKGDIR, "PARTNER_INDEX_V3_4_20261204.md")
os.makedirs(PKGDIR, exist_ok=True)

# ---- step 1: the two ADV-457 replacements, texts identical to build_index_partner_copy_adv457.py
OLD_FOOT = (
    "*Lines behind the numbers (programme cross-check only; line numbers of the files in the first column; "
    "RNA, MYE, REP, INT, PUP = those briefs, ADD = the slice addendum, S403 = the slice design-options sheet, "
    "A1 = the replacement addendum):* RNA:318,325; INT:59,75-79,122,139-149,194,198; MYE:54,60,87; S403:22,29-32; ADD:55; "
    "REP:78-81,84,92-103,160-161,165,240-241; A1:15,17,25-31,82-85,134-143; "
    "PUP:31,56,60,62,78,97,105,116-117 and its Section 19 (19.1 reach, 19.2 crosses); slice brief Section 13 (13.1, 13.2)."
)
NEW_FOOT = "*Sections behind the numbers:* pup brief Section 19 (19.1 reach, 19.2 crosses); slice brief Section 13 (13.1, 13.2)."
REPS1 = [
    R("table-line-reference-INT", "line reference INT:198 (line 198 of the interference brief, the 'at least two wells per condition' sentence)",
      "line 198 of COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST (the version the index was built from): the programme's cross-check of the 'two wells per condition' figure",
      "at least two wells per condition (INT:198); a one-off", "at least two wells per condition; a one-off", 1),
    R("foot-line-references-paragraph", "programme cross-check paragraph: line numbers RNA:, INT:, MYE:, S403:, ADD:, REP:, A1:, PUP: (abbreviations of the briefs)",
      "the line numbers, in the files of the six briefs, behind each count on the index page. The two section pointers kept in the copy (pup Section 19, slice Section 13) are the ones a partner can use",
      OLD_FOOT, NEW_FOOT, 1),
]

# ---- step 2: the ADV-459 pointer replacements that still apply to v3.4
INDEX_ANNEX_PTR = "keyed in the Annex of this page"
PROG = "the programme's contact"
REPS2 = [
    B459.R("laboratory-decisions-pointer", "sheet pointer", "the 7 laboratory decisions are listed in Table C of the sheet; now keyed in the Annex",
           "the 7 laboratory decisions in the sheet", "the 7 laboratory decisions, " + INDEX_ANNEX_PTR, 1),
    B459.R("order-sheet-gloss-annex-pointer", "rows D1, D17, D25 of the joint sheet (v3.4 gloss: one funder page per brief listing what that brief needs ordered)",
           "the three order-sheet rows of the sheet; now keyed in the Annex (same pointer as the ADV-459 copy)",
           "the content differs by brief (rows D1, D17, D25 of the joint sheet).", "the content differs by brief (keys D1, D17, D25 in the Annex).", 1),
    B459.R("sheet-definition", "(on request)", "the sheet itself is not part of the package; the codes it uses are keyed in the Annex",
           "**the sheet** = the joint plan and decision sheet (on request).",
           "**the sheet** = the sender's joint plan and decision sheet (not part of this package; the codes it uses are " + INDEX_ANNEX_PTR + ").", 1),
    B459.R("rna-addendum-file", "'figures sent on request'", "the RNA addendum is in the package under its own file name",
           "with a decay arm; figures sent on request)", "with a decay arm; file `ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md`)", 1),
    B459.R("table-c-pointer", "(sheet, Table C)", "Table C of the sheet = the decision table; keyed in the Annex",
           "**Decisions** (sheet, Table C):", "**Decisions** (" + INDEX_ANNEX_PTR + "):", 1),
]


def main():
    log = []
    m1 = os.path.join(FOLDER, "MAPPING_partner_index_v3_4_step1_adv457method_adv462.tsv")
    m2 = os.path.join(FOLDER, "MAPPING_partner_index_v3_4_step2_adv459method_adv462.tsv")
    log.append("STEP 1 (ADV-457 method)\n" + build("partner_index_v3_4_step1", SRC, STEP1, m1, REPS1, SRC_SHA))
    s1 = sha256(STEP1)
    log.append("STEP 2 (ADV-459 method)\n" + build("partner_index_v3_4_step2", STEP1, STEP2, m2, REPS2, s1))
    annex = B459.index_annex(B459.table_c_rows())
    body = open(STEP2, encoding="utf8").read()
    if not body.endswith("\n"):
        body += "\n"
    with open(STEP2, "w", encoding="utf8") as f:
        f.write(body + annex)
    with open(os.path.join(FOLDER, "ANNEX_PARTNER_INDEX_V3_4_20261204_adv462.txt"), "w", encoding="utf8") as f:
        f.write(annex)
    log.append(f"annex appended: {len(annex.splitlines())} lines (built by the ADV-459 function index_annex, imported unchanged)\n")
    text = "".join(log)
    with open(os.path.join(FOLDER, "LOG_build_adv462.txt"), "w", encoding="utf8") as f:
        f.write(text)
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
