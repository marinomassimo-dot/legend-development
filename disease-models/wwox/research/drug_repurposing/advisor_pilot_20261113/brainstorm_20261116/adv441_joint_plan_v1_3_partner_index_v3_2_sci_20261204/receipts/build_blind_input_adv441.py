#!/usr/bin/env python3
"""Build the blind reader's input: the v3.2 index (as is) and the lines it cites, verbatim, from the briefs.

Usage: python3 -I build_blind_input_adv441.py
Writes delegate_blind/INPUT_INDEX_V3_2.md and delegate_blind/INPUT_CITED_LINES.md (next to this folder).
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
BASE = os.path.dirname(OUT)
SRC = {
    "RNA": "adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md",
    "INT": "adv431_dominant_negative_brief_sci_20261204/COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md",
    "MYE": "adv405_perampanel_myelin_stage1_brief_sci_20261203/COLLABORATOR_BRIEF_PERAMPANEL_MYELIN_STAGE1.md",
    "S403": "adv403_slice_rate_ratio_budget_pilot_sci_20261203/DESIGN_OPTIONS_SHEET_SLICE_BRIEF.md",
    "ADD": "adv382_perampanel_ampa_arm_sci_20261203/ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md",
    "REP": "adv414_replacement_time_course_brief_sci_20261204/COLLABORATOR_BRIEF_REPLACEMENT_EXPRESSION_TIME_COURSE.md",
    "A1": "adv435_post_onset_arm_route_addendum_sci_20261204/ADDENDUM_A1_TO_REPLACEMENT_EXPRESSION_TIME_COURSE_BRIEF_POST_ONSET_ARM_AND_ROUTE.md",
    "PUP": "adv390_pup_cohort_brief_sci_20261203/COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md",
}
CITES = {
    "RNA": [318, 325],
    "INT": [59, (75, 79), 122, (139, 149), 194],
    "MYE": [54, 60, 87],
    "S403": [22, (29, 32)],
    "ADD": [55],
    "REP": [(78, 81), 84, (92, 103), (160, 161), 165, (240, 241)],
    "A1": [15, 17, (25, 31), (82, 85), (134, 143)],
    "PUP": [56, 60, 62, 78, 97, 105, (116, 117)],
}
os.makedirs(os.path.join(OUT, "delegate_blind"), exist_ok=True)
shutil.copy(os.path.join(OUT, "PARTNER_INDEX_V3_2_20261204.md"), os.path.join(OUT, "delegate_blind", "INPUT_INDEX_V3_2.md"))
out = ["# Lines cited by the index (verbatim; `KEY:n` = line n of the named brief)\n"]
for key, items in CITES.items():
    lines = open(os.path.join(BASE, SRC[key]), encoding="utf-8").read().split("\n")
    for it in items:
        a, b = (it, it) if isinstance(it, int) else it
        for n in range(a, b + 1):
            t = lines[n - 1].strip()
            if t:
                out.append(f"**{key}:{n}** {t[:3000]}\n")
open(os.path.join(OUT, "delegate_blind", "INPUT_CITED_LINES.md"), "w", encoding="utf-8").write("\n".join(out))
print(len(out) - 1, "lines")
