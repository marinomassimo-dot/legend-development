# ADV-455 part 1: A1 read cold, one pass, as the receiving laboratory (2026-12-04)

Written immediately after one linear read of ADDENDUM_A1 (repaired version, 44 256 bytes) and BEFORE opening
ADDENDUM_AS_SENT, the delegate report, RESULT_ADV451, the author's script or its output, or any abstract.
Items marked [CHECK] depend on a document outside A1 and are resolved in the later parts.

## What I would do on day one
1. Obtain the brief v1.1 (A1 says it is "unchanged" and names its sha256) and read it first: A1 cannot be executed alone
   (it re-uses species, ratios, margin M, labels, controls, bin rule, qualification, V1 to V7, D1/D2, P, PC, MIX, H2).
   A1 itself says brief v1.2 is being prepared and that the bin rule factor may change: I would ask which version governs
   before ordering anything.
2. Order four constructs (exons 6-8 deleted and exon 7 deleted, each with tag B and tag A) from NM_016373.4, one backbone,
   one promoter, C-terminal tag if the tag controls allow; sequence across the junction; for exon 7 read the junction
   codon (c.604-605 + c.792) from the cDNA.
3. Choose D = Y293F or K297A (N232A and S260A are inside both deleted segments).
4. Pick the N-terminal-region antibody from the three census candidates; run AV1 on tagged wild type.
5. Run Step A (V0, V0-swap) for both products in the runs of the brief's first variant stage; compute p and the pellet
   share against R of the same run, harvest and gel; decide Step B only for products that pass V2.
6. Fix M and k before the first variant well (brief D23/D24), report every culture's exit status.

## What I could not do for want of information (gaps found on the pass)
G1 The amount of product DNA for V0 and for the ratio series is left to the laboratory ("no amount anywhere"), but the text
   does not say whether the laboratory may raise the input of a LOW product to reach the 3:1 or 1:1 bins or must keep
   the wild-type input fixed. A5 says a LOW product's higher ratios are "not reached ... never placed in a bin", which reads
   as "do not compensate", yet the brief's rule for a scarce variant is only referred to, not stated. [CHECK brief 1.1]
G2 "Reached" is defined by the bin rule of the brief, whose factor is declared defective (1:2 and 1:1 bins overlap) and
   "whatever factor the brief then states" is deferred. Until v1.2 exists a laboratory cannot assign a well to a ratio.
G3 No statement of which cell line, which tag, which antibody catalogue entries: acceptable (brief and laboratory own these),
   but the laboratory cannot verify that the "reference transcript and isoform named on the order sheet" is the one
   used for the 414-residue numbering: the order sheet is not part of A1 or named by file. Residue numbers (173, 230,
   293, 297) are only valid against the 414-residue isoform; A1 names NM_016373.4 once (A4) but never the protein accession.
G4 Turnover read (A4 item 5) leaves method and times to the laboratory: fine, but it is the only thing that separates
   "made little" from "made and lost", so a laboratory not running it cannot interpret LOW (X2).
G5 No explicit decision rule for a product whose V0 and V0-swap disagree only in the amount label (e.g. LOW in one tag,
   AT WILD-TYPE LEVEL in the other) beyond "differ by more than M": a ratio is not defined when one is below N.

## What I would misread (likely errors of a competent reader)
M1 "AT WILD-TYPE LEVEL" is defined only by a lower bound of p at least 0.80: a product at three times wild type carries
   the same label. I would read it as "equal to wild type". [WORDING/REPAIR: name it "NOT BELOW WILD-TYPE LEVEL" or add an upper reading]
M2 "S, stable, inert": the word inert reads as a statement about function; A3 limits it to amount, solubility and WW1 partner
   engagement, but the table header and X3 use "inert" and "S" without the qualifier in some cells.
M3 "V1": A1 defines V1 as "qualification passed", while A5 (Tier 0) calls the tag-swap rule "the brief's rule V1 for the variant
   tag swap", and A7 step 1 lists "V1 ... and the tag-swap rule of Section A5" as two things. I would not know whether V1 means
   qualification or the tag swap. [CHECK brief 1.1]
M4 Label clash: "A1" is the addendum, the section "A1. Terms", tag A, and census reagent rows "A1, A2, A5, A6"; "Section A1" is used
   for the bin rule. A reader mixing them mislocates the bin rule.
M5 Q4's rows: "12 rows (D1, D2, U on Q1a, Q1b, Q2, Q3)" counts constructs times statements, whereas product rows are counted
   times ratios (4 x 4 = 16) and Q4 is run "at the ratios 1:1 and 3:1": the 28-row column mixes two row units. [CHECK brief]
M6 A7 step 4 says "If V3a or V3b is not passed -> X7" (global), while the sentence after the table says no-effect lines need
   V3a and V3b "for the readout it rests on" (per readout). With V3 passed for Q1a but not for Q3 I could not decide between
   X7 and X3. [CHECK brief V3 scope]
M7 A7 step 3 sends D/U ADVERSE "on the same statement" to X8, and "Q4 NOT SHOWN" to X8, and requires "Q4 EQUIVALENT" for X4/X5.
   A combination remains: Q4 ADVERSE on a different statement than the product's shortfall (see part 2 enumeration).
M8 "LOW product reaching no ratio": X2 requires "all rows EQUIVALENT at the ratios reached"; with no ratio reached the condition
   is vacuously true (see part 2).
M9 The A2 query line lists eight records including PMID 37974179, which no row of the A2 table or A12 names; and PMID 11896615
   appears in A2 table and A12 but not among the eight query records. I would not know whether 37974179 was read. [CHECK PubMed]
M10 The stated prior (F more likely than S or I, I least) sits beside the one held protein-level observation (Bednarek 2001:
   "proteins encoded by such aberrant transcripts display an abnormal nuclear localization", i.e. a product that exists in
   transfected cells); the prior has no stated basis. [WORDING] [CHECK abstract]

## Arithmetic noticed on the pass (to be recomputed by script in part 3, not accepted from the text)
Exon 6 = 89, exon 7 = 186, exon 8 = 265 nt (sum 540 = c.517 to c.1056); 586+... exons 5-8 = 647 nt per ADV-416; deleted
residues 180 and 62; products 234 and 352 residues; 414 - 180 = 234; 110 Da x 180 = 19.8 kDa; Y293 and K297 numbered 231 and 235
after the 62-residue exon-7 deletion; counts 138, 230, 186, 310, 219, 365.
