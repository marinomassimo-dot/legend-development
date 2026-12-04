#!/usr/bin/env python3
"""ADV-418 (from ADV-406): build the cited-lines file for the blind reader. Usage:
python3 -I extract_cited_lines.py <brainstorm_dir> <out_file> <doc1> [<doc2> ...]
Parses KEY:n, KEY:n-m and comma lists in the given documents and prints the cited lines verbatim."""
import re
import sys
from pathlib import Path

base = Path(sys.argv[1])
FILES = {
    "RNA": "adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md",
    "SLC": "adv373_slice_panel_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md",
    "ADD": "adv382_perampanel_ampa_arm_sci_20261203/ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md",
    "PUP": "adv390_pup_cohort_brief_sci_20261203/COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md",
    "MYE": "adv405_perampanel_myelin_stage1_brief_sci_20261203/COLLABORATOR_BRIEF_PERAMPANEL_MYELIN_STAGE1.md",
    "S398": "adv398_pup_design_options_sci_20261203/DESIGN_OPTIONS_SHEET_PUP_BRIEF.md",
    "S403": "adv403_slice_rate_ratio_budget_pilot_sci_20261203/DESIGN_OPTIONS_SHEET_SLICE_BRIEF.md",
    "R393": "adv393_class_deletion_feasibility_sci_20261203/RESULT_ADV393_SCI_20261203.md",
    "R405": "adv405_perampanel_myelin_stage1_brief_sci_20261203/RESULT_ADV405_SCI_20261203.md",
    "REP": "adv414_replacement_time_course_brief_sci_20261204/COLLABORATOR_BRIEF_REPLACEMENT_EXPRESSION_TIME_COURSE.md",
}
pat = re.compile(r"\b(RNA|SLC|ADD|PUP|MYE|S398|S403|R393|R405|REP):(\d+(?:-\d+)?(?:\s*,\s*\d+(?:-\d+)?)*)")
wanted = {k: set() for k in FILES}
for doc in sys.argv[3:]:
    text = Path(doc).read_text()
    for key, spec in pat.findall(text):
        for tok in re.split(r"\s*,\s*", spec):
            if "-" in tok:
                a, b = tok.split("-")
                wanted[key].update(range(int(a), int(b) + 1))
            else:
                wanted[key].add(int(tok))
out = []
for key, nums in wanted.items():
    if not nums:
        continue
    lines = (base / FILES[key]).read_text().splitlines()
    out.append(f"## {key}")
    for n in sorted(nums):
        if 1 <= n <= len(lines):
            out.append(f"{key}:{n}\t{lines[n - 1]}")
        else:
            out.append(f"{key}:{n}\t[LINE OUT OF RANGE, file has {len(lines)} lines]")
    out.append("")
Path(sys.argv[2]).write_text("\n".join(out))
print({k: len(v) for k, v in wanted.items()})
