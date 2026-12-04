#!/usr/bin/env python3
"""ADV-429: build the blind-reader inputs (result sections 0-9 + Limits; verbatim cited extracts). Usage: python3 -I build_blind_input_adv429.py WORKDIR_brainstorm_20261116"""
import os
import re
import sys

W = os.path.abspath(sys.argv[1])
D = os.path.join(W, "adv429_sterol_reach_rival_sci_20261204")
OUT = os.path.join(D, "delegate_blind")
os.makedirs(OUT, exist_ok=True)
R = open(os.path.join(D, "RESULT_ADV429_SCI_20261204.md")).read()
cut = R.index("## 10. Predictions scored")
lim = R.index("## Limits")
open(os.path.join(OUT, "INPUT_RESULT_AS_READ.md"), "w").write(R[:cut] + R[lim:])


def lines(path, spec):
    L = open(path).read().split("\n")
    out = []
    for a, b in spec:
        out += [f"[{os.path.basename(path)} lines {a}-{b}]"] + L[a - 1:b]
    return "\n".join(out)


M = os.path.join(W, "adv423_strategy_allele_matrix_sci_20261204", "MATRIX_STRATEGY_BY_ALLELE_CLASS_ADV423.md")
A352 = os.path.join(W, "adv352_dismech_mdt13_sci_20261130")
A160 = os.path.join(W, "adv160_lin2025_sterol_sci_20261121", "RESULT_ADV160_LIN2025_STEROL_SCI_20261121.md")
A161 = os.path.join(W, "adv161_sterol_specificity_sci_20261121", "RESULT_ADV161_STEROL_SPECIFICITY_SCI_20261121.md")
BR = os.path.join(W, "adv390_pup_cohort_brief_sci_20261203", "COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md")
DOS = os.path.join(W, "..", "..", "..", "fulltext_dossiers", "PMID21444760.md")
RES = os.path.join(D, "results")
parts = ["# Cited lines (verbatim extracts; the file and line range stand before each block)", ""]
parts += ["## [1] ADV-423 matrix: class definitions, L04 and L08 cards", lines(M, [(21, 23), (56, 56), (64, 64)]), ""]
parts += ["## [2] ADV-352 result: decision and recompute table", lines(os.path.join(A352, "RESULT_ADV352_SCI_20261130.md"), [(1, 34)]), ""]
parts += ["## [3] ADV-352 set_statistics.tsv (all rows)", open(os.path.join(A352, "results", "set_statistics.tsv")).read(), ""]
parts += ["## [4] ADV-160 answer first", lines(A160, [(5, 9)]), ""]
parts += ["## [5] ADV-161 answer first", lines(A161, [(5, 11)]), ""]
parts += ["## [6] pup brief: lines, arms, readouts", lines(BR, [(29, 37), (51, 60), (66, 66)]), lines(BR, [(70, 87), (121, 124), (126, 126)]), ""]
parts += ["## [7] fulltext dossier PMID21444760, item 4", lines(DOS, [(25, 25)]), ""]
parts += ["## [8] GEO GSE158681 design text (fetched 2026-12-04, public series page)", open(os.path.join(D, "geo_gse158681_design_text.txt")).read(), ""]
parts += ["## [9] P47T set statistics (computed in this window)", open(os.path.join(RES, "set_statistics_p47t.tsv")).read(), ""]
parts += ["## [10] P47T run facts", open(os.path.join(RES, "run_facts_p47t.tsv")).read(), ""]
parts += ["## [11] tier cells", open(os.path.join(D, "cells_tiers_adv429.tsv")).read(), ""]
parts += ["## [12] PubMed 18974271 abstract (retrieved 2026-12-04; PMC returned no full text)",
          "Targeted ablation of the WW domain-containing oxidoreductase tumor suppressor leads to impaired steroidogenesis. Endocrinology 2009;150(3):1530-5. DOI 10.1210/en.2008-1087. Abstract: ...Wwox-deficient mice display impaired steroidogenesis. Mutant homozygous mice are born with gonadal abnormalities, including failure of Leydig cell development in testis and reduced theca cell proliferation in ovary. Wwox-/- mice displayed impaired gene expression of key steroidogenesis enzymes. Affymetrix microarray gene analysis revealed differentially expressed related genes in steroidogenesis in knockout mice testis and ovary. (No cholesterol statement in the abstract.)", ""]
open(os.path.join(OUT, "INPUT_CITED_LINES.md"), "w").write("\n".join(parts))
print(len("\n".join(parts)))
