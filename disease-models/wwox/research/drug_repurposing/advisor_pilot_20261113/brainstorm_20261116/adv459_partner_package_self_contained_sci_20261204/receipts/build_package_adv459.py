#!/usr/bin/env python3
"""ADV-459: build the partner package (seven copies, appended keys, files that travel). Run: python3 -I build_package_adv459.py

Inputs (all frozen, never edited): the six ADV-457 partner copies (sha-256 pinned), the AMPAR addendum source (sha-256 pinned),
Table C of the joint sheet v1.4, the pup design-options sheet, and five files named by the briefs as travelling with them.
Method: ADV-457's asserted-replacement library (imported from its receipts folder, unchanged).
  1. AMPAR addendum: ids removed (asserted replacements) -> new seventh copy.
  2. the six ADV-457 copies: pointer replacements (asserted counts) -> package copy; then an appended Annex (text added after the last line; nothing above it changes except the listed pointers).
  3. travelling files: copied byte-identical except one docstring line that carries a ticket id (asserted), output of the scripts compared.
Outputs: ../partner_package/*, ../MAPPING_*_adv459.tsv, ../LOG_build_adv459.txt
"""
import csv
import hashlib
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
BRAIN = os.path.abspath(os.path.join(FOLDER, ".."))
sys.path.insert(0, os.path.join(BRAIN, "adv457_partner_copy_hygiene_sci_20261204", "receipts"))
sys.path.insert(0, HERE)
from partner_copy_lib_adv457 import R, build, sha256  # noqa: E402
import key_data_adv459 as K  # noqa: E402

PKG = os.path.join(FOLDER, "partner_package")
TRAVEL = os.path.join(PKG, "files_that_travel")
os.makedirs(TRAVEL, exist_ok=True)


def p(*a):
    return os.path.join(BRAIN, *a)


# name in the package -> (ADV-457 copy, sha-256)
COPIES = {
    "PARTNER_INDEX_V3_3_20261204.md": (p("adv448_joint_plan_v1_4_partner_index_v3_3_sci_20261204", "PARTNER_INDEX_V3_3_20261204_PARTNER_COPY.md"),
                                       "06f2f73bf087fd8aa0bbb156008be3b1636e43041249e1046626254c3deb26cc"),
    "COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md": (p("adv369_rna_readout_brief_sci_20261202", "COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT_PARTNER_COPY.md"),
                                                      "576b782c19d2c5ac0674386ed69e71d83e554afea2e1bf70dfa87bd79a6d23cc"),
    "ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md": (p("adv434_partner_documents_v2_corrections_applied_sci_20261204", "ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204_PARTNER_COPY.md"),
                                                                       "23f79a9f9cd0ec8460444a43c324d522f9aee6920216edddc2c23b7c3c14ba18"),
    "COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md": (p("adv452_interference_brief_v1_2_sci_20261204", "COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST_V1_3_20261204_PARTNER_COPY.md"),
                                                             "1b19fd738aafc34cca48f65541defe1429cc207b6e4c09956387a6566f309ff1"),
    "COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md": (p("adv373_slice_panel_brief_sci_20261202", "COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL_PARTNER_COPY.md"),
                                                       "7ed74e634b64f19dd0453b81705f188955c3c4186c0e6be0383c331e3d51eed1"),
    "COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md": (p("adv390_pup_cohort_brief_sci_20261203", "COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL_PARTNER_COPY.md"),
                                                        "f290d7875c01011ced89d48716aff5ee9f5613b42c0d7b8b1221d6f3ce216d53"),
}
AMPAR_SRC = p("adv382_perampanel_ampa_arm_sci_20261203", "ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md")
AMPAR_SHA = "3e0f805d2d894adef2a37a651e31a286e0ee000d389687fa4da2a5bb47c1620a"
AMPAR_NAME = "ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md"
TABLE_C = p("adv448_joint_plan_v1_4_partner_index_v3_3_sci_20261204", "TABLE_C_DECISIONS_V1_4.tsv")
PUP_SHEET = p("adv398_pup_design_options_sci_20261203", "DESIGN_OPTIONS_SHEET_PUP_BRIEF.md")

PROG = "the programme's contact"

# ---------------------------------------------------------------- 1. AMPAR addendum (ids removed)
CR = "the second cold read of the slice brief with this addendum (2026-12-03)"
AMPAR_REPS = [
    R("reading-note-id", "ADV-399", CR, "(revised 2026-12-03, ADV-399: the earlier text", "(revised 2026-12-03: the earlier text", 1),
    R("verification-default-id", "ADV-399", CR, "(default of ADV-399, UNCONFIRMED:", "(default of 2026-12-03, UNCONFIRMED:", 1),
    R("zones-id-and-veto", "ADV-399; bare ADV (the programme coordinator's veto)", CR + "; ADV = the programme coordinator",
      "(added 2026-12-03, ADV-399, from the numbers already in this addendum, no new number; ADV may veto)",
      "(added 2026-12-03, from the numbers already in this addendum, no new number; " + PROG + " may veto)", 1),
    R("reference-count-id", "ADV-399", CR, "(stated 2026-12-03, ADV-399): 9 bursting", "(stated 2026-12-03): 9 bursting", 1),
    R("provenance-script-path", "receipts/ampa_arm_numbers.py",
      "the programme script that computed the rows of section 6 (not travelling); the result file of the addendum is the programme's",
      "the computed rows come from `receipts/ampa_arm_numbers.py`, recomputed blind by an independent reader (result file, section 3)",
      "the computed rows come from a programme script, recomputed blind by an independent reader", 1),
    R("section-9-title-id", "ADV-399", CR, "(2026-12-03, ADV-399; history kept;", "(2026-12-03; history kept;", 1),
    R("section-9-ADV-377", "ADV-377", "the cold read of the slice brief that retired the symbol f and the name 'late NMDAR recurrence charge'",
      "(retired from the brief on 2026-12-03 by ADV-377)", "(retired from the brief on 2026-12-03)", 1),
    R("section-9-own-checks-path", "adv399_slice_brief_ampar_cold_read_sci_20261203/own_checks/",
      "folder of the programme's recomputation of the g cell counts (not travelling)",
      "recomputed in `adv399_slice_brief_ampar_cold_read_sci_20261203/own_checks/`", "recomputed by the programme", 1),
    R("section-9-result-file", "the programme's result file (no id)", "the result file of the second cold read (not travelling)",
      "listed as design gaps in the result file:", "listed as design gaps in the programme's result file:", 1),
]

# ---------------------------------------------------------------- 2. pointer replacements for the six copies
INDEX_ANNEX_PTR = "keyed in the Annex of this page"
REPS = {
    "PARTNER_INDEX_V3_3_20261204.md": [
        R("laboratory-decisions-pointer", "sheet pointer", "the 7 laboratory decisions are listed in Table C of the sheet; now keyed in the Annex",
          "the 7 laboratory decisions in the sheet", "the 7 laboratory decisions, " + INDEX_ANNEX_PTR, 1),
        R("order-sheet-gloss", "two meanings of 'order sheet' (ADV-457 receiver finding 19)",
          "index gloss named compound or vector design, comparator, mouse line and background (the myelin and replacement meaning); D25 and the interference brief mean sequences, host, tags, order of alleles and contact; one concept, content differs by brief",
          "**Order sheet** = one funder page naming compound or vector design, comparator, mouse line and background.",
          "**Order sheet** = one funder page listing what a brief needs ordered; its content differs by brief (keys D1, D17, D25 in the Annex).", 1),
        R("sheet-definition", "(on request)", "the sheet itself is not part of the package; the codes it uses are keyed in the Annex",
          "**the sheet** = the joint plan and decision sheet (on request).",
          "**the sheet** = the sender's joint plan and decision sheet (not part of this package; the codes it uses are " + INDEX_ANNEX_PTR + ").", 1),
        R("rna-addendum-file", "'figures sent on request'", "the RNA addendum is in the package under its own file name",
          "with a decay arm; figures sent on request)", "with a decay arm; file `ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md`)", 1),
        R("table-c-pointer", "(sheet, Table C)", "Table C of the sheet = the decision table; keyed in the Annex",
          "**Decisions** (sheet, Table C):", "**Decisions** (" + INDEX_ANNEX_PTR + "):", 1),
        R("duplicate-item-number", "(4) (4)  [typographic: item number printed twice; ADV-457 verified]", "question 4 of the eight",
          "(4) (4) If the laboratory", "(4) If the laboratory", 1),
    ],
    "COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md": [],
    "ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md": [
        R("bound-wording-159", "'at most 159' and '111 at most' (dated ruling of 2026-12-04 at the foot of this addendum)",
          "the ruling: 159 and 'at most 99 or 111' are not upper bounds; 159 counts neither a further extension of the third clone nor shared sets",
          "(111 at most with extensions of calls, and at most 159 if a third clone and a second mock-edited clone are also needed)",
          "(up to 111 with extensions of calls, and 159 if a third clone and a second mock-edited clone are also needed; neither is an upper bound: more is needed if an added clone is needed, and 159 counts neither a further extension of the third clone nor shared sets)", 1),
    ],
    "COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md": [],
    "COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md": [],
    "COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md": [
        R("F1-F4-pointer", "'the sheet (F1 to F4)'", "F1 to F4 are rows of the pup design-options sheet; now printed in the Annex",
          "are listed first in the sheet (F1 to F4).", "are listed in the Annex at the end of this document (F1 to F4).", 1),
    ],
}


# ---------------------------------------------------------------- annex texts
def table_c_rows():
    return {r["id"]: r for r in csv.DictReader(open(TABLE_C, encoding="utf8"), delimiter="\t")}


def pup_f_rows():
    rows = {}
    for line in open(PUP_SHEET, encoding="utf8"):
        m = re.match(r"\| (F[1-4]) \| (.*?) \| (.*?) \| (.*) \|\s*$", line)
        if m:
            rows[m.group(1)] = (m.group(2), m.group(3))
    assert sorted(rows) == K.PUP_F, rows
    return rows


def index_annex(tc):
    out = ["", "---", "", "## Annex to this page: key to the codes, and what this package holds", "",
           "Added for the partner; nothing above this line changes meaning. The codes in square brackets after the eight questions and in the "
           "paragraph \"Decisions\" are the sender's own labels for rows of its joint plan and decision sheet; each is keyed here in one line, in the order of the sheet's table. "
           "**PQ1 to PQ8** are the eight questions above, in order (PQ1 is question 1, and so on). "
           "A code beginning with **D** is a decision or an order sheet; one beginning with **L** is an item the laboratory reports or chooses; "
           "the \"kind\" column says whether the item is a decision (D) or a list of information a party reports (I).", "", K.ROLES, "",
           "| Code | Kind | Who answers | Brief | What it is |", "|---|---|---|---|---|"]
    for code, kind, who, brief, gloss in K.CODES:
        assert code in tc, code
        out.append(f"| {code} | {kind} | {who} | {brief} | {gloss} |")
    out += ["", "| Partner question | Same as | Linked item |", "|---|---|---|"]
    for pq, n, link in K.PQ:
        out.append(f"| {pq} | question {n} above | {link} |")
    out += ["", "**Files of this package** (all in one folder): this page; the RNA readout brief and its addendum "
            "`ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md`; the variant interference brief; the slice panel brief and its addendum "
            "`" + AMPAR_NAME + "`; the pup cohort brief. "
            "**Listed on this page but not in this package:** the myelin Stage 1 brief, the replacement time-course brief and its optional late-arm addendum, "
            "the two design-options sheets and the sender's joint sheet (its derivations, sections A.2 to A.4 and B.3, are therefore not available to you; "
            "the eight questions above are stated in full and none of them asks you to open the sheet).", ""]
    return "\n".join(out)


def slice_annex(ampar_text):
    def span(a, b):
        i = ampar_text.index(a)
        j = ampar_text.index(b, i) + len(b)
        s = ampar_text[i:j]
        assert s in ampar_text
        return s
    g = span("g is the fraction of the fast evoked excitatory transmission removed", "never the primary reading")
    ver = span("a slice counts as verified when its point estimate of g is at least 0.9 at the start and at the end of the count window", "of its own slope reported")
    e1 = span("the AMPAR quantum supplies the depolarisation that unblocks the NMDAR", "(the event is all or none)")
    e2 = span("the NMDAR is unblocked by another source", "or the synapses carry no AMPAR")
    zones = span("Reading zones by the silent share at a verified g of at least 0.9", "between 40 and 60 percent nothing is concluded")
    out = ["", "---", "", "## Annex: the quantities of Sections 12 and 13 that are defined in the addendum", "",
           "Added for the partner; nothing above this line changes meaning except file-name pointers. The addendum `" + AMPAR_NAME +
           "` travels with this brief and is the authority; the passages below are copied from it unchanged so that this brief can be read without opening it first.", "",
           "- **g** (reading note of the addendum): \"" + g + "\".",
           "- **A slice counts as verified** (addendum Section 1, block-verification row): \"" + ver + "\". "
           "**Verified share** (as used in Sections 12 and 13 of this brief): the fraction of the AMPAR-arm slices that count as verified in this sense; a verified share of 0.68 means that 0.68 of those slices verify.",
           "- **E1** (addendum Section 2): \"" + e1 + "\". **E2**: \"" + e2 + "\". The rule of Section 6 of the addendum that this brief sizes (9 bursting slices per arm) is the E1 rule.",
           "- **Decision zones** (addendum Section 5): \"" + zones + "\".", ""]
    return "\n".join(out), [g, ver, e1, e2, zones]


def pup_annex(pf):
    out = ["", "---", "", "## Annex: the four funder decisions F1 to F4 named in Sections 16 and 19", "",
           "Added for the partner; nothing above this line changes meaning except one pointer. Sections 16 and 19 refer to F1 to F4, four decisions that belong to the "
           "funder, not to the laboratory (in the index of the briefs they are D3 to D6). Each is given as in the sender's option sheet: the decision, then its options. "
           "The current chance of showing equivalence at each size is the box of Section 19.1 (it supersedes the values of Section 16).", "",
           "| Code | Decision | Options |", "|---|---|---|"]
    for k in K.PUP_F:
        out.append(f"| {k} | {pf[k][0]} | {pf[k][1]} |")
    out.append("")
    return "\n".join(out)


# ---------------------------------------------------------------- 3. travelling files
TRAVEL_FILES = [
    # (source, name, expected sha, docstring id replacement or None)
    (p("adv431_dominant_negative_brief_sci_20261204", "design_table_adv431_standalone.py"), "design_table_adv431_standalone.py",
     "7646eeb55ec098e1e45890f5536673858830012a3dccb49ed54065ed0ea1b30b", ('"""ADV-431 design table:', '"""Design table:')),
    (p("adv431_dominant_negative_brief_sci_20261204", "design_table_adv431.txt"), "design_table_adv431.txt",
     "724120f37627818c1e627d01ffe086803821e5e762576866dcefac707d6f9852", None),
    (p("adv452_interference_brief_v1_2_sci_20261204", "receipts", "delta_counts_adv452.py"), "delta_counts_adv452.py",
     "69498225bb973abe5fad607d5196f8fc52f16b8cb4df889315bd244f7799138b", ('"""ADV-452 delta script:', '"""Delta script:')),
    (p("adv390_pup_cohort_brief_sci_20261203", "receipts", "design_table.py"), "design_table.py",
     "c3e179a1c3eee0c6f4d615376fd352a4123d68266a4aa55e5cd93e25b5922aa0", ('"""ADV-390 design arithmetic', '"""Design arithmetic')),
    (p("adv390_pup_cohort_brief_sci_20261203", "receipts", "design_table.txt"), "design_table.txt",
     "a7130b3b738f32da9904fe56a15c31c9f6dfc512c91debe126a28d1e994940a1", None),
]


def run(script):
    r = subprocess.run([sys.executable, "-I", script], capture_output=True, text=True, cwd=os.path.dirname(script))
    return r.returncode, r.stdout


def main():
    log = []
    os.makedirs(PKG, exist_ok=True)
    # 1. AMPAR addendum
    out = os.path.join(PKG, AMPAR_NAME)
    mp = os.path.join(FOLDER, "MAPPING_ampar_addendum_adv459.tsv")
    log.append(build("ampar_addendum", AMPAR_SRC, out, mp, AMPAR_REPS, AMPAR_SHA))
    ampar_text = open(out, encoding="utf8").read()
    # 2. six copies
    tc = table_c_rows()
    pf = pup_f_rows()
    annex_sources = {}
    for name, (src, sha) in COPIES.items():
        out = os.path.join(PKG, name)
        reps = REPS[name]
        mp = os.path.join(FOLDER, "MAPPING_%s_adv459.tsv" % name.split(".")[0][:60])
        if reps:
            log.append(build(name, src, out, mp, reps, sha))
        else:
            assert sha256(src) == sha, name
            shutil.copyfile(src, out)
            with open(mp, "w", encoding="utf8") as f:
                f.write("doc\tsource_file\tsource_line\treplacement\tremoved_ids\tpointed_to\tsource_fragment\tcopy_fragment\n")
            log.append(f"[{name}] no pointer replacement (copy of the ADV-457 file)\n")
        annex = None
        if name == "PARTNER_INDEX_V3_3_20261204.md":
            annex = index_annex(tc)
        elif name == "COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md":
            annex, spans = slice_annex(ampar_text)
            annex_sources[name] = spans
        elif name == "COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md":
            annex = pup_annex(pf)
        if annex:
            body = open(out, encoding="utf8").read()
            if not body.endswith("\n"):
                body += "\n"
            with open(out, "w", encoding="utf8") as f:
                f.write(body + annex)
            with open(os.path.join(FOLDER, "ANNEX_" + name.split(".")[0][:60] + "_adv459.txt"), "w", encoding="utf8") as f:
                f.write(annex)
            log.append(f"[{name}] annex appended: {len(annex.splitlines())} lines\n")
    # 3. travelling files
    for src, name, sha, rep in TRAVEL_FILES:
        assert sha256(src) == sha, name
        data = open(src, encoding="utf8").read()
        if rep:
            assert data.count(rep[0]) == 1, name
            data = data.replace(rep[0], rep[1])
        dst = os.path.join(TRAVEL, name)
        with open(dst, "w", encoding="utf8") as f:
            f.write(data)
        os.chmod(dst, 0o755 if name.endswith(".py") else 0o644)
        if name.endswith(".py"):
            c1, o1 = run(src)
            c2, o2 = run(dst)
            same = (c1 == c2 == 0 and o1 == o2)
            log.append(f"[travel {name}] script output of source and copy identical: {same} (exit {c1}/{c2}, {len(o1)} chars)\n")
            assert same, name
        else:
            log.append(f"[travel {name}] copied byte-identical: {sha256(dst) == sha}\n")
    # the output files must equal the output of their script
    for scr, txt in (("design_table.py", "design_table.txt"), ("design_table_adv431_standalone.py", "design_table_adv431.txt")):
        c, o = run(os.path.join(TRAVEL, scr))
        same = o.strip() == open(os.path.join(TRAVEL, txt), encoding="utf8").read().strip()
        log.append(f"[travel] stdout of {scr} equals {txt}: {same}\n")
    text = "".join(log)
    with open(os.path.join(FOLDER, "LOG_build_adv459.txt"), "w", encoding="utf8") as f:
        f.write(text)
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
