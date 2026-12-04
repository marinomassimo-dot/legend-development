#!/usr/bin/env python3
"""ADV-457: partner copy of the pup cohort brief with its Current values box (build script; python3 -I).

Source (frozen, unedited): adv390_pup_cohort_brief_sci_20261203/COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md (version 1.5, Section 19)
Copy (new file, beside the source): COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL_PARTNER_COPY.md
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from partner_copy_lib_adv457 import R, build, main_write  # noqa: E402

BRAIN = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(BRAIN, "adv390_pup_cohort_brief_sci_20261203", "COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md")
OUT = SRC.replace(".md", "_PARTNER_COPY.md")
SHA = "941753e0916e36e7cba4bbc2693900d775f6da16a6f03177b0f597f21a4d12d0"

REPS = [
    R("s15-title-id", "ADV-397", "the open-source route and blind reading for line identity, event definitions and counts (Section 15), 2026-12-03",
      "(added 2026-12-03, ADV-397)", "(added 2026-12-03)", 1),
    R("s15-result-pointer", "ADV-397", "the programme's result note on the same route (route log, passages, blind-reader report; not travelling)",
      "kept by the programme with the ADV-397 result.", "kept by the programme with its result note.", 1),
    R("s16-title-id", "ADV-398", "the programme result that recomputed the reach limit and the design options (Section 16)",
      "(added 2026-12-03, ADV-398; version 1.2)", "(added 2026-12-03; version 1.2)", 1),
    R("s16-source-path", "ADV-398 (folder adv398_pup_design_options_sci_20261203/ and file RESULT_ADV398_SCI_20261203.md)",
      "the result note of ADV-398 (design options of the pup brief); the sheet DESIGN_OPTIONS_SHEET_PUP_BRIEF.md is kept by name",
      "Source: `adv398_pup_design_options_sci_20261203/RESULT_ADV398_SCI_20261203.md` and its sheet",
      "Source: the programme's result note of 2026-12-03 and its sheet", 1),
    R("s17-title-id", "ADV-422", "the programme result on optional comorbidity read-outs (Section 17)",
      "(added 2026-12-04, ADV-422; version 1.3)", "(added 2026-12-04; version 1.3)", 1),
    R("s17-source-path", "ADV-422 (folder adv422_comorbidity_endpoints_feasibility_sci_20261204/ and file RESULT_ADV422_SCI_20261204.md)",
      "the result note of ADV-422 (comorbidity endpoints feasibility)",
      "Source: `adv422_comorbidity_endpoints_feasibility_sci_20261204/RESULT_ADV422_SCI_20261204.md` (33 brief quotes",
      "Source: the programme's result note of 2026-12-04 (33 brief quotes", 1),
    R("s18-title-id", "ADV-429", "the programme result on the sterol line and the R2 amendment (Section 18)",
      "(added 2026-12-04, ADV-429; version 1.4)", "(added 2026-12-04; version 1.4)", 1),
    R("s18-source-path", "ADV-429 (folder adv429_sterol_reach_rival_sci_20261204/ and file RESULT_ADV429_SCI_20261204.md)",
      "the result note of ADV-429 (sterol reach and rival explanation), its section 5",
      "Source: `adv429_sterol_reach_rival_sci_20261204/RESULT_ADV429_SCI_20261204.md` section 5 (pattern table",
      "Source: the programme's result note of 2026-12-04, section 5 (pattern table", 1),
    R("s19-title-id", "ADV-443", "the programme result that settled the three open cells and appended the Current values box (Section 19)",
      "(added 2026-12-04, ADV-443; version 1.5)", "(added 2026-12-04; version 1.5)", 1),
]

if __name__ == "__main__":
    mapping = os.path.join(HERE, "..", "MAPPING_pup_brief_adv457.tsv")
    log = os.path.join(HERE, "..", "LOG_pup_brief_adv457.txt")
    rep = build("pup_brief", SRC, OUT, mapping, REPS, SHA)
    main_write(log, rep)
