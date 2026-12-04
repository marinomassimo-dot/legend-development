#!/usr/bin/env python3
"""ADV-465 (b): partner index v3.5 from v3.4, and its partner copy (python3 -I build_index_v3_5_adv465.py).

Step 0: PARTNER_INDEX_V3_4_20261204.md (ADV-462, frozen, sha pinned) -> PARTNER_INDEX_V3_5_20261204.md by asserted replacements: the five ruled items
        (30 decisions; k of 4 to 7; Q7 and L13 as WW1 partner engagement per total tag A with the domain scope; PQ3 part (b); the name A1-INT)
        and, stated as extra, the qualification count 48 to 56 with its totals (the brief v1.3 and sheet v1.5 print 48 to 56; the page v3.2 gets the same range)
        and the row-6 pointer to the addendum A1-INT. The Annex's claim about the order of its codes is rewritten in the Annex builder (below).
Step 1 and 2: the ADV-462 replacements REPS1 and REPS2 (imported unchanged, same texts and counts) -> partner copy; then the Annex re-derived
        from Table C v1.5 by key_data_adv465 (40 codes -> 42; kinds, parties, numbers and deferred status checked against the sheet).
New files only; the v3.4 files are not touched."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
BRAIN = os.path.abspath(os.path.join(FOLDER, ".."))
sys.path.insert(0, os.path.join(BRAIN, "adv457_partner_copy_hygiene_sci_20261204", "receipts"))
sys.path.insert(0, os.path.join(BRAIN, "adv459_partner_package_self_contained_sci_20261204", "receipts"))
sys.path.insert(0, os.path.join(BRAIN, "adv462_index_v3_4_pup_remainder_sci_20261204", "receipts"))
sys.path.insert(0, HERE)
from partner_copy_lib_adv457 import R, build, sha256  # noqa: E402
import build_index_v3_4_partner_copy_adv462 as B462  # noqa: E402  (import only; its main() is guarded)
import key_data_adv465 as K  # noqa: E402

SRC34 = os.path.join(BRAIN, "adv462_index_v3_4_pup_remainder_sci_20261204", "PARTNER_INDEX_V3_4_20261204.md")
SRC34_SHA = "46a6e6736da5966ceba85f7d60c39523fabe5008269da7f90a146961493cf784"
SRC35 = os.path.join(FOLDER, "PARTNER_INDEX_V3_5_20261204.md")
STEP1 = os.path.join(FOLDER, "PARTNER_INDEX_V3_5_20261204_PARTNER_COPY.md")
PKGIDX = os.path.join(FOLDER, "partner_package_index_v3_5")
STEP2 = os.path.join(PKGIDX, "PARTNER_INDEX_V3_5_20261204.md")
TABLE_C = os.path.join(BRAIN, "adv463_joint_plan_v1_5_sci_20261204", "TABLE_C_DECISIONS_V1_5.tsv")
A1_PKG_NAME = "ADDENDUM_A1_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md"

# ---- step 0
REPS0 = [
    R("v35-title", "version label", "version 3.4 to 3.5", "(one page, version 3.4, 2026-12-04)", "(one page, version 3.5, 2026-12-04)", 1),
    R("v35-terms-A1-names", "ruled item: the name A1 used for two addenda",
      "the replacement brief's addendum is A1 (this page's only A1); the sixth brief's addendum on exon-deleted products is A1-INT (the sheet's name); the pup brief's arms A1, A2 are arms",
      "**None stated** = the brief gives no calendar;",
      "**A1** = the replacement brief's optional late-arm addendum; **A1-INT** = the sixth brief's optional addendum on in-frame exon-deleted products (the numbering A0 to A12 of its own sections is not the name of an addendum); \"arms A1 and A2\" of the pup brief are arms, not addenda. **None stated** = the brief gives no calendar;", 1),
    R("v35-row6-addendum-pointer", "ruled item: A1-INT named with its file; D26",
      "the sixth brief's optional addendum is now in the package",
      "`COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md`, 2026-12-04 |",
      "`COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md`, 2026-12-04; optional addendum **A1-INT** `" + A1_PKG_NAME + "` (two in-frame exon-deleted products; decision D26) |", 1),
    R("v35-row6-qualification-stage", "extra (consistency with brief v1.3 and sheet v1.5): qualification conditions per run",
      "brief v1.3 counts 12 per run with one candidate control, 13 or 14 with two or three", "(4 runs, 12 conditions each)", "(4 runs, 12 to 14 conditions each)", 1),
    R("v35-row6-qualification-count", "extra: 48 to 56 conditions (brief v1.3; sheet A.1 and D24)", "same", "48 conditions in qualification;",
      "48 to 56 conditions in qualification (by the number of candidate interference controls, one to three);", 1),
    R("v35-row6-totals", "extra: totals follow the qualification range (sheet D24: 186 to 194 and 278 to 286)", "same",
      "186 conditions and 10 runs at k = 3, 278 and 14 at k = 5;", "186 to 194 conditions and 10 runs at k = 3, 278 to 286 and 14 at k = 5;", 1),
    R("v35-row6-k-range", "ruled item: k of 4 to 7 (brief v1.3 Table 3: SD 0.06 to 0.12 give 4 to 7; above 8 at 0.15)", "same",
      "it needs k of 4 to 8 (more if the spread is 0.15 or more)", "it needs k of 4 to 7 at a spread up to 0.12 (above 8 at 0.15)", 1),
    R("v35-row6-blocker", "ruled item: Q7 and L13 wording applied to the same phrase in the row's last cell", "brief v1.3 GO gate: WW1 partner engagement per total tag A",
      "the laboratory's functional readout per domain (not built)", "the laboratory's readout of first-WW-domain partner engagement per total tag A (not built)", 1),
    R("v35-q3-part-a", "ruled item: PQ3 part (b); part (a) marker", "the question's first part, unchanged text",
      "(3) The pup brief's null Stage 2", "(3) **(a)** The pup brief's null Stage 2", 1),
    R("v35-q3-part-b", "ruled item: PQ3 part (b) from the sheet B.2", "the spare-cortex question: the pup brief's own assays use the P17 null cortex block; no document says whether any is spare",
      "no P20 or P30)? [PQ3; L9]",
      "no P20 or P30)? **(b)** For the cortex of the five regions, the only P17 null cortex that the pup brief produces is the block that its own assays use (aliquots P and L): would any of it be spare after those assays? No document says. [PQ3; L9]", 1),
    R("v35-q7", "ruled item: Q7 as WW1 partner engagement per total tag A with the domain scope", "brief v1.3 GO gate and Section 9 scope; sheet PQ7",
      "(7) Which functional readout of WWOX does it hold for the first WW domain and for the catalytic domain? [PQ7; L13]",
      "(7) Which readout of partner engagement of the first WW domain, per total tag A, does it hold? (A readout that depends on the catalytic domain is welcome but not expected, and no GO of the sixth brief rests on one.) [PQ7; L13]", 1),
    R("v35-decisions-count", "ruled item: 28 to 30 decisions (sheet v1.5: D26, D27 added)", "Table C v1.5", "28 decisions and 12 information requests (items a party reports:",
      "30 decisions and 12 information requests (items a party reports:", 1),
    R("v35-decisions-split", "ruled item: ready, deferred, owners", "Table C v1.5: 26 ready, 4 deferred (D9, D12, D15, D27); funder 20, owners 3, laboratory 7",
      "Of the 28, 25 are ready and 3 deferred (D9, D12, D15); 18 are the funder's,", "Of the 30, 26 are ready and 4 deferred (D9, D12, D15, D27); 20 are the funder's,", 1),
    R("v35-by-brief", "ruled item: D26, D27 belong to the sixth brief", "Table C v1.5", "interference D23, D24, D25, L13;", "interference D23 to D27, L13;", 1),
]

# ---- step 2 additions: the Annex builder (re-derived keys, 42 codes)
def annex():
    out = ["", "---", "", "## Annex to this page: key to the codes, and what this package holds", "",
           "Added for the partner; nothing above this line changes meaning. The codes in square brackets after the eight questions and in the "
           "paragraph \"Decisions\" are the sender's own labels for rows of its joint plan and decision sheet; each is keyed here in one line, in code order "
           "(D1 to D27, then L1 to L13, with L2a, L2b, L10a and L10b in place); the sheet's own table runs in a different order. "
           "**PQ1 to PQ8** are the eight questions above, in order (PQ1 is question 1, and so on). "
           "A code beginning with **D** is a decision or an order sheet; one beginning with **L** is an item the laboratory reports or chooses; "
           "the \"kind\" column says whether the item is a decision (D) or a list of information a party reports (I).", "", K.ROLES, "",
           "| Code | Kind | Who answers | Brief | What it is |", "|---|---|---|---|---|"]
    for code, kind, who, brief, gloss in K.CODES:
        out.append(f"| {code} | {kind} | {who} | {brief} | {gloss} |")
    out += ["", "| Partner question | Same as | Linked item |", "|---|---|---|"]
    for pq, n, link in K.PQ:
        out.append(f"| {pq} | question {n} above | {link} |")
    out += ["", "**Files of this package** (all in one folder): this page; the RNA readout brief and its addendum "
            "`ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md`; the variant interference brief and its addendum A1-INT `" + A1_PKG_NAME + "`; "
            "the slice panel brief and its addendum `ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md`; the pup cohort brief; and `READ_ME_FIRST.md`. "
            "**Listed on this page but not in this package:** the myelin Stage 1 brief, the replacement time-course brief and its optional late-arm addendum (A1), "
            "the two design-options sheets and the sender's joint sheet (its derivations, sections A.2 to A.4 and B.3, are therefore not available to you; "
            "the eight questions above are stated in full and none of them asks you to open the sheet).", ""]
    return "\n".join(out)


def main():
    log = []
    os.makedirs(PKGIDX, exist_ok=True)
    m0 = os.path.join(FOLDER, "MAPPING_partner_index_v3_5_step0_source_adv465.tsv")
    m1 = os.path.join(FOLDER, "MAPPING_partner_index_v3_5_step1_adv457method_adv465.tsv")
    m2 = os.path.join(FOLDER, "MAPPING_partner_index_v3_5_step2_adv459method_adv465.tsv")
    log.append("STEP 0 (v3.4 source -> v3.5 source; asserted replacements)\n" + build("partner_index_v3_5_step0", SRC34, SRC35, m0, REPS0, SRC34_SHA))
    s35 = sha256(SRC35)
    log.append("STEP 1 (ADV-457 method, ADV-462 replacements)\n" + build("partner_index_v3_5_step1", SRC35, STEP1, m1, B462.REPS1, s35))
    s1 = sha256(STEP1)
    log.append("STEP 2 (ADV-459 method, ADV-462 replacements)\n" + build("partner_index_v3_5_step2", STEP1, STEP2, m2, B462.REPS2, s1))
    lg, st = K.derive_and_check(TABLE_C)
    log.append("ANNEX KEYS re-derived from Table C v1.5:\n  " + "\n  ".join(lg) + "\n")
    a = annex()
    body = open(STEP2, encoding="utf8").read()
    if not body.endswith("\n"):
        body += "\n"
    with open(STEP2, "w", encoding="utf8") as f:
        f.write(body + a)
    with open(os.path.join(FOLDER, "ANNEX_PARTNER_INDEX_V3_5_20261204_adv465.txt"), "w", encoding="utf8") as f:
        f.write(a)
    log.append(f"annex appended: {len(a.splitlines())} lines; v3.5 source sha-256 {s35}; step-1 copy {s1}; package copy {sha256(STEP2)}\n")
    text = "".join(log)
    with open(os.path.join(FOLDER, "LOG_build_index_adv465.txt"), "w", encoding="utf8") as f:
        f.write(text)
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
