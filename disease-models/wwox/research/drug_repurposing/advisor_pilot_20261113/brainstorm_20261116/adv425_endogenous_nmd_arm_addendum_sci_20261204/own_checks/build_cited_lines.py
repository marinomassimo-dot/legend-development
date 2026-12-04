#!/usr/bin/env python3
"""ADV-425: build the verbatim cited-lines file for the blind reader.
Usage: python3 -I build_cited_lines.py <worktree_root> <out_file>
Each entry is copied line for line from the named file and line numbers; nothing is paraphrased.
"""
import os
import sys

DR = "disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116"
BRIEF = f"{DR}/adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md"
CITED421 = f"{DR}/adv421_after_rank1_decision_map_sci_20261204/CITED_LINES_ADV421.md"
OWN = f"{DR}/adv425_endogenous_nmd_arm_addendum_sci_20261204/own_checks"
SPLICE = "disease-models/wwox/analysis/splice_allele_rna_evidence_20260922.md"
CENSUS = "disease-models/wwox/analysis/wwox_nmd_assay_census_20260922.md"

ENTRIES = [
    ("BR-SEC2 (brief section 2: pair A and the endogenous products)", BRIEF, [(32, 32), (34, 36), (40, 43), (49, 49), (52, 52)]),
    ("BR-SEC4 (brief section 4: options 1, 3, 5 and the Minimum sentence)", BRIEF, [(76, 76), (78, 78), (80, 80), (82, 82)]),
    ("BR-SEC5 (brief section 5: positive control at the exon 5 donor; NMD positive control)", BRIEF, [(91, 91), (97, 97)]),
    ("BR-SEC6 (brief section 6: host, edited line, patient-derived lines)", BRIEF, [(101, 101), (104, 105)]),
    ("BR-SEC8 (brief section 8: NMD row; how to read a frameshift product)", BRIEF, [(116, 116), (125, 125)]),
    ("BR-SEC14 (brief 14.1 terms, floor L, calls; 14.2 hosts; 14.3 item 2)", BRIEF, [(252, 252), (256, 258), (260, 265), (269, 269), (273, 273), (281, 281)]),
    ("BR-SEC15 (brief 15.1 items 2, 3, 4, 5, 12, 13)", BRIEF, [(295, 298), (305, 306)]),
    ("BR-SEC10 (brief section 10: what to send back)", BRIEF, [(133, 133)]),
    ("M401-S (decision map, S row, as quoted in the ADV-421 cited-lines file)", CITED421, [(8, 8)]),
    ("R416 (as quoted in the ADV-421 cited-lines file: rows 15, 16, 17 and section 6)", CITED421, [(27, 27), (31, 31)]),
    ("T370 (PMID 25403906 as quoted in the ADV-421 cited-lines file)", CITED421, [(34, 34)]),
    ("H-RNA-NOTE (programme note on PMID 30362252: the paper's own words and the note's advice)", SPLICE, [(58, 62), (271, 271)]),
    ("CENSUS-S6 (NMD-assay census section 6: readout logic and controls; the arms row is not carried because it prints doses)", CENSUS, [(420, 422)]),
    ("ENSEMBL-CHECK (own check output, Ensembl release 116, 2026-12-04)", f"{OWN}/isoform_exon_overlap.output.txt", None),
    ("REFSEQ-CHECK (own check output, NCBI nucleotide, 2026-12-04)", f"{OWN}/pair_a_sites_in_refseq.output.txt", None),
]


def main(root, out):
    parts = ["# Lines cited by the addendum (verbatim copies; keys are the names used in the addendum's text only by description)\n",
             "Each block is copied unchanged from the file and line numbers named in its heading. The reader has these lines and the addendum only.\n"]
    for title, path, ranges in ENTRIES:
        lines = open(os.path.join(root, path), encoding="utf-8").read().split("\n")
        parts.append(f"\n## {title}\nSource: `{path}`\n")
        if ranges is None:
            parts.append("```\n" + "\n".join(lines).rstrip("\n") + "\n```\n")
            continue
        for a, b in ranges:
            for n in range(a, b + 1):
                parts.append(f"[line {n}] {lines[n - 1]}\n")
    open(out, "w", encoding="utf-8").write("\n".join(parts))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
