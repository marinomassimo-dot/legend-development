# Dated correction pointer for `decision_lines.tsv` (ADV-540, 2026-12-05)

`decision_lines.tsv` is a snapshot of register paragraphs taken for ADV-213 on 2026-11-24. It is history and is not edited: every row keeps its five columns and its text.

**Line 34 (row `magnesium_chloride`, column `labelled_decision_paragraphs`)** contains the clause "WWOX serum panels omit magnesium". That clause is wrong for one of the two panels it covers.

- **Aqeilan et al., supplement p. 2, Table 3 (mouse serum, one pooled sample per genotype, 3 weeks, "a representative analysis"):** the table HAS a magnesium row. Magnesium is lower in the knockout sample than in the heterozygous and wild-type samples, beside very large sodium and potassium shifts in the same pooled sample. The replicate unit is one pooled sample per genotype, so it is not an independent animal measurement and it does not establish a deficiency. Checked by SCI on 2026-12-05 against the held file `files/deepening_downloads/magnesium_chloride_loop_20261124/wwox_chemistry_supplement.pdf` (pdftotext, Table 3 rows "Mg"), following the ADV check recorded in `continuous_compounds/magnesium_chloride/csf.md` (dated correction line, 2026-12-05).
- **Ludes-Meyers et al., Table 3 (whole-body Wwox KO mouse, serum):** no magnesium row. This part of the clause stays true, and its receipt is unaffected.

Read the clause as: "one mouse serum panel (Aqeilan supplement, pooled sample per genotype) reports a lower magnesium in the knockout; the other (Ludes-Meyers) has no magnesium row; neither is an independent-animal measurement of a deficiency".

**History kept as it is:** the receipt `continuous_compounds/magnesium_chloride/receipts/FTR-20261124-18487609-86.json` (its line "No magnesium row." was written for the Aqeilan supplement table) is a ledger record and is never rewritten; this pointer is the correction. The register card was corrected in ADV-539 (commit 57427f404).

No dose, concentration or amount of any drug is stated here.
