# Cold read of BRIEF.md (WWOX c.410G>A RNA measurement) by a naive molecular-biology laboratory

## Answer first

Counts: QUESTIONS 16, TERMS 17, CONFLICTS 6 (plus 24 arithmetic checks that held, listed under the table), NEEDS 17, CLINICAL 0 (none found).

Five items that would most delay a start: C1 (pairs A/B/L cannot read the minigene and the document gives no vector-anchored primers or sizes), Q1 (no cloning route or vector exon structure for the minigene), Q2 (the endogenous/vector-anchored product sizes are not given, so no readout can be interpreted), C2 (intron-4 cryptic insertion 195 vs 227 nt), N1 (primers and reporter vector map not read or ordered).

Could you start without a call: only with named gaps closed (C1, Q1, Q2, N1, N2, and the unnamed second host cell and translation-block reagent).

Documents the laboratory could not open ("reference not available to the laboratory"): ADV-368 and `receipts/control_table.tsv`; `PREDICTIONS_ADV369_FIXED_BEFORE_ANY_SEQUENCE.md`; `WWOX_clinvar_all_variants.csv` ("held ClinVar export"); "held exon table"; "held panel"; `receipts/intron_cryptic_and_minigene.txt`; `delegate_blind/`; `receipts/` scripts; PMIDs 38407561, 30853297, 30356099, 18930792 (cited only, not read).

## 1. QUESTIONS

| id | location | quoted fragment | item |
|---|---|---|---|
| Q1 | s4 row 1, s6 | "Minigene with native flanks (M2) ... insert 1,175 nt" | How is the insert cloned into pSpliceExpress (restriction sites, Gateway, Gibson), where, and does the vector provide the upstream/downstream exons? The document says the vector exon structure and size limit are unknown. |
| Q2 | s2, s4, s8 | "primer in a vector-derived exon" | What are the vector-anchored primers and the predicted product sizes (normal, skipped, cryptic) for M1 and M2? All sizes in s2 are for the endogenous cDNA only. |
| Q3 | s0 | "SpliceAI (Ensembl-served precomputed scores)" | Which exact transcript and score version was used for the 0.02 value? Not reproducible without the source. |
| Q4 | s2 table | "cryptic acceptor in intron 4 ... 294 (nearest) to 455" | Which eight AG positions, and what are all eight sizes? Only the nearest (66 nt) is stated; the L column is blank. |
| Q5 | s2 | "(stop only at codons 141 and 149 of the inserted frame ...)" | What does "codons 141 and 149 of the inserted frame" mean, and which insertion gives which stop? |
| Q6 | s3 | "Cryptic acceptor product (216-226 range, 211, 170 ...)" | Where does 216 come from? The s2 table lists only 226, 211, 170. |
| Q7 | s5 | "positive control, exon 5 loss: c.516+1G>A" | Is exon 5 skipping really expected for a donor change in a minigene (intron retention or a cryptic donor are also possible)? No fallback readout is given. |
| Q8 | s5 | "negative control ... exon 8 minigene ... in the same vector" | What primers and sizes read the exon 8 minigene? Not given. |
| Q9 | s8 | "a second host cell of a different lineage, named in advance" | Which second host cell? Not named. |
| Q10 | s8 | "low dose, three plasmid masses for the wild type" | What plasmid masses, cell numbers and harvest times? None given. |
| Q11 | s8 | "fewest cycles in the linear range" | Which cycle numbers, polymerase and RT priming (oligo-dT, random, or vector-specific)? Not stated. |
| Q12 | s4 option 3 | "variant introduced in a WWOX-expressing cell ... feasibility UNCONFIRMED" | Is the endogenous arm required, or optional? Which cell line and which editing route? |
| Q13 | s4 option 5 | "genotype of the chosen line and its phase with c.410 must be established" | Which heterozygous line? None named. |
| Q14 | s9 | "G137E, Q230P, P252A and P282A ... the same tag, promoter and host" | Which tag, promoter, antibody and fraction protocols? Is s9 part of the requested work or a later study? |
| Q15 | s1 | "9 of 9 exon lengths and 8 of 8 coding spans reproduced" | Only six exons are tabulated. What are exons 1, 2 and 9 (needed for pair L)? |
| Q16 | s0 | "Primers ... not checked against the whole transcriptome" | Who does the specificity check, and against which genome build and transcript set? |

## 2. TERMS

| id | location | quoted fragment | item |
|---|---|---|---|
| T1 | s0 | "SpliceAI" | Name the tool and score (delta score). |
| T2 | s0 | "BDGP/NNSplice" | Name the scorer and the scale of 0.81/0.58. |
| T3 | s0 | "calibration set ... ADV-368" | "ADV-368" is an internal label. |
| T4 | s0 | "VCV000444378" | ClinVar variation record; say so. |
| T5 | s2 | "PREDICTIONS_ADV369_FIXED_BEFORE_ANY_SEQUENCE" | Internal file name. |
| T6 | s2 | "recomputed blind by an independent reader" | Say what this means (a second calculation without access to the first). |
| T7 | s2 | "NMD" | First used in s3; never expanded (nonsense-mediated decay). |
| T8 | s3 | "variant minigene or endogenous allele" | "minigene" and "construct" are used loosely. |
| T9 | s4 | "M1", "M2" | Define by name at first use in s0. |
| T10 | s4 | "options 1 or 3" / "rank" | Rank by what criterion? |
| T11 | s4 | "avHet 0.495", "snp151Common" | Define (average heterozygosity, UCSC track). |
| T12 | s5 | "positive control ... same acceptor" | Wording is confusing; the variant is at the acceptor, the control is a canonical acceptor loss. |
| T13 | s6 | "held" (many uses) | "held" means "in the programme's possession"; the laboratory does not hold it. |
| T14 | s8 | "linear range" | Of what (PCR yield)? |
| T15 | s9 | "CMA depletion", "route arms" | Chaperone-mediated autophagy; "route arms" is internal. |
| T16 | s9 | "denaturing-recovered pellet fraction" | Needs a plain protocol statement. |
| T17 | s8 | "point-nonsense-like target" | Unclear phrase. |

## 3. CONFLICTS

| id | location | quoted fragment | item |
|---|---|---|---|
| C1 | s2 vs s4, s5, s8 | "A (core) ... c.330-353 exon 4"; "L ... c.38-57 exon 1 ... c.1151-1172 exon 9"; "option 4: Long-read amplicon (pair L ...) of the products of options 1 or 3"; "vector-anchored reverse primer for minigenes" | Check: M2 contains only exons 4, 5, 6 (s4 row 1, s7). Pair B (exon 3 to 7) and pair L (exon 1 to 9) therefore cannot amplify any minigene product; pair A would co-amplify endogenous WWOX (HEK293T expresses it, s6). So the sizes in s2 and the decision tree in s3 do not apply to the minigene, which is rank 1. No minigene sizes are given. |
| C2 | s2 intron-4 row | "294 (nearest) to 455 | 533 to 694" vs "66-nt and 195-nt insertions" | Check: 455-228 = 227 and 694-467 = 227, but the text says 195; 228+195 = 423 and 467+195 = 662. Also 227 is not a multiple of 3 (227 mod 3 = 2), so the 227 insertion would not keep the frame, but the text says both insertions are in frame. |
| C3 | s3 vs s2 | "216-226 range" | s2 has one product at 226 (c.412); no 216 product exists. |
| C4 | s1 vs table | "9 of 9 exon lengths and 8 of 8 coding spans" | Only 6 exons shown; 9 exons implies exon 9, but nine coding spans cannot be checked. Not a numeric error, but it cannot be verified. |
| C5 | s0 | "Nobody has measured the RNA of this allele" vs s5 | s5 cites PMID 38407561, 30853297, 30356099 as observations. Not contradictory (other variants), but reader may miss the difference. |
| C6 | s4 | "Minimum that separates exon skipping from a cryptic acceptor: option 1 or 2 with pair A and fragment analysis" | Contradicts s8 (pair A in the minigene co-amplifies endogenous; vector-anchored primer required). See C1. |

Arithmetic checks that held (re-done by hand): exon lengths from c. spans (58, 179, 107, 89, 186, 265) equal the GRCh38 spans; intron 4 = 78,164,182-78,115,155+1 = 49,028; intron 5 = 78,386,859-78,164,290+1 = 222,570; fragment lengths 150, 250, 250, 150 (and exon-8 flank 250 each side); M2 = 179+150+250+107+250+150+89 = 1,175; M1 = 250+107+250 = 607; exon 8 control = 250+265+250 = 765; c.953 = 78,432,488+161 = 78,432,649; frame of each skip (58 mod 3 = 1, 179 mod 3 = 2, 107 mod 3 = 2, 89 mod 3 = 2, 186 mod 3 = 0, 265 mod 3 = 1); exons 4+5+6 = 375 (in frame); amplicons A 228, B 467, L 1,135 from primer coordinates; all skipped and cryptic sizes (121, 360, 1,028, 288, 956, 378, 1,046, 181, 849, 271, 939, 92, 760, 226, 465, 1,133, 211, 450, 1,118, 170, 409, 1,077); primer lengths from stated coordinates (24, 22, 24, 22, 20, 22); 14 of 20 pyrimidines upstream of the exon 5 AG; codon 137 GGG to GAG; G>T, G>C and c.411G>T consequences; c.406A>G as Ile136Val; c.953C>T as Ser318Leu; the 535-nt NMD distance (1,056 - 107 - 414 = 535).

## 4. NEEDS

| id | location | quoted fragment | item |
|---|---|---|---|
| N1 | s6 | "Addgene plasmid 32485 ... the vector map must be read" | Vector, its map, insert limit and primers: none held. |
| N2 | s6 | "Synthetic DNA: ... sha256 of every segment is in receipts/..." | Insert sequences are not in the document, only coordinates; we must retrieve them and choose a synthesis vendor. |
| N3 | s5 | "c.516+1G>A ... c.410-2A>G ... c.517-2A>G" | A mutagenesis method for 7+ variants in each construct. |
| N4 | s6 | "HEK293T ... CVCL_0063" | Cell supply, authentication, mycoplasma testing. |
| N5 | s4 | "capillary fragment analysis at single-nucleotide resolution" | Capillary sequencer, labelled primers, size standards, analysis software. |
| N6 | s4 option 4 | "a long-read platform" | Long-read instrument or service provider. |
| N7 | s2 | "Sanger-sequence every band" | Sanger service. |
| N8 | s8 | "translation block (reagent and amount per the laboratory's standard)" | Reagent and amount not named; endogenous arm only. |
| N9 | s8 | "NMD ... an endogenous NMD-sensitive transcript" | Which transcript and primers. |
| N10 | s4 option 3 | "genome editing; feasibility UNCONFIRMED" | Guide design, editing reagents, clone validation. |
| N11 | s8 | "a mixing control (known ratios of the two products)" | Standard products for each size. |
| N12 | s2, s8 | "three independent RNA preparations per condition" | Transfection reagent, RNA kit, DNase treatment, RT kit. |
| N13 | s6 | "WWOX-null host ... not verified" | Source of HAP1 WWOX-null cells. |
| N14 | s9 | "cDNA expression constructs ... same tag" | Expression vectors, antibodies for WWOX or tag, pathway reagents. |
| N15 | s6 | "Cellosaurus ... CVCL_C1TE to C1TG" | Excluded by design; no gap, noted. |
| N16 | s4 option 5 | "heterozygous line with known phase" | A heterozygous cell line for rs11545029 plus phase. |
| N17 | s0 | "run its own primer and specificity checks" | Bioinformatic tools for primer and specificity checks. |

## 5. CLINICAL

None found. Quoted the places checked: s0 "No drug, dose or concentration is specified anywhere" and "not medical advice"; s8 "translation block (reagent and amount per the laboratory's standard)" (no drug named, no amount); s9 "route arms (proteasome, lysosome, CMA depletion)" (pathway names, no agent or amount); s3 reading column ("the allele is spliced as annotated ... the missense protein ... is the product to study") is a research reading, not treatment advice.
