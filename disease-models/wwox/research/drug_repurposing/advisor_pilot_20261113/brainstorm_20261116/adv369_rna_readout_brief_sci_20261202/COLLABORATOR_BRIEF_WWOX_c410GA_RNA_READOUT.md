# Measurement brief: the RNA outcome of the WWOX variant class c.410G>A (p.Gly137Glu)

Hypothesis level. Prepared 2026-12-02 from public sequence and public catalogues only. This is a design for a bench experiment on a variant class defined in the literature; it contains no individual-level information, needs no patient material, and is not medical advice. No drug, dose or concentration is specified anywhere. Primers below are worked examples that were not ordered and were not checked against the whole transcriptome; the executing laboratory should run its own primer and specificity checks.

Reading note (2026-12-02, section 12): NMD means nonsense-mediated decay, the cell's degradation of transcripts with an early stop codon. M1 and M2 are the two minigene constructs defined in section 4. "Held" means in the possession of the programme that wrote this brief; the sources are named so that you can check them, and none is needed to run the experiment. Internal labels (ADV-368, `receipts/`, the predictions file, the held ClinVar export and exon table) are not part of this document and you do not have them. SpliceAI and BDGP/NNSplice are public splice-site prediction programs (a score near 0 means no predicted change; the NNSplice numbers are site-strength scores). `avHet` is the average heterozygosity of a variant and `snp151Common` a UCSC genome browser track of common variants. Sections 3, 4 (options 1 and 2), 5 and 8 are the requested RNA readout; options 3 to 5 of section 4 and the whole of section 9 are optional extensions.

## 0. The question and why a measurement is needed

c.410G>A changes the first base of exon 5 of WWOX (transcript NM_016373.4 / ENST00000566780, plus strand, GRCh38 chr16:78,164,183 G>A; codon 137 GGG to GAG, Gly to Glu). The annotation as a missense allele assumes the exon is spliced normally. Nobody has measured the RNA of this allele (PubMed searches of 2026-12-02: `WWOX AND (Gly137Glu OR G137E OR "c.410G>A") AND (splicing OR "exon 5" OR minigene OR RT-PCR)`, 0 hits; `WWOX AND minigene`, 2 hits, neither on this variant). Splice predictors do not settle it: for this variant SpliceAI (Ensembl-served precomputed scores) gives a maximum delta score of 0.02 (acceptor gain at +2) and a neural-network acceptor scorer (BDGP/NNSplice) gives 0.81 for the wild-type site and 0.58 for the variant; in a calibration set of 26 published first-or-last-exonic-base variants in other genes (mostly one gene), 6 of 11 variants with SpliceAI below 0.2 still had aberrant RNA in the source paper (calibration table: ADV-368, `receipts/control_table.tsv`). So the low score neither excludes nor supports an aberrant transcript. The experiment below measures it.

Allele series held in ClinVar at the same site (accessions and classifications as listed in the held ClinVar export `WWOX_clinvar_all_variants.csv`; the c.410G>A record reads "conflicting classifications of pathogenicity", last evaluated 2025-12-26 in that export): c.410G>A (VCV000444378), c.410G>T (p.Gly137Val, VCV000635056), c.410G>C (p.Gly137Ala, VCV000956994), and the synonymous c.411G>T (p.Gly137=, VCV001588429). Only G>A creates a new AG dinucleotide (c.410-411); G>T, G>C and c.411G>T do not.

## 1. Sequence geometry (computed from the Ensembl transcript and checked against the held exon table; 9 of 9 exon lengths and 8 of 8 coding spans reproduced; the table below shows exons 3 to 8 only)

| Exon | c. span | coding nt | GRCh38 chr16 (plus strand) | skipping the exon |
|---|---|---|---|---|
| 3 | c.173-230 | 58 | 78,109,778-78,109,835 | frameshift |
| 4 | c.231-409 | 179 | 78,114,976-78,115,154 | frameshift |
| **5** | **c.410-516** | **107** | **78,164,183-78,164,289** | **frameshift (107 mod 3 = 2)** |
| 6 | c.517-605 | 89 | 78,386,860-78,386,948 | frameshift |
| 7 | c.606-791 | 186 | 78,424,870-78,425,055 | in frame |
| 8 | c.792-1056 | 265 | 78,432,488-78,432,752 | frameshift |

Intron 4 is 49,028 nt and intron 5 is 222,570 nt (held table), so a genomic construct must use shortened introns. The last 24 nt of intron 4 are `CATTGACTTTCCTTTAAACCATAG`, then exon 5 begins `GGTTCGAAACCG`; 14 of the 20 bases before the AG are pyrimidines (the acceptor of exon 6 has 17 of 20: descriptive only, no predictive claim). The variant gives `...CCATAG|AGTTCG`: a second AG two bases into the exon.

## 2. Outcome catalogue and predicted RT-PCR products

Predictions were fixed before any sequence was read (`PREDICTIONS_ADV369_FIXED_BEFORE_ANY_SEQUENCE.md`); the sizes below were then computed from the sequence and recomputed blind by an independent reader (all cells identical). Sizes are spliced-cDNA amplicon lengths in nt.

Primer examples (5' to 3', c. numbering, Tm by a nearest-neighbour model at 50 mM Na+ and 250 nM primer, no Mg, so bench values will differ; each found exactly once in the coding sequence, none spans an exon junction):

| Pair | Forward | Reverse | Role |
|---|---|---|---|
| A (core) | A_F c.330-353 exon 4 `CACCACTGCCATGGAAATTCTCCA` (59.3 C) | A_R c.536-557 exon 6 `AGAGCGAGGTCCAGGGTCATTG` (60.1 C) | junction-flanking, one exon either side |
| B (wide) | B_F c.175-198 exon 3 `TTGCCATACGGATGGGAACAAGAA` (58.5 C) | B_R c.620-641 exon 7 `AAAGTTGCTGCGTTGCACACAA` (59.0 C) | also sees skipping of exon 4 or 6 or both |
| L (full coding sequence) | L_F c.38-57 exon 1 `ACAGTGAGGACGAGCTGCCT` (59.7 C) | L_R c.1151-1172 exon 9 `TCGCTCTGAGCTTCTGGTGAGG` (60.1 C) | long-read or long-amplicon, per-molecule |

| Product | A | B | L | frame / first stop (edited sequence) |
|---|---|---|---|---|
| normal | 228 | 467 | 1135 | none (414 aa) |
| exon 5 skipped | 121 | 360 | 1028 | frameshift; codon 137 becomes Ala (GCA), stop TAA at codon 138; 137 aa |
| exon 4 skipped | no product | 288 | 956 | frameshift; stop at codon 103 |
| exon 6 skipped | no product | 378 | 1046 | frameshift; stop at codon 239 |
| exons 4+5 skipped | no product | 181 | 849 | frameshift; stop at codon 82 |
| exons 5+6 skipped | no product | 271 | 939 | frameshift; stop at codon 166 |
| exons 4+5+6 skipped | no product | 92 | 760 | in frame (375 nt lost) |
| cryptic acceptor at c.412 (2 nt lost; the AG made by the variant) | 226 | 465 | 1133 | frameshift; stop at codon 162 |
| cryptic acceptor at c.427 (17 nt lost, AG at c.425-426) | 211 | 450 | 1118 | frameshift; stop at codon 157 |
| cryptic acceptor at c.468 (58 nt lost, AG at c.466-467) | 170 | 409 | 1077 | frameshift; stop at codon 150 |
| cryptic acceptor in intron 4 (eight AGs in the last 250 nt of the intron; each adds the intron bases after that AG to exon 5: 66, 82, 100, 145, 185, 188, 195 or 227 nt) | A: 294 (66 nt) to 455 (227 nt); B: 533 to 694 | | only the 66-nt and 195-nt insertions keep the frame (a multiple of 3), and each still contains a stop (first stop at codon 141 and codon 149 of the mutant reading frame), so a truncated protein follows anyway; the other six insertions shift the frame (frame is not the same as a full-length protein) |

Scope of these sizes (2026-12-02, section 12): the sizes above are for the coding-sequence primers on spliced cDNA with all exons present, that is the endogenous transcript. A minigene contains only exons 4 to 6 (M2) or exon 5 (M1) inside the vector's own exons, so pairs B and L cannot read it and pair A would also amplify the host cell's own WWOX transcript. For the minigene arm the absolute sizes depend on the vector exons and a vector-anchored primer, which this brief does not give (the vector map was not read); what carries over unchanged is the size difference from the normal product (exon 5 skipped: minus 107 nt; acceptor at c.412: minus 2; c.427: minus 17; c.468: minus 58; intron-4 acceptors: plus the numbers listed above) for any primer pair that spans exon 5 inside the insert. Work out the absolute sizes from the vector map before ordering primers.

Resolution requirement: the 2-nt product (226 against 228) cannot be seen on a gel; use capillary fragment analysis at single-nucleotide resolution and Sanger-sequence every band, including a single band of "normal" size.

## 3. Decision tree: what each outcome means

| Outcome (variant minigene or endogenous allele, compared with the wild-type construct in the same experiment) | Reading | What it does not show |
|---|---|---|
| **Only the normal product**, Sanger shows c.409-c.410-c.411 intact, variant and wild type indistinguishable | the allele is spliced as annotated in this system; a missense protein, Gly137Glu, is the product to study | splicing in neurons or another cell type; protein folding, stability, activity; a minor product below detection |
| **Exon 5 skipped, complete** (121 / 360 / 1028 only) | the allele behaves as a loss of exon 5; the transcript has a stop at codon 138 and is predicted to be degraded by NMD, so the protein product is expected to be absent or a 137-residue N-terminal fragment | whether the endogenous transcript is degraded (a minigene has no NMD test) |
| **Partial: normal plus exon 5 skipped** | leaky splicing; report the ratio from peak areas, never from a single lane | which cell types are leakier; the protein output of the normal fraction |
| **Cryptic acceptor product** (226 in pair A for the acceptor at c.412, 211, 170, or longer intron-derived products) | the missense is not the only lesion; the product depends on the AG used; sequence it | whether the same AG is used in vivo |
| **Both a cryptic and a skipped product** | a mixture of lesions | their relative abundance in other cells |
| **No product from the variant construct, wild type works** | exon 5 is not recognised at all (failure of inclusion); read as skipping if exon 5 is absent from the cDNA | |
| **Wild-type construct also shows skipping or aberrant products** | the construct, not the variant, drives the result; the experiment cannot be read | |

## 4. Assay options, ranked by what each can and cannot detect

| Rank | Option | Can detect | Cannot detect | Needs |
|---|---|---|---|---|
| 1 | **Minigene with native flanks (M2)**: exon 4, 150 nt of intron 4 (5' end), 250 nt of intron 4 (3' end), exon 5, 250 nt of intron 5 (5' end), 150 nt of intron 5 (3' end), exon 6; insert 1,175 nt; variant, wild type and the series | skipping, cryptic acceptors, partial outcomes, context from the neighbouring exons; many variants on one bench; the positive and negative controls | NMD (a plasmid-derived transcript is a poor NMD target), tissue-specific splicing, effects of the missing distant introns | any transfectable cell; primer in a vector-derived exon so the endogenous WWOX transcript is not amplified |
| 2 | **Minigene with exon 5 alone (M1)**: 250 nt of intron 4 (3' end), exon 5, 250 nt of intron 5 (5' end); insert 607 nt | the intrinsic strength of the exon 5 acceptor without neighbouring exons | the neighbouring-exon context; run together with M2, a difference between M1 and M2 locates the dependence | as above |
| 3 | **RT-PCR on the endogenous allele** in an edited cell line (variant introduced in a WWOX-expressing cell) | the native context; NMD, with and without a translation block; long products | nothing about other cell types; no edited line is verified in a public catalogue | genome editing; feasibility UNCONFIRMED; see section 6 |
| 4 | **Long-read amplicon** (pair L, 1,135 nt) of the products of options 1 or 3 | combinations (exons 4+5 skipped, or a cryptic acceptor with skipping) per molecule; abundance by read counts | a 2-nt product needs consensus calling; read error near the junction | a long-read platform |
| 5 | **Allele-specific readout** in a heterozygous line | the share of each product coming from the variant allele | the skipped product lacks c.410, so the allele cannot be called at c.410; a second, transcribed marker in cis is needed (a common single-nucleotide variant rs11545029 at c.535, exon 6, is listed in the UCSC `snp151Common` track with `avHet` 0.495; the genotype of the chosen line and its phase with c.410 must be established) | a heterozygous line with known phase |

Minimum that separates exon skipping from a cryptic acceptor: option 1 or 2 with a primer pair that spans exon 5 and has one primer in a vector exon (the minigene sizes then follow from the vector map; see the scope note after the table in section 2), and fragment analysis, plus Sanger of the bands; pair A applies as written only to the endogenous arm (option 3). Everything else adds context. Options 3 to 5 are optional extensions.

## 5. Controls (same bench, same plate, same day)

| Control | Construct | Expected, and why it is there |
|---|---|---|
| wild-type minigene | M2 or M1 with the reference sequence | normal product only; its absence invalidates the run |
| **positive control, exon 5 loss** | c.516+1G>A in M2 (the donor of exon 5; held observation: exon 5 lost in patient blood RNA, abstract level, PMID 38407561, so this is a published outcome in another system, not a minigene result) | 121 (A) with no normal product; a minigene that does not show it cannot see this class |
| **positive control, loss of the acceptor of exon 5 itself** | c.410-2A>G in M2 (canonical acceptor loss at exon 5; annotated only, never measured: its outcome is part of the result, not an assumption) | tests the acceptor side directly |
| **positive control, exon 6 skipping** | c.517-2A>G in M2 (held: exon 6 skipping by cDNA sequencing, abstract level, PMID 30853297) | the B pair product of 378 |
| **negative control** | S318L, c.953C>T, in an exon 8 minigene (exon 8 plus 250 nt of flanking introns each side; 765 nt) in the same vector and cells (held: no RNA anomaly in leukocyte RT-PCR, PMID 30356099; the construct tests that the backbone does not create skipping) | normal product only. The allele sits in a different exon, so it is a backbone control, not a within-exon control |
| series | c.410G>T, c.410G>C, c.411G>T | c.411G>T is synonymous (a change here is splicing, not amino acid); comparing G>T and G>C with G>A shows whether an effect needs the new AG |
| sibling | c.406A>G (p.Ile136Val; last four bases of exon 4) | optional; same insert, flagged in silico only |
| NMD positive control for any endogenous-RNA arm | an endogenous NMD-sensitive transcript in the same cells | converts "no change on a translation block" into an interpretable result |

## 6. Material, and public resources that could host the work (verified 2026-12-02 unless stated)

- Host cell: HEK293T is listed in the Cellosaurus catalogue (CVCL_0063) and the ATCC product page for CRL-3216 is titled "293T" (page retrieved 2026-12-02). The Human Protein Atlas record of WWOX (retrieved 2026-12-02) states "RNA cell line distribution: detected in all", so every ordinary host expresses endogenous WWOX: use vector-anchored primers for minigenes.
- Reporter vector: Addgene plasmid 32485 "pSpliceExpress" (empty backbone; backbone pET01, MoBiTec; depositing lab named as the Stamm laboratory; publication Kishore S, Khanna A, Stamm S, "Rapid generation of splicing reporters with pSpliceExpress", Gene 2008, PMID 18930792, DOI 10.1016/j.gene.2008.09.021). The page text read does not state the vector exon structure or an insert-size limit; the vector map must be read before primers are anchored in it. Other minigene vectors: not verified here.
- WWOX-null host for protein follow-on work: Cellosaurus lists four entries named "HAP1 WWOX (-) 1" to "4" (CVCL_TY26, CVCL_XV14, CVCL_E2PA, CVCL_E2PB), derived from HAP1; the returned fields do not state the supplier or the edit: not verified.
- Genome-edited cell with c.410G>A: not found in any public catalogue searched (Cellosaurus search `WWOX`, 27 entries, none described as carrying this variant); feasibility of editing UNCONFIRMED (no guide designed here; an edit would also need a check that it does not change the splicing it measures).
- Patient-derived cell lines: out of scope by design. Three induced pluripotent stem cell entries (CVCL_C1TE to C1TG) appeared in the Cellosaurus WWOX search with no genotype in the returned fields; they were not used.
- Synthetic DNA: the insert sequences are defined by the GRCh38 coordinates in section 7; sha256 of every segment is in `receipts/intron_cryptic_and_minigene.txt`.

## 7. Insert coordinates (GRCh38, plus strand)

exon 4 78,114,976-78,115,154; intron 4 5' fragment 78,115,155-78,115,304; intron 4 3' fragment 78,163,933-78,164,182; exon 5 78,164,183-78,164,289; intron 5 5' fragment 78,164,290-78,164,539; intron 5 3' fragment 78,386,710-78,386,859; exon 6 78,386,860-78,386,948. Exon 8 control: intron 7 3' fragment 78,432,238-78,432,487; exon 8 78,432,488-78,432,752; intron 8 5' fragment 78,432,753-78,433,002 (c.953 = 78,432,649). Fragments are joined without the missing middle of each intron.

## 8. Confounds, and how to read the result

| Confound | How it misleads | What to do |
|---|---|---|
| NMD hides a skipped product | a normal-size band with a weak or absent skipped band is read as normal splicing | endogenous arm only: repeat with a translation block (reagent and amount per the laboratory's standard) or knock-down of an NMD factor, with the endogenous NMD control; the minigene arm cannot test this and must say so |
| minigene artefact | truncated introns remove enhancers or silencers | M1 against M2, and the wild-type construct beside every variant; if possible a longer-intron M2 or the endogenous arm |
| over-expression | high plasmid dose saturates splicing factors | same plasmid mass across constructs, low dose, three plasmid masses for the wild type |
| cell-type-specific splicing | one host cell cannot separate cell type from construct | a second host cell of a different lineage, chosen by the laboratory and written down before the run |
| endogenous WWOX co-amplified | host transcript mimics a normal band | vector-anchored reverse primer for minigenes; for the endogenous arm report that every band is endogenous |
| a 2-nt cryptic product co-migrates with normal | "single normal band" | fragment analysis at single-nucleotide resolution; Sanger of every band, reading the trace at the junction |
| frameshift product read as a protein | a skipped product with a stop at codon 138 is an RNA result, not evidence for a 137-residue protein | report RNA only; no protein inference from this experiment |
| PCR bias | the shorter skipped product amplifies better | fewest cycles in the linear range, three independent RNA preparations per condition, quantify peak areas, include a mixing control (known ratios of the two products) |

How to read a frameshift product: a skipped exon 5 gives a stop immediately after codon 137 (TAA at codon 138), more than 500 nt upstream of the last exon-exon junction (535 nt for the skipped product, from the CDS), so the transcript is expected to be an NMD target; the amount seen in steady state is a lower bound of what is produced, and an NMD block is the arm that estimates it. Any readthrough or suppression of that stop would continue in a shifted frame and cannot restore the wild-type protein: the skipped product is not a transcript whose single early stop could be read through to restore the normal protein.

## 9. Optional follow-on on the same bench (not part of the requested RNA readout): matched expression of the protein variants

Cells already transfected for the RNA readout can serve the protein readout in parallel, each condition in its own well: cDNA expression constructs (no introns, so no splicing) for wild type, G137E, Q230P, P252A and P282A with the same tag, promoter and host, read as total protein, soluble fraction and a denaturing-recovered pellet fraction, with the degradation-route arms (proteasome, lysosome, chaperone-mediated autophagy (CMA) depletion) planned in a separate protein panel that is not part of this document. A WWOX-null host (section 6) removes the endogenous background that the antibody would otherwise read. Statement of what is discriminated and what only shares the preparation: the RNA outcome discriminates whether G137E is a splice lesion or a missense protein; the G137E cDNA arm is read only if the RNA is normal, and even then its abundance does not test the splicing question (investigated in the same preparation, not a shared test).

## 10. What to send back

Raw gel or fragment-analysis traces and the Sanger files for every band; peak areas with the number of independent RNA preparations; the vector map and the exact insert sequences; the host cells and passage; the cycle numbers; the outcome for each control, including any control that failed; and a one-line statement of which outcome of section 3 was observed. A failed control makes the variant result uninterpretable and should be reported as such.

## 11. Provenance and limits

Sequences: Ensembl REST, transcript ENST00000566780 (plus strand, GRCh38), exons, coding sequence and genomic segments, 2026-12-02; the held exon table (ClinVar-derived, NM_016373.4) was reproduced exactly. Computations: `receipts/` (stdlib scripts; run with `python3 -I`). The blind recompute (`delegate_blind/`) reproduced the amplicon sizes and the stop codons. Limits: amplicon sizes are for the coding sequence only (untranslated regions not modelled); primer specificity against the transcriptome was not run; Tm is approximate; NMD status is the 50-55 nt rule, not a measurement; the minigene vector map was not read.

## 12. Dated lines (history kept; the body above is the current text)

- 2026-12-02 (ADV-374, cold read by a fresh delegate given only this document; classification in `adv374_cold_read_sci_20261202/CLASSIFICATION.tsv`). Text repairs only, no scientific content changed: (a) reading note added before section 0 (NMD, M1 and M2, "held", internal labels, SpliceAI and NNSplice, `avHet`, which parts are required and which optional); (b) section 1 heading: states that the table shows exons 3 to 8; (c) section 2, intron-4 row: the eight cryptic AGs listed by insertion length (66, 82, 100, 145, 185, 188, 195, 227 nt; only 66 and 195 keep the frame); old text named only "66-nt and 195-nt" and read as if 195 nt were the far end of the range, which is 227 nt (455 in pair A); (d) section 2, new scope paragraph: the sizes are for the endogenous transcript, minigene sizes need the vector map; (e) section 3: "216-226 range" replaced by 226 (the 216 was the value of the nominal pre-sequence layout, pair A 218 minus 2, not of the real primers: a stale number); (f) section 4, "Minimum" sentence: names a pair that spans exon 5 with one vector primer for the minigene arm and keeps pair A for the endogenous arm; options 3 to 5 marked optional; (g) section 5, row label "same acceptor" replaced by "loss of the acceptor of exon 5 itself"; (h) section 8: "named in advance" replaced by "chosen by the laboratory and written down before the run"; "point-nonsense-like target" replaced by a plain phrase; (i) section 9 marked optional, CMA expanded, "held panel" replaced. Not repaired because it needs a measurement or a decision, not text: the vector-anchored primers and minigene product sizes (design gap G1 of the ADV-374 result file). Everything else the delegate raised is a laboratory choice (reagents, vendors, cell lines, cycle numbers) or not a defect.

