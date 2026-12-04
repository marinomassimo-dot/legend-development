#!/usr/bin/env python3
"""Build addendum A1 version 1.1 from draft 1 by asserted replacements.

usage: python3 -I build_a1_v1_1.py <A1_draft1.md> <out_dir>
Writes into <out_dir>:
  ADDENDUM_A1_V1_1_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md
  BUILD_RECEIPT_A1_V1_1.json   (sha256 of input and output, every replacement with its expected and found count)
  CHANGED_LINES_A1_V1_1.md     (changed lines list: old line -> new line, replacement ids per changed line)
  DIFF_A1_DRAFT1_VS_V1_1.txt   (unified diff of the two files)
Each replacement is (id, old, new, expected_count). The build stops at the first replacement whose count differs.
Ids: R1..R10 are the ten repairs, C4a..C4h the clause on V3b (the eight places), E1 the one edit forced by the acceptance
test (X6 needs Q4 EQUIVALENT), H1/H2 the version label and the pointer to the brief's version."""
import difflib
import hashlib
import json
import os
import sys

BS = "\\"  # a backslash: the text writes R\* for R*

R = []


def rep(i, old, new, n=1):
    R.append((i, old, new, n))


# ---- header and pointer -------------------------------------------------------------------------------------------
rep("H1", "(exons 6 to 8; exon 7) (draft 1, 2026-12-04)", "(exons 6 to 8; exon 7) (version 1.1, 2026-12-04)")
rep("H2",
    "A repaired version of the brief (1.2) is being prepared by someone else; this addendum is written against 1.1 and re-uses only "
    "items that the repair is not expected to move (species, ratios, margin, labels, controls, the qualification).",
    "This text is version 1.1 of the addendum; draft 1 of the same date is kept unchanged beside it and the changed lines are listed "
    "separately. The brief has since been repaired twice on the same date (versions 1.2 and 1.3). This addendum was written against 1.1; "
    "its clause on V3b (Sections A1, A3, A7, A8, A9 and A11) is that of version 1.3, and every other cross-reference to the brief (the "
    "labels and numbering of its validity conditions) is still that of 1.1 and is to be re-pointed when the addendum is offered with a "
    "later version. It re-uses only items that the repair was not expected to move (species, ratios, margin, labels, controls, the "
    "qualification).")

# ---- R5 + C4a: terms, V3a and V3b ---------------------------------------------------------------------------------
rep("R5",
    "V3a the reduction series shows the readout can see a loss of size M; V3b ",
    "V3a the reduction series shows the readout can see a loss of size M (L1 reads below R and L2 below L1 on the un-normalised "
    "Tier-2 signal) and the pellet-sensitivity control PC raises pellet share by at least 0.10 on Q2 (both parts, as in the brief); V3b ")
rep("C4a",
    "**a candidate interference control reads ADVERSE on that readout (required for any statement",
    "**a candidate interference control reads ADVERSE on that readout; for every statement or line of this addendum that rests on V3b "
    "the reading must be on the per-molecule Tier-2 signal, the quantity Q3 tests (WW1 partner engagement per total tag A), and not "
    "on Tier 1 alone and not on the un-normalised Tier-2 signal, which moves with the amount; a reading on Tier 1 alone is reported as "
    "a Tier-1 finding and does not count (required for any statement")

# ---- R7: A3 pelleted ---------------------------------------------------------------------------------------------
rep("R7a",
    "only the added copy's own rows (Q1a, Q1b, Q2, Q3) tell which.",
    "only the added copy's own rows (Q1a, Q1b, Q2, Q3) tell which. **Pelleted is also not yet aggregated**: a product held in the "
    "pellet of a mild lysis and spin may be nuclear or chromatin-associated rather than aggregated (the one held observation of a "
    "product of this kind is a nuclear localisation, PMID 11719429, abstract), so where the product sits is read (fractionation by "
    "compartment, or a lysis that releases nuclei) before X6 is read as an aggregate.")

# ---- C4b: A3 reading S and reading I --------------------------------------------------------------------------------
rep("C4b",
    "D and U also EQUIVALENT; V3a and V3b passed |",
    "D and U also EQUIVALENT; V3a passed and V3b passed on the per-molecule Tier-2 signal |")
rep("C4b2",
    "EQUIVALENT everywhere with V3a and V3b passed, or the same fall with D or U",
    "EQUIVALENT everywhere with V3a passed and V3b passed on the per-molecule Tier-2 signal, or the same fall with D or U")

# ---- R10: A4 junction -----------------------------------------------------------------------------------------------
rep("R10",
    "the allele table's notation p.Pro203_Arg264del is the conventional way of writing the result, and which residue stands at the "
    "junction is read from the sequence.",
    "in the held record of the reference transcript that codon is GTA (valine), synonymous with the wild-type codon 202 (GTG), so the "
    "product equals p.Pro203_Arg264del exactly (c.606_791del and c.607_792del are different cDNA that give the same protein); the "
    "laboratory still reads the junction from its own sequence (AV2).")

# ---- R7 + R6: A5 ------------------------------------------------------------------------------------------------------
rep("R7b",
    "otherwise NOT SHOWN. (0.10 is the brief's convention, UNCONFIRMED.)",
    "otherwise NOT SHOWN. (0.10 is the brief's convention, UNCONFIRMED.) PELLETED does not say aggregated: the product may be "
    "nuclear or chromatin-associated (Section A3), and where it sits is reported beside the label.")
rep("R6",
    "the brief's additive expectation applies and both readings are reported.",
    "the brief's additive expectation applies and both readings are reported; wherever X2, X3 or X6 or a line of Section A8 asks for "
    "Q3 EQUIVALENT or a no-effect reading of Q3, it is read on the additive expectation whenever V0 reads above N on the Q3 readout "
    "(expected for these WW1-keeping products).")

# ---- R3: A6 -------------------------------------------------------------------------------------------------------------
rep("R3",
    "it needs one more run than the brief's column at spreads of 0.08, 0.10 and 0.12;",
    "it needs one more run than the brief's column at spreads of 0.08 and 0.10 (at 0.12 both columns need 7);")

# ---- A7 order of evaluation: R1, C4c, E1, R2, step 5, C4d --------------------------------------------------------------
rep("R1a",
    "if D or U is ADVERSE on the same statement, or Q4 is NOT SHOWN",
    "if D or U is ADVERSE on any statement, or Q4 is NOT SHOWN")
rep("C4c",
    "If V3a or V3b is not passed → **X7**.",
    "If V3a is not passed, or V3b is not passed on the per-molecule Tier-2 signal (a depressor shown on Tier 1 alone, or on the "
    "un-normalised Tier-2 signal, does not count; in a Tier-1-only configuration, Section A9, there is no per-molecule signal and V3b "
    "cannot be passed) → **X7**.")
rep("E1a",
    "Otherwise, product PELLETED → **X6**;",
    "Otherwise, product PELLETED and Q4 EQUIVALENT → **X6**;")
rep("R2a",
    "product LOW with every row EQUIVALENT at the ratios reached and Q4 EQUIVALENT → **X2**.",
    "product LOW with at least one ratio reached, every row EQUIVALENT at the ratios reached and Q4 EQUIVALENT → **X2** (a LOW "
    "product that reaches no ratio gives **X9**).")
rep("E1b",
    "(rows NOT SHOWN, a SIGNAL not yet repeated, amount label NOT SHOWN)",
    "(rows NOT SHOWN, a SIGNAL not yet repeated, amount label NOT SHOWN, a LOW product that reaches no ratio, a PELLETED product "
    "with nothing confirmed and Q4 not EQUIVALENT)")
rep("C4d",
    "is available unless V3a and V3b are both passed for the readout it rests on** (X2, X3 and, for its \"excluded\" wording, X6 "
    "require them; X7 is the outcome when they are not).",
    "is available unless V3a is passed, V3b is passed on the per-molecule Tier-2 signal (the quantity Q3 tests; never Tier 1 alone) "
    "and Q4 is EQUIVALENT** (X2, X3 and X6 require them; X7 is the outcome when V3a or V3b is not passed, X9 when only Q4 is not "
    "EQUIVALENT). \"The readout it rests on\" is not read per group of rows: a no-effect line covers all four statements, so it needs "
    "the per-molecule reading.")

# ---- A7 outcome table -----------------------------------------------------------------------------------------------------
rep("C4e-R2b",
    "**X2** LOW; all rows EQUIVALENT at the ratios reached; Q4 EQUIVALENT; V3a and V3b passed",
    "**X2** LOW; at least one ratio reached and all rows EQUIVALENT at the ratios reached; Q4 EQUIVALENT; V3a passed and V3b "
    "passed on the per-molecule Tier-2 signal")
rep("C4e-R6b",
    "**X3** AT WILD-TYPE LEVEL, SOLUBLE; all rows EQUIVALENT at all four ratios; Q4 EQUIVALENT; V3a and V3b passed",
    "**X3** AT WILD-TYPE LEVEL, SOLUBLE; all rows EQUIVALENT at all four ratios (Q3 on the additive expectation when V0 reads above "
    "N); Q4 EQUIVALENT; V3a passed and V3b passed on the per-molecule Tier-2 signal")
rep("C4e-E1c",
    "**X6** product PELLETED, no ADVERSE CONFIRMED, V3a and V3b passed | an aggregate; **I** only if Q2 later turns ADVERSE |",
    "**X6** product PELLETED, no ADVERSE CONFIRMED, Q4 EQUIVALENT, V3a passed and V3b passed on the per-molecule Tier-2 signal | a "
    "pelleted product (an aggregate only if its compartment is read and is not nuclear); **I** only if Q2 later turns ADVERSE |")
rep("C4e-R7c",
    "| whether an aggregate sequesters the added copy at a ratio not reached or at native level; any inert reading before V3b |",
    "| whether a pelleted product sequesters the added copy at a ratio not reached or at native level; where the product sits unless "
    "the compartment was read; any inert reading before V3b on the per-molecule Tier-2 signal |")
rep("C4e-X7",
    "**X7** no ADVERSE CONFIRMED; V3a or V3b not passed | none | product state stands;",
    "**X7** no ADVERSE CONFIRMED; V3a not passed, or V3b not passed on the per-molecule Tier-2 signal (including V3b shown on Tier 1 "
    "alone, and the Tier-1-only configuration) | none | product state stands; the Tier-1 labels stand as labels;")
rep("R1b",
    "**X8** a CONFIRMED shortfall that D or U also shows, or with Q4 NOT SHOWN",
    "**X8** a CONFIRMED shortfall with D or U ADVERSE on any statement, or with Q4 NOT SHOWN")

# ---- A8 -------------------------------------------------------------------------------------------------------------------
rep("C4f-X2a",
    "no shortfall of the added copy to R" + BS + "*** (X2);",
    "no shortfall of the added copy to R" + BS + "*** (X2, with V3a passed and V3b passed on the per-molecule Tier-2 signal);")
rep("C4f-X2b",
    "is **not met in this host** (X1) or only partly (X2):",
    "is **not met in this host** (X1) or only partly (X2, with the same V3a and V3b condition for any line about the added copy):")
rep("C4f-X3a",
    "WW1 partner engagement only**; function stays unmeasured",
    "WW1 partner engagement only**, with V3a passed, V3b passed on the per-molecule Tier-2 signal and Q3 EQUIVALENT read on the "
    "additive expectation when V0 reads above N; function stays unmeasured")
rep("C4f-X3b",
    "**for amount, solubility and WW1 partner engagement only**; the lead continues",
    "**for amount, solubility and WW1 partner engagement only**, with V3b passed on the per-molecule Tier-2 signal; the lead continues")
rep("R7d", "| **X6** (aggregate) |", "| **X6** (pelleted) |")
rep("C4f-X6",
    "**C with the product named as persisting in the pellet**; the added copy not shown affected to R" + BS + "*; monitor: pellet share",
    "**C with the product named as persisting in the pellet (aggregate not assumed; its compartment to be read)**; the added copy not "
    "shown affected to R" + BS + "* (V3a passed, V3b passed on the per-molecule Tier-2 signal, Q4 EQUIVALENT); monitor: pellet share")
rep("C4f-X7",
    "wording only; product state recorded where valid; no interference statement | wording only |",
    "wording only; product state recorded where valid; no interference statement (X7 includes a run whose V3b was shown on Tier 1 "
    "alone) | wording only |")

# ---- R8, R9: A2 and A12 ------------------------------------------------------------------------------------------------------
rep("R8a",
    "| the transcript exists in that carrier; **no protein was measured** |",
    "| the transcript exists in that carrier; **no protein was measured** |\n"
    "| A published patient-level report of a genomic deletion of exons 6 to 8 on one allele (a different deletion on the other "
    "allele); breakpoints by gap PCR and Sanger sequencing | [E: Dong 2023, PMID 37974179, PMC10652538, "
    "[doi 10.1186/s12920-023-01731-4](https://doi.org/10.1186/s12920-023-01731-4); abstract] | the allele class exists as a "
    "published case at DNA level; **neither transcript nor protein is described in the abstract** |")
rep("R8b",
    "15870886, 18273838)",
    "15870886, 18273838; PMID 11896615, tabled above, is not among these eight, and the route by which it entered the table is not "
    "recorded here)")
rep("R8c",
    "| S17 | Piard J et al., 2019, PMID 30356099, through the programme's ADV-447 counts | HELD-ANALYSIS |",
    "| S17 | Piard J et al., 2019, PMID 30356099, through the programme's ADV-447 counts | HELD-ANALYSIS |\n"
    "| S18 | Dong X-S et al., BMC Med Genomics 2023, PMID 37974179, PMC10652538, "
    "[doi 10.1186/s12920-023-01731-4](https://doi.org/10.1186/s12920-023-01731-4) | ABSTRACT |")
rep("R9",
    "it is not the in-frame product, and its stability claim does not transfer |",
    "it is not the in-frame product, and its stability result does not transfer; its mechanism may bear on the two products "
    "differently: the abstract names Tyr287 as the residue primarily phosphorylated by Ack1, and Tyr287 (c.859-861) lies in exon 8, "
    "deleted by the exons 6 to 8 product and kept by the exon 7 product, so whether the exon 7 product is a substrate, if Ack1 is "
    "active in the host, is unknown and is not tested here |")

# ---- A9 Tier-1-only line (C4g) ------------------------------------------------------------------------------------------------
rep("C4g",
    "(feasibility UNCONFIRMED; nothing is requested).",
    "(feasibility UNCONFIRMED; nothing is requested).\n"
    "7. **Tier-1-only configuration** (the brief's, when no readout can be qualified on the per-molecule Tier-2 signal; no Q3 row). "
    "V3b can then be read on Tier 1 only, and a Tier-1 reading does not count for any no-effect line: the Tier-1 labels (Q1a, Q1b, "
    "Q2, Q4) are reported as findings, an ADVERSE CONFIRMED reading still gives X4 or X8, and a run with nothing confirmed gives X7 "
    "in place of X2, X3 and X6; no line of Section A8 that rests on a no-effect reading is available.")

# ---- A11 (C4h) ----------------------------------------------------------------------------------------------------------------
rep("C4h-min",
    "any statement about the added copy additionally needs V3a and V3b.",
    "any statement about the added copy additionally needs V3a passed and V3b passed on the per-molecule Tier-2 signal (a Tier-1 "
    "reading alone does not count).")
rep("C4h-inc",
    "X7 (V3a or V3b not passed) is inconclusive",
    "X7 (V3a not passed, or V3b not passed on the per-molecule Tier-2 signal, which includes V3b shown on Tier 1 alone and the "
    "Tier-1-only configuration) is inconclusive")


def main():
    src, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    raw = open(src, encoding="utf-8").read()
    text = raw
    receipt = {"input": src, "input_sha256": hashlib.sha256(raw.encode()).hexdigest(), "replacements": []}
    for i, old, new, n in R:
        found = text.count(old)
        receipt["replacements"].append({"id": i, "expected": n, "found_before_applying": found})
        if found != n:
            print(f"STOP: replacement {i}: expected {n}, found {found}")
            sys.exit(2)
        text = text.replace(old, new)
    out = os.path.join(outdir, "ADDENDUM_A1_V1_1_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md")
    open(out, "w", encoding="utf-8").write(text)
    receipt["output"] = out
    receipt["output_sha256"] = hashlib.sha256(text.encode()).hexdigest()
    receipt["n_replacements"] = len(R)
    json.dump(receipt, open(os.path.join(outdir, "BUILD_RECEIPT_A1_V1_1.json"), "w"), indent=1)

    a, b = raw.split("\n"), text.split("\n")
    open(os.path.join(outdir, "DIFF_A1_DRAFT1_VS_V1_1.txt"), "w").write(
        "\n".join(difflib.unified_diff(a, b, "A1_draft1", "A1_v1_1", lineterm="", n=0)) + "\n")
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    lines = ["# Changed lines, A1 draft 1 to A1 version 1.1", "",
             "Generated by `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv458_addendum_a1_v1_1_sci_20261204/scripts/build_a1_v1_1.py`; line numbers are 1-based. Ids: R1..R10 repairs (suffix = place), C4a..C4h the "
             "clause on V3b, E1 the edit forced by the acceptance test, H1/H2 version label and pointer to the brief.", "",
             "| draft 1 lines | v1.1 lines | kind | replacement ids found in the new lines |", "|---|---|---|---|"]
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        newblock = "\n".join(b[j1:j2])
        ids = [i for i, old, new, n in R if new in newblock or (new.split("\n")[0] in newblock)]
        lines.append(f"| {i1 + 1}-{i2} | {j1 + 1}-{j2} | {tag} | {', '.join(ids)} |")
    open(os.path.join(outdir, "CHANGED_LINES_A1_V1_1.md"), "w").write("\n".join(lines) + "\n")
    print("OK", len(R), "replacements; output sha256", receipt["output_sha256"])


main()
