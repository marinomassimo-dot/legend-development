#!/usr/bin/env python3
"""Build addendum A1 version 1.2 from version 1.1 by asserted replacements (ADV-461).

usage: python3 -I build_a1_v1_2.py <A1_v1_1.md> <out_dir>
Source is checked by sha-256 (refuses a changed v1.1). Each replacement is (id, old, new, expected_count); the build stops at the first
replacement whose count differs. Writes into <out_dir>: the v1.2 text, BUILD_RECEIPT_A1_V1_2.json, CHANGED_LINES_A1_V1_2.md,
DIFF_A1_V1_1_VS_V1_2.txt.
Ids: W2 the ADV host's rule (X6 needs every reached row EQUIVALENT, else X9); W1, W3 ... W9, W11 the wording points of the ADV-455
second read (W10 is "none"); RP the re-pointing to brief version 1.3 (RPa bin factor, RPb V1 split (a)/(b), RPc table and row counts,
RPd condition names, RPe title, sha and outcomes); H the version label and pointer paragraph."""
import difflib
import hashlib
import json
import os
import sys

SRC_SHA = "a393c389bc3167042847a1357eedcefa6104f7b6ba80c76aac021de59c640a53"
BS = "\\"  # the text writes R\* for R*
R = []


def rep(i, old, new, n=1):
    R.append((i, old, new, n))


# ---- H: version label and pointer paragraph ----------------------------------------------------------------------
rep("H1", "(exons 6 to 8; exon 7) (version 1.1, 2026-12-04)", "(exons 6 to 8; exon 7) (version 1.2, 2026-12-04)")
rep("RPe1", "lower the amount, solubility or function of an added wild-type WWOX copy",
    "lower the amount, the solubility or the partner engagement of an added wild-type WWOX copy")
rep("RPe2", "version 1.1 of 2026-12-04 (sha256 `995515de6e0a2a007f3668fc1d4dd7e9f5db65274242aeae4dd9a08e8ce1a76a`; called",
    "version 1.3 of 2026-12-04 (sha256 `db6b1ea7f67d08a557a5c4280076b891987ebc008d6230c9a4ea9de2656620da`; called")
rep("H2",
    "This text is version 1.1 of the addendum; draft 1 of the same date is kept unchanged beside it and the changed lines are listed "
    "separately. The brief has since been repaired twice on the same date (versions 1.2 and 1.3). This addendum was written against 1.1; "
    "its clause on V3b (Sections A1, A3, A7, A8, A9 and A11) is that of version 1.3, and every other cross-reference to the brief (the "
    "labels and numbering of its validity conditions) is still that of 1.1 and is to be re-pointed when the addendum is offered with a "
    "later version. It re-uses only items that the repair was not expected to move (species, ratios, margin, labels, controls, the "
    "qualification).",
    "This text is version 1.2 of the addendum; draft 1 and version 1.1 of the same date are kept unchanged beside it and the changed "
    "lines are listed separately. The brief was repaired twice on the same date (versions 1.2 and 1.3); this version is written to be "
    "offered with version 1.3, and its cross-references to the brief (the labels and numbering of the validity conditions, the bin "
    "factor, the row counts of the tables, the names of the conditions) are those of 1.3. It re-uses only items that the repair did "
    "not move (species, ratios, margin, labels, controls, the qualification).")

# ---- W4, W5: words with two meanings ---------------------------------------------------------------------------------
rep("W4W5",
    "Where the two texts differ about the arm, this addendum governs the arm only; where they differ about anything else, the brief governs.",
    "Where the two texts differ about the arm, this addendum governs the arm only; where they differ about anything else, the brief governs. "
    "**Words that mean two things in this text.** \"A1\" is this addendum, its Section A1 and, in Section A2, rows A1, A2, A5 and A6 of an "
    "antibody census; " + "\"R" + BS + "*\" here is the highest ratio below the first ratio that is not EQUIVALENT for one statement (Section A1), "
    "whereas the brief's \"CR\" is one ratio per allele and readout domain at which every statement and Q4 are EQUIVALENT; \"R\" is the "
    "reference arm; V0 and V0-swap are conditions, not validity conditions; \"GO\" and \"NO-GO\" are, in the brief, dated lines of the "
    "programme (\"GO gate\" is the brief's term) and are used here in that sense in Section A8, while the rows \"GO action\" and \"NO-GO "
    "consequence\" of Section A11 are the labels of the validation rule for the choice to carry the arm or not; \"C\" is competition "
    "(Section A3, X8) and also the code \"C (conditional)\" of the programme's matrix in Section A8; \"N\" is the null floor and also the "
    "origin tag [N], an inference of this addendum; the codes D23, D24, L13 and PQ6 of Section A10 are codes of the partner index page, "
    "not conditions of this measurement (D1, D2, L1 and L2 of this text "
    "are controls).")

# ---- RPb, W9: validity conditions V1 ----------------------------------------------------------------------------------
rep("RPb1", "*Validity conditions*: V1 qualification passed; V2",
    "*Validity conditions*: V1 qualification passed ((a) Tier 1, which includes the variant tag swap; (b) Tier 2 for the readout "
    "domain, here WW1 partner engagement; brief section 6); V2")
rep("RPa", "within a factor of 1.5 of it, and a well outside every bin is reported, re-run and never binned (brief v1.1 section 2; a "
    "factor of 1.5 makes the 1:2 and 1:1 bins overlap, a defect that the repair under way is expected to remove, so this addendum takes "
    "whatever factor the brief then states).",
    "within a factor of 1.4 of it (brief version 1.3, section 2: the four bins 0.089 to 0.175, 0.357 to 0.700, 0.714 to 1.400 and 2.143 "
    "to 4.200 do not overlap), and a well outside every bin is reported, re-run and never binned.")
rep("RPe3", "O7 interference-detection not demonstrated; O9",
    "O7 the GO gate not met, so that interference detection is not demonstrated; O9")

# ---- W7: A2 Bednarek row ---------------------------------------------------------------------------------------------
rep("W7",
    "**localisation only**; amount, solubility and co-expression with wild type are not stated in the abstract |",
    "**localisation only**; amount, solubility and co-expression with wild type are not stated in the abstract; the abstract names "
    "transcripts with deletions of exons 5-8 or of exons 6-8 together and does not separate the in-frame exons 6 to 8 product from the "
    "out-of-frame exons 5 to 8 product, so the localisation cannot be attributed to the in-frame product alone [N] |")

# ---- W3: A4 AV1 / AV2 ---------------------------------------------------------------------------------------------------
rep("W3", "A failed AV1 or AV2 makes the statements it governs UNRESOLVED.",
    "A failed AV1 or AV2 makes the statements it governs UNRESOLVED; in the order of Section A7 that is X0 for the product it governs "
    "(AV2 is checked for each product on its own).")

# ---- W2 (label), RPb: A5 --------------------------------------------------------------------------------------------------
rep("W2label",
    "no biological justification of 0.80 for a product's abundance is held).",
    "no biological justification of 0.80 for a product's abundance is held). The label is one-sided, like EQUIVALENT: it says that the "
    "product is not below wild type by M, and a product above wild type carries it too; it does not say that the product equals wild type.")
rep("RPb2", "(the brief's rule V1 for the variant tag swap)", "(the brief's rule V1(a) for the variant tag swap)")
rep("W11",
    "are reported as *not reached* and never placed in a bin; for such a product",
    "are reported as *not reached* and never placed in a bin (whether the laboratory may raise the variant input of a LOW product to try "
    "to reach them is the laboratory's choice, which this addendum neither requires nor forbids; the brief's dosing scheme varies the "
    "variant input and reads the ratio in the lysate, and the realised ratio is reported in every case); for such a product")
rep("RPc1", "(the brief counts 20 per allele with a second Q3 domain that cannot be qualified)",
    "(the brief, version 1.3, counts 20 per allele with a second Q3 domain that cannot be qualified; with its Q4 rows, 35 per allele "
    "with two Q3 domains and 28 with one)")

# ---- RPd, W1: A6 ---------------------------------------------------------------------------------------------------------------
rep("RPd1", "the candidate interference controls P, the pellet-sensitivity control PC",
    "the candidate interference controls IC, the pellet-sensitivity control PC")
rep("RPd2", "D1 and D2; P; PC; N and R at the second harvest", "D1 and D2; IC; PC; N and R at the second harvest")
rep("W1a", "A product that is ABSENT or whose V2 fails ends there", "A product that is NOT DETECTED or whose V2 fails ends there")
rep("W1b", "A product that is ABSENT costs only Step A.", "A product that is NOT DETECTED costs only Step A.")
rep("RPc2", "reproduces ten printed cells of the brief's Tables 2 and 2b and runs",
    "reproduces ten printed cells of the brief's Tables 2 and 2b (version 1.1; Table 3 in version 1.3, whose 28- and 35-row columns were "
    "recomputed by quadrature for this version and agree with the brief's printed values) and runs")
rep("RPc3", "the brief's v1.1 counts after qualification are 138 at k = 3 and 230 at k = 5)",
    "the brief's counts after qualification, versions 1.1 to 1.3, are 138 at k = 3 and 230 at k = 5)")
rep("RPc4", "same convention as the brief's Table 2b):", "same convention as the brief's Table 3 of version 1.3, called Table 2b in version 1.1):")
rep("RPc5", "| 28 rows (arm + shared Q4) | 20 rows (brief, per allele, two Q3 domains) |",
    "| 28 rows (arm + shared Q4; the brief's allele with one Q3 domain has the same 28 rows) | 35 rows (brief, per allele with two Q3 domains and Q4) |")
rep("RPc6", "| 0.08 | 4 (0.88) | 5 | 4 |", "| 0.08 | 4 (0.88) | 5 | 5 |")
rep("RPc7", "| 0.10 | 5 (0.86) | 6 | 5 |", "| 0.10 | 5 (0.86) | 6 | 6 |")
rep("RPc8",
    "(the brief's 20 rows include a second Q3 domain that cannot be qualified); if the 12 shared Q4 rows are counted with it (28 rows), "
    "it needs one more run than the brief's column at spreads of 0.08 and 0.10 (at 0.12 both columns need 7);",
    "(the brief's allele has 35 rows with two Q3 domains, Table 3 of version 1.3, one of which cannot be qualified); if the 12 shared Q4 "
    "rows are counted with it (28 rows), it needs the same number of runs as the brief's allele with one Q3 domain (the same 28 rows) and "
    "as the brief's 35-row column, at every spread of the table;")

# ---- W2, W1, V1(a): A7 ------------------------------------------------------------------------------------------------------
rep("RPb3",
    "1. **Validity of the product read**: V1, V5, V6, AV1, AV2 and the tag-swap rule of Section A5. Any failure → **X0** (no reading).",
    "1. **Validity of the product read**: V1(a) (which includes the variant tag swap, Section A5), V5, V6, AV1 and AV2. Any failure → "
    "**X0** (no reading) for the product it governs.")
rep("W2step4", "Otherwise, product PELLETED and Q4 EQUIVALENT → **X6**;",
    "Otherwise, product PELLETED, every row EQUIVALENT at the ratios reached and Q4 EQUIVALENT → **X6**;")
rep("W2step5",
    "a PELLETED product with nothing confirmed and Q4 not EQUIVALENT) → **X9**",
    "a PELLETED product with nothing confirmed and a row NOT SHOWN, an unrepeated SIGNAL or Q4 not EQUIVALENT) → **X9**")
rep("W2row",
    "| **X6** product PELLETED, no ADVERSE CONFIRMED, Q4 EQUIVALENT, V3a passed",
    "| **X6** product PELLETED, no ADVERSE CONFIRMED, every row EQUIVALENT at the ratios reached, Q4 EQUIVALENT, V3a passed")
rep("W8",
    "Fixed expectation of the programme before reading any data (a prior, not evidence): reading F more likely than S or I for both "
    "products; I the least likely; the data may say otherwise.",
    "Fixed expectation of the programme before reading any data (a prior, not evidence, and with no held measurement behind it): reading "
    "F more likely than S or I for both products; I the least likely; the data may say otherwise. Stated basis [N]: both products lose a "
    "large internal region of the SDR domain, including catalytic-region residues (Section A3), and a large internal deletion of a "
    "folded domain is generally expected to be poorly tolerated; no basis is held for the order of S against I, and no rule of this "
    "addendum uses the prior. Against it: transcripts lacking exons 5-8 or 6-8 (not exon 7 alone) were reported to encode proteins with "
    "abnormal nuclear localisation in transfected cells (PMID 11719429, abstract; the two deletions are not separated; amount not stated).")

# ---- W2 (A8), W6, RPb: A8, A9, A11 ----------------------------------------------------------------------------------------------
rep("W2A8",
    "the added copy not shown affected to R" + BS + "* (V3a passed, V3b passed on the per-molecule Tier-2 signal, Q4 EQUIVALENT); monitor: pellet share",
    "the added copy not shown affected to R" + BS + "* (every row EQUIVALENT at the ratios reached, V3a passed, V3b passed on the per-molecule "
    "Tier-2 signal, Q4 EQUIVALENT); monitor: pellet share")
rep("W6",
    "whether that line makes a deleted protein is not stated in the abstract and its WWOX status is a complex rearrangement.",
    "whether that line makes a deleted protein is not stated in the abstract and its WWOX status is a complex rearrangement: the abstract "
    "describes a complex set of other heterozygous deletions (some overlapping to give homozygous deletions of 25 and 50 kb) and a third "
    "copy of the distal region in an unbalanced translocation, and does not say whether any allele makes full-length protein, so a band "
    "read with an N-terminal reagent in this line cannot be attributed to the exons 6 to 8 allele without size resolution [N].")
rep("RPb4", "(the brief's, when no readout can be qualified on the per-molecule Tier-2 signal; no Q3 row)",
    "(the brief's, when no readout domain passes V1(b), the Tier 2 part of the qualification, so that no readout can be qualified on the "
    "per-molecule Tier-2 signal; no Q3 row)")
rep("RPb6", "qualification of the brief passed for the product read (V1),", "qualification of the brief passed for the product read (V1(a)),")
rep("RPb7W1", "V1, V3a, AV1 or AV2 fail, or a product is UNSETTLED:",
    "V1(a), V3a, AV1 or AV2 fail, or the outcome is X9 (not settled):")


def main():
    src, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    raw = open(src, encoding="utf-8").read()
    got = hashlib.sha256(raw.encode()).hexdigest()
    if got != SRC_SHA:
        print("STOP: source sha-256", got, "!=", SRC_SHA)
        sys.exit(2)
    text = raw
    receipt = {"input": os.path.basename(src), "input_sha256": got, "replacements": []}
    for i, old, new, n in R:
        found = text.count(old)
        receipt["replacements"].append({"id": i, "expected": n, "found_before_applying": found})
        if found != n:
            print(f"STOP: replacement {i}: expected {n}, found {found}")
            sys.exit(2)
        if old != new:
            text = text.replace(old, new)
    name = "ADDENDUM_A1_V1_2_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md"
    out = os.path.join(outdir, name)
    open(out, "w", encoding="utf-8").write(text)
    receipt["output"] = name
    receipt["output_sha256"] = hashlib.sha256(text.encode()).hexdigest()
    receipt["n_replacements"] = len(R)
    json.dump(receipt, open(os.path.join(outdir, "BUILD_RECEIPT_A1_V1_2.json"), "w"), indent=1)
    a, b = raw.split("\n"), text.split("\n")
    open(os.path.join(outdir, "DIFF_A1_V1_1_VS_V1_2.txt"), "w").write(
        "\n".join(difflib.unified_diff(a, b, "A1_v1_1", "A1_v1_2", lineterm="", n=0)) + "\n")
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    lines = ["# Changed lines, A1 version 1.1 to A1 version 1.2", "",
             "Generated by `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv461_a1_v1_2_and_partner_copy_sci_20261204/scripts/build_a1_v1_2.py` of this folder; line numbers are 1-based. Ids: W2 (the ADV host's X6 rule; also "
             "W2label, the wording point W2 of the ADV-455 read on the label AT WILD-TYPE LEVEL: ids W2label and W2step4, W2step5, W2row, "
             "W2A8 are the rule), W1, W3 to W9, W11 wording points of the ADV-455 second read, RPa to RPe the re-pointing to brief "
             "version 1.3, H1 and H2 the version label and pointer paragraph.", "",
             "| v1.1 lines | v1.2 lines | kind | replacement ids found in the new lines |", "|---|---|---|---|"]
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        newblock = "\n".join(b[j1:j2])
        ids = [i for i, old, new, n in R if old != new and new in newblock]
        lines.append(f"| {i1 + 1}-{i2} | {j1 + 1}-{j2} | {tag} | {', '.join(ids)} |")
    open(os.path.join(outdir, "CHANGED_LINES_A1_V1_2.md"), "w").write("\n".join(lines) + "\n")
    print("OK", len(R), "replacements; output sha256", receipt["output_sha256"])


main()
