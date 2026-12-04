#!/usr/bin/env python3
"""ADV-457: partner copy of the P13-P17 slice panel brief with its Current values box (build script; python3 -I).

Source (frozen, unedited): adv373_slice_panel_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md (Section 13)
Copy (new file, beside the source): COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL_PARTNER_COPY.md
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from partner_copy_lib_adv457 import R, build, main_write  # noqa: E402

BRAIN = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(BRAIN, "adv373_slice_panel_brief_sci_20261202", "COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md")
OUT = SRC.replace(".md", "_PARTNER_COPY.md")
SHA = "714b251339f3170da4290b1d8e4bc8ab7c7d606bd07911eeab27622156020b0b"

CR99 = "the second cold read of this brief together with the AMPAR addendum (2026-12-03)"
REPS = [
    R("reading-note-ticket-labels", "ADV-374, ADV-377, ADV-399",
      "ADV-374 = first cold read (2026-12-02); ADV-377 = closing of its three open points (2026-12-03); ADV-399 = second cold read with the AMPAR addendum (2026-12-03)",
      "and \"ADV-374\", \"ADV-377\" and \"ADV-399\" in sections 9 to 11 are its internal ticket labels (each stands for one dated revision of this text)",
      "and the dated lines of sections 9 to 11 are its internal revision records (each stands for one dated revision of this text)", 1),
    R("further-terms-id", "ADV-399", CR99,
      "Further terms (added 2026-12-03, ADV-399):", "Further terms (added 2026-12-03):", 1),
    R("section-2-1-default-id", "ADV-399", CR99,
      "(default of 2026-12-03, ADV-399; UNCONFIRMED:", "(default of 2026-12-03; UNCONFIRMED:", 1),
    R("mg-correction-id", "ADV-399", CR99,
      "(corrected 2026-12-03, ADV-399; the addendum already said so)", "(corrected 2026-12-03; the addendum already said so)", 1),
    R("s9-line-1-cold-read", "ADV-374 and folder adv374_cold_read_sci_20261202/CLASSIFICATION.tsv",
      "ADV-374 = the first cold read by a fresh delegate; the classification file is the programme's table of the reader's items (not travelling)",
      "(ADV-374, cold read by a fresh delegate given only this document; classification in `adv374_cold_read_sci_20261202/CLASSIFICATION.tsv`)",
      "(cold read by a fresh delegate given only this document; its classification is kept by the programme)", 1),
    R("s9-line-2-open-points", "ADV-374", "same first cold read",
      "- 2026-12-02 (ADV-374), open points", "- 2026-12-02 (same cold read), open points", 1),
    R("s9-line-3-closing", "ADV-377", "the closing of the three open points (Section 10)",
      "- 2026-12-03 (ADV-377): the three open points", "- 2026-12-03: the three open points", 1),
    R("s10-title-and-script-path", "ADV-377 and folder adv377_slice_brief_g2_g4_sci_20261203/receipts/g3_g4_design_table.py",
      "ADV-377 = closing of the three open points; the path is the programme script that computed the design table (not travelling)",
      "(2026-12-03, ADV-377; numbers from `adv377_slice_brief_g2_g4_sci_20261203/receipts/g3_g4_design_table.py`, recomputed blind",
      "(2026-12-03; numbers from a programme script, recomputed blind", 1),
    R("s11-title-id", "ADV-399", CR99,
      "(2026-12-03, ADV-399; history kept; the body above is the current text)", "(2026-12-03; history kept; the body above is the current text)", 1),
    R("s11-result-file-path", "ADV-399 (folder adv399_slice_brief_ampar_cold_read_sci_20261203/RESULT_ADV399_SCI_20261203.md)",
      "the result file of the second cold read (design gaps list); not travelling",
      "the result file of this reading (`adv399_slice_brief_ampar_cold_read_sci_20261203/RESULT_ADV399_SCI_20261203.md`), not repaired",
      "the programme's result file of this reading, not repaired", 1),
    R("s11-repairs-list-ticket-word", "the word 'ticket' (no id)",
      "the repairs list of the second cold read: the reading note that explained the ticket labels (now revision labels)",
      "(a) reading note: ticket labels, S-KO,", "(a) reading note: revision labels, S-KO,", 1),
    R("s12-title-id", "ADV-403", "the programme result that sized the decision rules, the extra window and the block-curve pilot (Section 12)",
      "(2026-12-03, ADV-403; history kept; the body above is the current text)", "(2026-12-03; history kept; the body above is the current text)", 1),
    R("s12-source-path", "ADV-403 (folder adv403_slice_rate_ratio_budget_pilot_sci_20261203/)",
      "the folder of the ADV-403 result; the sheet DESIGN_OPTIONS_SHEET_SLICE_BRIEF.md is kept by name",
      "Source: `adv403_slice_rate_ratio_budget_pilot_sci_20261203/DESIGN_OPTIONS_SHEET_SLICE_BRIEF.md` and its result file",
      "Source: the sheet `DESIGN_OPTIONS_SHEET_SLICE_BRIEF.md` and its result file", 1),
    R("s12-for-ADV", "bare 'ADV' (the programme's coordinator role)",
      "ADV = the programme coordinator; a decision 'for ADV' goes to the programme's contact, not to the laboratory (as the Section 13 reading note says)",
      "(a suggestion for the laboratory and for ADV; not yet a rule)",
      "(a suggestion for the laboratory and for the programme's contact; not yet a rule)", 1),
    R("s13-title-id", "ADV-443", "the programme result that settled three cells and appended the Current values box (Section 13)",
      "(2026-12-04, ADV-443; history kept;", "(2026-12-04; history kept;", 1),
    R("s13-ADV-defined", "bare 'ADV' (definition sentence)",
      "the reading note that defined 'ADV' and 'the programme' as the programme coordinator who wrote the brief",
      "In this brief \"ADV\" and \"the programme\" mean the programme coordinator who wrote it; a decision marked \"for ADV\" goes to the programme's contact, not to the laboratory.",
      "In this brief \"the programme\" means the programme coordinator who wrote it; a decision marked \"for the programme's contact\" goes to that contact, not to the laboratory.", 1),
    R("s13-3-redirection-5", "ADV-403, ADV-443, bare 'ADV'",
      "the redirection that explained the ticket labels ADV-403 (Section 12) and ADV-443 (Section 13); the labels are removed in this copy",
      "5. Reading note: the ticket labels also include ADV-403 (Section 12) and ADV-443 (this section); \"ADV\" is explained at the top of this section.",
      "5. Reading note: the dated lines of Sections 12 and 13 are revision records of this text; \"the programme\" is explained at the top of this section.", 1),
]

if __name__ == "__main__":
    mapping = os.path.join(HERE, "..", "MAPPING_slice_brief_adv457.tsv")
    log = os.path.join(HERE, "..", "LOG_slice_brief_adv457.txt")
    rep = build("slice_brief", SRC, OUT, mapping, REPS, SHA)
    main_write(log, rep)
