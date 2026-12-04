#!/usr/bin/env python3
"""ADV-446: assemble the blind reader's input folder (the map and the lines it cites, nothing else).

Usage: python3 -I build_blind_input.py BRAINSTORM_DIR
"""
import glob
import os
import shutil
import sys

B = sys.argv[1]
O = os.path.join(B, "adv446_lab_map_public_record_sci_20261204")
I = os.path.join(O, "delegate_blind", "input")
os.makedirs(I, exist_ok=True)
shutil.copy(os.path.join(O, "MAP_LABORATORY_LEADS_BY_BRIEF_ADV446_20261204.md"), os.path.join(I, "MAP.md"))
for n in ["pubmed_records_batch1_20261204.tsv", "pubmed_queries_batch2_20261204.tsv", "pubmed_queries_batch3_20261204.tsv",
          "pubmed_queries_batch4_20261204.tsv", "mgi_wwox_alleles_20261204.tsv", "imsr_gene_level_wwox_20261204.tsv"]:
    shutil.copy(os.path.join(O, "receipts", n), os.path.join(I, n))
shutil.copy(glob.glob(os.path.join(B, "adv434*", "PARTNER_INDEX_V3_1_20261204.md"))[0], os.path.join(I, "CITED_partner_index_v3_1.md"))
shutil.copy(glob.glob(os.path.join(B, "adv393*", "RESULT_ADV393_SCI_20261203.md"))[0], os.path.join(I, "CITED_ADV393_result.md"))
shutil.copy(glob.glob(os.path.join(B, "adv422*", "RESULT_ADV422_SCI_20261204.md"))[0], os.path.join(I, "CITED_ADV422_result.md"))


def lines(pattern, a, b):
    f = glob.glob(os.path.join(B, pattern))[0]
    t = open(f).read().split("\n")
    return "\n".join("%d: %s" % (i + 1, t[i]) for i in range(a - 1, b))


parts = ["# Cited brief lines (verbatim extracts; the number is the line of the source file)\n"]
for title, pat, a, b in [("ADD (RNA decay addendum) lines 96-98", "adv425*/ADDENDUM*.md", 96, 98),
                         ("PUP lines 171-175", "adv390*/COLLABORATOR*.md", 171, 175),
                         ("REP lines 205-212", "adv414*/COLLABORATOR*.md", 205, 212),
                         ("INT lines 190-200", "adv431*/COLLABORATOR*.md", 190, 200),
                         ("POST-ONSET addendum lines 78-90", "adv435*/ADDENDUM*.md", 78, 90)]:
    parts.append("## " + title + "\n" + lines(pat, a, b) + "\n")
open(os.path.join(I, "CITED_brief_lines.md"), "w").write("\n".join(parts))
print(sorted(os.listdir(I)))
