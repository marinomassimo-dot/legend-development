#!/usr/bin/env python3
"""ADV-457: partner copy of the c.410G>A RNA readout brief and of its addendum v2 (build script; python3 -I).

Sources (frozen, unedited):
  adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md
  adv434_partner_documents_v2_corrections_applied_sci_20261204/ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md
Copies (new files, each beside its source): ..._PARTNER_COPY.md
The brief and its addendum are one document for the partner (the addendum is optional and travels with the brief),
so one script builds both; each has its own mapping file and log.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from partner_copy_lib_adv457 import R, build, main_write  # noqa: E402

BRAIN = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC_BRIEF = os.path.join(BRAIN, "adv369_rna_readout_brief_sci_20261202", "COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md")
SHA_BRIEF = "9c80ccb1a67ceecfcd00fcdbc60b884626779e39d18bf7f4719001b8bc792aab"
SRC_ADD = os.path.join(BRAIN, "adv434_partner_documents_v2_corrections_applied_sci_20261204",
                       "ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md")
SHA_ADD = "2d744acf84f077633ced6b84c521f2d78391f7f4b5cae2ec29c8e69ca3a191d9"

FIRST = "the first cold read of this brief (2026-12-02)"
SECOND = "the second cold read (sections 13 and 14; 2026-12-03)"

BRIEF = [
    R("header-internal-labels", "ADV-368", "the calibration of SpliceAI scores on published first-or-last-exonic-base variants (the table `receipts/control_table.tsv`)",
      "Internal labels (ADV-368, `receipts/`,", "Internal labels (`receipts/`,", 1),
    R("reading-note-2-id", "ADV-400", SECOND,
      "Reading note 2 (2026-12-03, ADV-400, for sections 13 to 15).", "Reading note 2 (2026-12-03, for sections 13 to 15).", 1),
    R("calibration-table-id", "ADV-368", "the programme's calibration table (26 variants, SpliceAI against observed aberrant RNA)",
      "(calibration table: ADV-368, `receipts/control_table.tsv`)", "(calibration table: `receipts/control_table.tsv`)", 1),
    R("predictions-file-name", "ADV-369 (in the file name PREDICTIONS_ADV369_FIXED_BEFORE_ANY_SEQUENCE.md)",
      "the predictions file of the work that wrote this brief (ADV-369): the sizes were predicted before any sequence was read",
      "(`PREDICTIONS_ADV369_FIXED_BEFORE_ANY_SEQUENCE.md`)", "(the programme's predictions file)", 1),
    R("reading-note-sizes-quoted", "ADV-400", SECOND,
      "Reading note (ADV-400): the sizes quoted in sections", "Reading note: the sizes quoted in sections", 1),
    R("reading-note-sizes-named", "ADV-400", SECOND,
      "Reading note (ADV-400): the sizes named in this table", "Reading note: the sizes named in this table", 1),
    R("s12-line-1-cold-read", "ADV-374 and folder adv374_cold_read_sci_20261202/CLASSIFICATION.tsv",
      "ADV-374 = the first cold read by a fresh delegate (2026-12-02); the classification file is the programme's table of that reader's items (not travelling)",
      "(ADV-374, cold read by a fresh delegate given only this document; classification in `adv374_cold_read_sci_20261202/CLASSIFICATION.tsv`)",
      "(cold read by a fresh delegate given only this document; its classification is kept by the programme)", 1),
    R("s12-line-1-gap-g1", "ADV-374", "the result file of the first cold read, where design gap G1 (vector-anchored primers and minigene product sizes) is listed",
      "(design gap G1 of the ADV-374 result file)", "(design gap G1 of the result file of that cold read)", 1),
    R("s12-line-2-section-13", "ADV-376", "the work that added section 13 (vector-anchored readout of the minigene arm)",
      "- 2026-12-03 (ADV-376): section 13 added", "- 2026-12-03: section 13 added", 1),
    R("s12-line-3-section-14", "ADV-391", "the work that added section 14 (numeric rule for the partial outcome, second host, first-exonic-base control)",
      "- 2026-12-03 (ADV-391): section 14 added", "- 2026-12-03: section 14 added", 1),
    R("s12-line-4-cold-read-2", "ADV-400, ADV-391 and folder adv400_rna_brief_cold_read_sci_20261203/CLASSIFICATION.tsv",
      "ADV-400 = the second cold read (sections 13 and 14, 2026-12-03); ADV-391 = the work that added section 14; the classification file is the programme's table of that reader's items (not travelling)",
      "(ADV-400, cold read of sections 13 and 14 by a fresh delegate given only this document as it stood after ADV-391; classification in `adv400_rna_brief_cold_read_sci_20261203/CLASSIFICATION.tsv`)",
      "(second cold read, of sections 13 and 14, by a fresh delegate given only this document as it stood after section 14 was added; its classification is kept by the programme)", 1),
    R("s12-line-5-gaps-g1-g2", "ADV-402, ADV-400 and folder adv402_rna_brief_g1_g2_sci_20261203/RESULT_ADV402_SCI_20261203.md",
      "ADV-402 = the work that read the two open design gaps (vector sequence G1; second-host splicing precedents G2) from open sources; ADV-400 = the second cold read that listed them",
      "(ADV-402, the two open design gaps G1 and G2 of ADV-400 read from open sources only; `adv402_rna_brief_g1_g2_sci_20261203/RESULT_ADV402_SCI_20261203.md`)",
      "(the two open design gaps G1 and G2 of the second cold read, read from open sources only; the programme's result note)", 1),
    R("s13-title", "ADV-376, ADV-374", "ADV-376 = the work that added section 13; ADV-374 = the first cold read that found design gap G1",
      "(ADV-376, 2026-12-03; closes design gap G1 of the ADV-374 cold read;", "(2026-12-03; closes design gap G1 of the first cold read;", 1),
    R("s13-script-folder", "folder adv376_rna_minigene_primers_sci_20261203 (ticket ADV-376)",
      "the programme folder that holds the two scripts named just before it (not travelling)",
      "(folder `adv376_rna_minigene_primers_sci_20261203`, stdlib,", "(stdlib,", 1),
    R("s14-title", "ADV-391", "the work that added section 14",
      "(ADV-391, 2026-12-03, repaired after a cold read the same day;", "(2026-12-03, repaired after a cold read the same day;", 1),
    R("s15-title", "ADV-400", SECOND,
      "(ADV-400, 2026-12-03, after a receiver-style cold read", "(2026-12-03, after a receiver-style cold read", 1),
]

ADDENDUM = [
    R("dated-ruling-label", "ADV host, ADV-438 item 438-A8 (the phrase 'Dated ruling')",
      "the host's ruling on the figure 159 and the phrase 'at most 99 or 111', taken from the ticket ADV-438 (second read of the addendum and index), its item 438-A8; the body of the note is kept unchanged",
      "> **Dated ruling (ADV host, 2026-12-04, from ADV-438 item 438-A8; the text above is kept).**",
      "> **Dated note (2026-12-04; the text above is kept).**", 1),
]

if __name__ == "__main__":
    here_up = os.path.join(HERE, "..")
    r1 = build("rna_brief", SRC_BRIEF, SRC_BRIEF.replace(".md", "_PARTNER_COPY.md"),
               os.path.join(here_up, "MAPPING_rna_brief_adv457.tsv"), BRIEF, SHA_BRIEF)
    r2 = build("rna_addendum_v2", SRC_ADD, SRC_ADD.replace(".md", "_PARTNER_COPY.md"),
               os.path.join(here_up, "MAPPING_rna_addendum_v2_adv457.tsv"), ADDENDUM, SHA_ADD)
    main_write(os.path.join(here_up, "LOG_rna_brief_and_addendum_adv457.txt"), r1 + r2)
