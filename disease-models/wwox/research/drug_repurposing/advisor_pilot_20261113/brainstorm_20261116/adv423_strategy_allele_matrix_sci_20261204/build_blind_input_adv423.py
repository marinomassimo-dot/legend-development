#!/usr/bin/env python3
"""Builds the two inputs of the blind reader: the matrix as read (sections 1 to 3 and 6) and verbatim extracts of the held files it cites.
Run from brainstorm_20261116/: python3 -I adv423_strategy_allele_matrix_sci_20261204/build_blind_input_adv423.py
"""
import os
import re

D = "adv423_strategy_allele_matrix_sci_20261204"
os.makedirs(f"{D}/delegate_blind", exist_ok=True)
m = open(f"{D}/MATRIX_STRATEGY_BY_ALLELE_CLASS_ADV423.md", encoding="utf-8").read()
start = m.index("## 1. Rule")
end = m.index("## 4. Counts")
tail_start = m.index("## 6. Absence sentences")
tail_end = m.index("## 7. Validation rule")
open(f"{D}/delegate_blind/INPUT_MATRIX_AS_READ.md", "w", encoding="utf-8").write(
    m[start:end] + "\n" + m[tail_start:tail_end])

EX = [
    ("adv372_allele_class_gate_table_sci_20261202/TABLE_CELLS_ADV372_GENERATED.md", 1, 114),
    ("adv412_gene_replacement_map_sci_20261204/MAP_GENE_REPLACEMENT_ADV412_SCI_20261204.md", 15, 20),
    ("adv412_gene_replacement_map_sci_20261204/MAP_GENE_REPLACEMENT_ADV412_SCI_20261204.md", 79, 86),
    ("adv412_gene_replacement_map_sci_20261204/MAP_GENE_REPLACEMENT_ADV412_SCI_20261204.md", 95, 106),
    ("adv416_nonsense_class_precedents_sci_20261204/RESULT_ADV416_SCI_20261204.md", 8, 13),
    ("adv416_nonsense_class_precedents_sci_20261204/RESULT_ADV416_SCI_20261204.md", 30, 40),
    ("adv416_nonsense_class_precedents_sci_20261204/RESULT_ADV416_SCI_20261204.md", 62, 75),
    ("adv364_gsk3b_normalisation_sci_20261202/RESULT_ADV364_SCI_20261202.md", 22, 27),
    ("adv358_q230p_proteostasis_sci_20261201/RESULT_ADV358_SCI_20261201.md", 21, 30),
    ("adv405_perampanel_myelin_stage1_brief_sci_20261203/COLLABORATOR_BRIEF_PERAMPANEL_MYELIN_STAGE1.md", 179, 189),
    ("adv408_slice_burst_reference_class_sci_20261203/RESULT_ADV408_SCI_20261203.md", 26, 34),
    ("adv394_open_archive_splicing_prior_sci_20261203/RESULT_ADV394_SCI_20261203.md", 8, 10),
    ("adv415_class_counts_sci_20261204/AGGREGATE_COUNTS_ADV415.md", 20, 32),
]
out = ["# Cited lines (verbatim extracts of held files; each block names its file and line range; lines cut at 1800 characters)\n"]
for f, a, b in EX:
    lines = open(f, encoding="utf-8").read().split("\n")
    out.append(f"\n## FILE {f} lines {a}-{b}\n")
    for i in range(a - 1, min(b, len(lines))):
        out.append(f"L{i+1}: {lines[i][:1800]}")
open(f"{D}/delegate_blind/INPUT_CITED_LINES.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("done")
