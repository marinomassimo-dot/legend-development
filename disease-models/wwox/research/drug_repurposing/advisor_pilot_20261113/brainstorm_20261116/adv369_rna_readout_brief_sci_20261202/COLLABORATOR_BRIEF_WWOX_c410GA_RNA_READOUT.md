# Measurement brief: the RNA outcome of the WWOX variant class c.410G>A (p.Gly137Glu)

Hypothesis level. Prepared 2026-12-02 from public sequence and public catalogues only. This is a design for a bench experiment on a variant class defined in the literature; it contains no individual-level information, needs no patient material, and is not medical advice. No drug, dose or concentration is specified anywhere. Primers below are worked examples that were not ordered and were not checked against the whole transcriptome; the executing laboratory should run its own primer and specificity checks.

Reading note (2026-12-02, section 12): NMD means nonsense-mediated decay, the cell's degradation of transcripts with an early stop codon. M1 and M2 are the two minigene constructs defined in section 4. "Held" means in the possession of the programme that wrote this brief; the sources are named so that you can check them, and none is needed to run the experiment. Internal labels (ADV-368, `receipts/`, the predictions file, the held ClinVar export and exon table) are not part of this document and you do not have them. SpliceAI and BDGP/NNSplice are public splice-site prediction programs (a score near 0 means no predicted change; the NNSplice numbers are site-strength scores). `avHet` is the average heterozygosity of a variant and `snp151Common` a UCSC genome browser track of common variants. Sections 3, 4 (options 1 and 2), 5 and 8 are the requested RNA readout; options 3 to 5 of section 4 and the whole of section 9 are optional extensions.

Reading note 2 (2026-12-03, ADV-400, for sections 13 to 15). *Gateway, attB, attP, BP reaction, ccdB:* the reporter vector takes the insert by site-specific recombination (no restriction digestion); the insert is amplified with an attB site on each primer and recombined into a vector that carries attP sites (a BP reaction); ccdB is the vector's lethal gene that is removed when the insert goes in. *V* is the size of the RT-PCR product when no insert exon is included, that is, the two vector exons joined (222 nt for pair V1, 109 nt for pair V2). *f* is the fraction of the counted products that is not the normal product; *delta* is f of a variant preparation minus the mean f of the wild-type preparations; *L* is the detection floor of section 14.1 and has nothing to do with the long primer pair L of section 2. *NORMAL, ABERRANT, PARTIAL, COMPLETE, UNDECIDED* are the names of calls of section 14.1: NORMAL means no excess of non-normal product at or above the floor, not that normal splicing is proved; ABERRANT is PARTIAL or COMPLETE. *Release* means only that the optional protein follow-on of section 9 may start. The *2-nt size standard* of 14.3 is a pair of cloned spliced products that differ by 2 nt, not a size ladder. *Q230P, P252A and P282A* are other published missense variants of the same gene, used only in the optional section 9. Every file named `receipts/` in this document stays with the programme; what you need to order and run (primers, insert coordinates, the control exons, the counts) is printed in sections 7 and 15.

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

Reading note (ADV-400): the sizes quoted in sections 2, 3 and 5 (121, 360, 378, 226 and so on) are those of the endogenous transcript. For a minigene read the sizes of section 13.5 (for pair V2 and M2': 484 normal, 377 exon 5 skipped, 482 for the acceptor at c.412, 395 exon 6 skipped), and read every "M2" as M2'. "Only the normal product" is the call NORMAL and "complete" is the call COMPLETE of section 14.1 (a normal excess below the floor L, up to 0.10, may remain); the table gives the biology, section 14.1 gives the numbers.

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

## 5. Controls (same bench, same transfection day, same capillary run as the construct they control; the whole plate is counted in section 15.2)

Reading note (ADV-400): the sizes named in this table (121, 378) are endogenous-arm sizes; for the minigene arm the same outcomes are, in pair V2 and M2', 377 for the exon 5 skipped product and 395 for the exon 6 skipped product (section 13.5, note f). "M2" reads as M2'. Controls that are required for a release are listed in section 14.1 item 6; the series, the sibling and the NMD control are optional extensions.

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

Raw gel or fragment-analysis traces and the Sanger files for every band; peak areas with the number of independent RNA preparations; the vector map and the exact insert sequences; the host cells and passage; the cycle numbers; the outcome for each control, including any control that failed; the dated lines of section 14 (thresholds, host, culture state) as written before the variant peaks were read, with their dates; and a one-line statement of which outcome of section 3 was observed. A failed control makes the variant result uninterpretable and should be reported as such.

## 11. Provenance and limits

Sequences: Ensembl REST, transcript ENST00000566780 (plus strand, GRCh38), exons, coding sequence and genomic segments, 2026-12-02; the held exon table (ClinVar-derived, NM_016373.4) was reproduced exactly. Computations: `receipts/` (stdlib scripts; run with `python3 -I`). The blind recompute (`delegate_blind/`) reproduced the amplicon sizes and the stop codons. Limits: amplicon sizes are for the coding sequence only (untranslated regions not modelled); primer specificity against the transcriptome was not run; Tm is approximate; NMD status is the 50-55 nt rule, not a measurement; the minigene vector map was not read.

## 12. Dated lines (history kept; the body above is the current text)

- 2026-12-02 (ADV-374, cold read by a fresh delegate given only this document; classification in `adv374_cold_read_sci_20261202/CLASSIFICATION.tsv`). Text repairs only, no scientific content changed: (a) reading note added before section 0 (NMD, M1 and M2, "held", internal labels, SpliceAI and NNSplice, `avHet`, which parts are required and which optional); (b) section 1 heading: states that the table shows exons 3 to 8; (c) section 2, intron-4 row: the eight cryptic AGs listed by insertion length (66, 82, 100, 145, 185, 188, 195, 227 nt; only 66 and 195 keep the frame); old text named only "66-nt and 195-nt" and read as if 195 nt were the far end of the range, which is 227 nt (455 in pair A); (d) section 2, new scope paragraph: the sizes are for the endogenous transcript, minigene sizes need the vector map; (e) section 3: "216-226 range" replaced by 226 (the 216 was the value of the nominal pre-sequence layout, pair A 218 minus 2, not of the real primers: a stale number); (f) section 4, "Minimum" sentence: names a pair that spans exon 5 with one vector primer for the minigene arm and keeps pair A for the endogenous arm; options 3 to 5 marked optional; (g) section 5, row label "same acceptor" replaced by "loss of the acceptor of exon 5 itself"; (h) section 8: "named in advance" replaced by "chosen by the laboratory and written down before the run"; "point-nonsense-like target" replaced by a plain phrase; (i) section 9 marked optional, CMA expanded, "held panel" replaced. Not repaired because it needs a measurement or a decision, not text: the vector-anchored primers and minigene product sizes (design gap G1 of the ADV-374 result file). Everything else the delegate raised is a laboratory choice (reagents, vendors, cell lines, cycle numbers) or not a defect.
- 2026-12-03 (ADV-376): section 13 added (vector-anchored primers, product sizes of the minigene arm, M2 replaced by M2' with intron 3 and intron 6 flanks, the 2-nt readout). Earlier text is kept; section 13 is current for the minigene arm.
- 2026-12-03 (ADV-391): section 14 added at the foot (a numeric rule for calling the partial outcome; a second, neural-lineage host required before a "normal" result releases the protein follow-on of section 9; a first-exonic-base control pair with published outcomes, a 2-nt size standard and a no-reverse-transcriptase lane). Earlier text is kept; where section 14 and the "Partial" row of section 3, the controls of section 5, the cell-type row of section 8 or section 9 disagree, section 14 is current.
- 2026-12-03 (ADV-400, cold read of sections 13 and 14 by a fresh delegate given only this document as it stood after ADV-391; classification in `adv400_rna_brief_cold_read_sci_20261203/CLASSIFICATION.tsv`). Text repairs: (a) reading note 2 before section 0 (Gateway terms, V, f, delta, L, the five calls, "release", the 2-nt size standard, the three protein variants, where the `receipts/` files stand); (b) reading notes at the head of sections 3 and 5 (sizes there are endogenous-arm sizes; "M2" reads as M2'; "only" and "complete" are the calls of 14.1); (c) section 13.1: the vector is recombined by a BP reaction (attP sites), and V is defined from primer positions; (d) section 13.2: the tailed primers are printed in section 15.4; (e) section 13.5 note (e): the M1 exception of note (c); (f) section 10: the dated lines of section 14 travel with the results; (g) new section 15: clarified readings of the calling rule (15.1), the count of the whole plate (15.2), an order of work (15.3), and the ordering tables with the exons of the two control variants (15.4). No outcome forecast is stated in this document, by design: the calling rules were fixed before any result and a reader of traces who holds an expectation reads them differently.
- 2026-12-03 (ADV-402, the two open design gaps G1 and G2 of ADV-400 read from open sources only; `adv402_rna_brief_g1_g2_sci_20261203/RESULT_ADV402_SCI_20261203.md`). Dated line only; the body is unchanged and the sections named below keep their text. (a) Vector sequence (section 13.1): not reached by any open route (NCBI nucleotide has no record under pSpliceExpress or Exontrap; the Addgene sequences page needs a login; the vector paper's text and the manufacturer's datasheet carry no sequence). V = 222 (V1) and V = 109 (V2) are therefore still derived, neither confirmed nor corrected; the arithmetic reproduces from the Ensembl rat Ins2 record. Added by the reading: the vector is the MoBiTec Exontrap vector (rat insulin exons) with a ccdB/CmR cassette put into its multiple cloning site; two open papers show an empty-vector band of about 200 bp and 235 bp on gels with primers not named in the text read (within about 30 nt of the native lengths, not a measurement of this vector); the paper's text states four G, the attB tail and 18 to 25 nt of insert sequence, as in 13.2, but not the insert orientation. Caution for pair V2: an exon-3 vector primer printed in two independent open papers differs from the Ensembl rat Ins2 sequence at cDNA 279 and 280, the last two 3' bases of the V2 reverse primer; whether the vector differs from the reference there or the printed primer tolerates two mismatches is not settled by the text; the sequence read of 15.3 step 1 and the V2 acceptance test with the V1 fallback of 15.1 item 11 are the places that settle it (V1 is published and matches exactly). (b) Second host (section 14.2): in the open full texts read, human SH-SY5Y gave minigene results of the same direction as HEK-class hosts in four rows (one a first-exonic-base variant, concordant in HEK293 and SH-SY5Y but not seen in a third human line, 1321N1) and the exon-trap vector pSPL3 has been used in SH-SY5Y in two papers; no record read uses pSpliceExpress or its parent pET-01 in SH-SY5Y or Neuro-2a; no numeric transfection efficiency appears in 12 full texts read; Neuro-2a with a human insert is mixed (one paper shows a different exclusion fraction for a human minigene in two mouse lines, two others show concordance including Neuro-2a); a NORMAL call in SH-SY5Y shows host concordance, not a neuron-type splicing programme. Host-dependent wild-type baselines and partial outcomes were found, which is consistent with the rule that each host is judged against its own wild type (14.1 item 2 and 15.1 item 9); no rule is changed.

## 13. Vector-anchored readout of the minigene arm (ADV-376, 2026-12-03; closes design gap G1 of the ADV-374 cold read; where this section and an earlier section disagree about the minigene arm, this section is current: the scope paragraph under section 2, the M2 row and the "Minimum" sentence of section 4, the endogenous-co-amplification row of section 8 and the last limit of section 11)

Numbers below come from `receipts/minigene_sizes.py` and `receipts/insert_primers.py` (folder `adv376_rna_minigene_primers_sci_20261203`, stdlib, run with `python3 -I`) and were recomputed blind by an independent reader from the sequences and rules only (all product sizes and the AG lists reproduced; `delegate_blind/`).

### 13.1 What was read about the vector, and what was not

- Public catalogue page of Addgene plasmid 32485 "pSpliceExpress" (page and its three public map images read 2026-12-03): a Gateway vector (the catalogue page calls it a destination vector), 6,920 bp on the full map, with attP1, attP2, ccdB, chloramphenicol-resistance and ampicillin-resistance features (because it carries attP sites the insert goes in by a BP reaction with attB-tailed PCR products, as in the vector paper below; do not plan an LR reaction with an entry clone unless the vector file shows otherwise). **The map does not annotate the two vector exons.** The full-sequence and partial-sequence files need a login; they were **not downloaded**, so the vector nucleotide sequence has not been read. Whoever orders the plasmid should read that file and check the assumption stated below.
- The vector paper (Kishore S, Khanna A, Stamm S, Gene 2008; PMID 18930792; PMC2821805; DOI 10.1016/j.gene.2008.09.021): the vector is a Gateway cassette (ccdB and chloramphenicol resistance) placed in the intron between two constitutively spliced rat insulin exons of the Exontrap backbone; the insert is made by PCR with 5' tails (four G, the 25-nt attB1 site on the forward primer or attB2 on the reverse primer, then 18 to 25 nt of insert-specific sequence) and recombined by BP reaction; fragments up to about 4,000 nt recombine efficiently; RT-PCR is done across the two insulin exons. A 2021 review of the vector pair (PMID 34068052; PMC8152502; DOI 10.3390/ijms22105154) names them as exons 2 and 3 of rat insulin 2.
- A published RT-PCR primer pair in the vector exons, used in 293T cells (Payer LM et al., Nucleic Acids Res 2019; PMID 30418605; PMC6326789; DOI 10.1093/nar/gky1086; methods, "primers binding within the rat insulin exons"): V1 below. Another user paper (KRAS exon reporters, PMC11974705) says its vector primers are in a supplementary table that was not reachable; not used.
- **Assumption, stated once:** the two vector exons are intact copies of rat Ins2 exons 2 (201 nt) and 3 (202 nt) from the primer sites to their joint (the numbers 201 and 202 are not used in any size below: the sizes follow from the primer positions in the rat cDNA, V1 139-360 and V2 192-300, so V = 360 - 139 + 1 = 222 and 300 - 192 + 1 = 109, each counted from the 5' end of one primer to the 5' end of the other; "nt before the joint" in 13.4 is counted from the 3' end of the primer) (Ensembl transcript ENSRNOT00000027656, GRCr8; both V1 primers match it exactly and each exactly once). If the vector exons are trimmed or edited, every size below shifts by the same constant V; the tables are written as V plus the insert-exon nt for that reason.

### 13.2 Cloning route (hypothesis-level design; nothing ordered)

BP recombination as in the paper. Gene-specific parts (the first and last 24 nt of each insert, Tm 51 to 64 C, not balanced: the laboratory may lengthen them) and the full tailed primers are printed in section 15.4 (not in a file you need); attB1 (forward tail) `ACAAGTTTGTACAAAAAAGCAGGCT`, attB2 (reverse tail, primer orientation) `ACCACTTTGTACAAGAAAGCTGGGT`, each preceded by GGGG (public Gateway site sequences, checked in two independent public sources; the paper's own Table 1 was not in the text read). The plus strand of the insert is read from the vector exon 2 into the vector exon 3 (attB1 on the forward primer, as in the paper); confirm the orientation on the vector file, and by Sanger across the insert junctions of the clone. The variant, the series and the controls are made by mutagenesis of the insert before recombination (method: the laboratory's). The recombination sites then lie in the vector intron next to the insert, 150 to 250 nt from the outer splice signals of this design (the paper's equivalence test used inserts whose sites lay more than 500 nt away; no claim is made here that shorter spacing is neutral, and the wild-type construct beside every variant is the check).

### 13.3 A second design gap found while reading the vector (G1b): M2 as written has no acceptor for exon 4 and no donor for exon 6

In the reporter the insert sits between the vector's own exon donor and acceptor, so an insert exon is spliced only if it carries its own acceptor (upstream) and donor (downstream). M2 of section 4 starts at the first base of exon 4 (`CCATATAAATAAAAGAACCA`, with no intron-3 acceptor in front of it) and ends at the last base of exon 6 (`GCATTCAAGGCCAAGAATGT`, with no intron-6 donor behind it). Exons 4 and 6 are therefore not testable as spliced exons in M2 as written, and the "exons 4+5+6" normal product is not a prediction for it. Repair: **M2'** = last 250 nt of intron 3 (GRCh38 chr16:78,114,726-78,114,975) + M2 + first 150 nt of intron 6 (78,386,949-78,387,098); insert 1,575 nt. M1 (exon 5 alone, 607 nt) already carries 250 nt of intron 4 before and 250 nt of intron 5 after exon 5 and is unchanged. The exon 8 backbone control carries 250 nt of intron 7 and 250 nt of intron 8 (765 nt) and is unchanged. Every earlier use of "M2" in this brief should be read as M2'. Not verified by experiment: that the added flanks are sufficient for exons 4 and 6 to be recognised; the wild-type M2' must show the normal product (a failed wild type invalidates the run, section 5).

### 13.4 Vector-anchored primer pairs (neither can amplify the host's WWOX transcript)

Both primers of a pair lie in the vector exons, one in each, so the product of any construct is V + the insert-exon nt spliced between them; no primer lies in WWOX. Positions are in the cDNA of rat Ins2 (ENSRNOT00000027656); sites are unique in it.

| Pair | Forward (exon 2) | Reverse (exon 3, as ordered) | Tm F / R | V (insulin exons joined, no insert exon) | Status |
|---|---|---|---|---|---|
| V1 | `CAGCACCTTTGTGGTTCTCA` (cDNA 139-158, 86 nt before the joint) | `AGAGCAGATGCTGGTGCAG` (342-360, 97 nt after the joint) | 54.7 / 56.6 C | **222 nt** | published pair (above); used in 293T cells |
| V2 | `GCGTGGATTCTTCTACACACCCAT` (192-215, 29 nt before) | `TGCCAAGGTCTGAAGGTCACCT` (279-300, 34 nt after) | 58.9 / 59.6 C | **109 nt** | designed here; not published, not tested; chosen to give a short amplicon near the joint |

Specificity (ungapped scan, both strands, 30 Ensembl human WWOX transcript cDNAs and 6 human INS transcript cDNAs, 2026-12-03; minimum mismatches of the full primer over every placement): WWOX 6 / 5 (V1 F / R) and 9 / 7 (V2 F / R); INS 5 / 2 (V1 F / R) and 4 / 6 (V2 F / R). The V1 reverse primer lies within 2 mismatches of human insulin (9 exact bases at its 3' end), so a host that expresses insulin could give a product; the host's insulin expression was not checked. Controls that settle it: RT-PCR of mock-transfected cells (expected no product) and a no-reverse-transcriptase reaction of every sample. No genome-wide or transcriptome-wide specificity search was run; the laboratory runs its own.

### 13.5 Expected RT-PCR products of the reporter arm (nt of spliced cDNA, from one primer 5' end to the other primer 5' end)

M1 (exon 5 alone; the normal product carries 107 insert-exon nt):

| Outcome | V1 (published) | V2 (short) |
|---|---|---|
| normal | 329 | 216 |
| exon 5 skipped (all 107 nt) | 222 | 109 |
| cryptic acceptor c.412 (AG at c.410-411, 2 nt lost) [variant-made AG] | 327 | 214 |
| cryptic acceptor c.427 (AG at c.425-426, 17 nt lost) | 312 | 199 |
| cryptic acceptor c.468 (AG at c.466-467, 58 nt lost) | 271 | 158 |
| cryptic acceptor c.480 (AG at c.478-479, 70 nt lost) | 259 | 146 |
| cryptic acceptor c.486 (AG at c.484-485, 76 nt lost) | 253 | 140 |
| cryptic acceptor c.491 (AG at c.489-490, 81 nt lost) | 248 | 135 |
| cryptic acceptor c.494 (AG at c.492-493, 84 nt lost) | 245 | 132 |
| cryptic acceptor c.509 (AG at c.507-508, 99 nt lost) | 230 | 117 |
| cryptic acceptor c.512 (AG at c.510-511, 102 nt lost) | 227 | 114 |
| intron-4 acceptor, +66 nt | 395 | 282 |
| intron-4 acceptor, +82 nt | 411 | 298 |
| intron-4 acceptor, +100 nt | 429 | 316 |
| intron-4 acceptor, +145 nt | 474 | 361 |
| intron-4 acceptor, +185 nt | 514 | 401 |
| intron-4 acceptor, +188 nt | 517 | 404 |
| intron-4 acceptor, +195 nt | 524 | 411 |
| intron-4 acceptor, +227 nt | 556 | 443 |

M2' (exons 4, 5 and 6 with native flanks):

| Outcome | V1 (published) | V2 (short) |
|---|---|---|
| normal (exons 4+5+6) | 597 | 484 |
| exon 5 skipped (all 107 nt) | 490 | 377 |
| cryptic acceptor c.412 (AG at c.410-411, 2 nt lost) [variant-made AG] | 595 | 482 |
| cryptic acceptor c.427 (AG at c.425-426, 17 nt lost) | 580 | 467 |
| cryptic acceptor c.468 (AG at c.466-467, 58 nt lost) | 539 | 426 |
| cryptic acceptor c.480 (AG at c.478-479, 70 nt lost) | 527 | 414 |
| cryptic acceptor c.486 (AG at c.484-485, 76 nt lost) | 521 | 408 |
| cryptic acceptor c.491 (AG at c.489-490, 81 nt lost) | 516 | 403 |
| cryptic acceptor c.494 (AG at c.492-493, 84 nt lost) | 513 | 400 |
| cryptic acceptor c.509 (AG at c.507-508, 99 nt lost) | 498 | 385 |
| cryptic acceptor c.512 (AG at c.510-511, 102 nt lost) | 495 | 382 |
| intron-4 acceptor, +66 nt | 663 | 550 |
| intron-4 acceptor, +82 nt | 679 | 566 |
| intron-4 acceptor, +100 nt | 697 | 584 |
| intron-4 acceptor, +145 nt | 742 | 629 |
| intron-4 acceptor, +185 nt | 782 | 669 |
| intron-4 acceptor, +188 nt | 785 | 672 |
| intron-4 acceptor, +195 nt | 792 | 679 |
| intron-4 acceptor, +227 nt | 824 | 711 |
| exon 4 skipped | 418 | 305 |
| exon 6 skipped | 508 | 395 |
| exons 4+5 skipped | 311 | 198 |
| exons 5+6 skipped | 401 | 288 |
| exons 4+6 skipped (exon 5 only) | 329 | 216 |
| exons 4+5+6 skipped (insulin exons only) | 222 | 109 |

Exon 8 backbone control (S318L construct and its wild type):

| Outcome | V1 (published) | V2 (short) |
|---|---|---|
| normal (exon 8) | 487 | 374 |
| exon 8 skipped (insulin exons only) | 222 | 109 |

Notes. (a) The nine AG dinucleotides inside the mutant exon 5 are all listed (an earlier section named three); "cryptic acceptor c.N" means exon 5 would begin at c.N, the base after the AG. Which AG is used is not predicted. (b) The eight intron-4 AGs are those upstream of the canonical acceptor AG; their added lengths equal the section 2 list (66, 82, 100, 145, 185, 188, 195, 227 nt). (c) For M1, exon 5 skipped gives the size V, which is also the band of "no insert exon included"; in M1 the two cannot be told apart, in M2' they can (exon 5 skipped alone is V + 268). (d) The sizes of the endogenous arm (pairs A, B, L of section 2) are unchanged. (e) The smallest difference between two distinct outcomes in any construct is 2 nt (the acceptor at c.412 against the normal product); no two distinct outcomes in one construct share a size, except in M1, where "exon 5 skipped" and "no insert exon included" are one product (note c). (f) Positive controls of section 5 read in M2': donor loss of exon 5 gives the exon 5 skipped size (V1 490, V2 377); exon 6 skipping gives V1 508, V2 395.

### 13.6 Which readout separates the 2-nt cryptic product

The 2-nt product (c.412) is 595 against 597 (V1) or 482 against 484 (V2) in M2', and 327 against 329 or 214 against 216 in M1. This cannot be resolved on an agarose gel and is not reliably resolved on an ordinary polyacrylamide gel. The readout that separates it is **capillary fragment analysis of a fluorescently labelled primer (either primer of the pair) against an internal size standard, at single-nucleotide resolution, plus Sanger sequencing of every band**: peaks 2 nt apart are expected as two peaks; in Sanger of a band that mixes the two, the trace is single up to the junction (c.409 in M2'; the last base of the vector exon 2 in M1) and mixed after it. Prefer pair V2 for this: the same 2-nt difference sits in a product about 110 nt shorter (482 and 484 instead of 595 and 597), where single-nucleotide sizing is more dependable; this is an expectation of the method, not a result, and V2 has not been tested. Expect the polymerase's one-base A-addition to shift both products equally: read the 2-nt difference between the peaks, not the absolute size; run the wild-type construct and an equimolar mix of the two PCR products as size controls. Report the peak areas of each product with the number of independent RNA preparations, as in section 8.

### 13.7 Limits of this section

The vector sequence file was not read (login) and the vector exons are taken as intact rat Ins2 exons (13.1); V2 is untested; the specificity check is transcript-level only; the insert primers have not been ordered or checked; whether the flanks of M2' suffice for exons 4 and 6 is untested; no AG is predicted to be used; the minigene cannot test nonsense-mediated decay (section 8). The earlier statement of section 11, "the minigene vector map was not read", now reads: the public map image was read and does not annotate the vector exons; the sequence file was not read.

## 14. Rules to write down before the run (ADV-391, 2026-12-03, repaired after a cold read the same day; where this section and the "Partial" row or the last row of section 3, the control table of section 5, the cell-type row of section 8 or section 9 disagree, this section is current; for the points named in section 15.1 the readings of section 15.1 are current)

Every number below is a stated choice, not a measurement: no replicate spread exists for this assay. Each can be changed only by a dated line written before the variant peaks of that run are read. This section adds rules and controls on the same plate; it adds no other experiment. It names no drug and no amount of any drug. All fractions are rounded to two decimals before any comparison.

### 14.1 What counts as an aberrant or a partial outcome

Terms. An *independent preparation* is a separate well, transfected, harvested, reverse-transcribed and amplified separately; plasmid for the preparations comes from at least two independent, insert-sequenced clones per construct, used in turn. The rule is applied separately to each construct (M1, M2') in each host, with pair V2 and one fluorescently labelled primer (section 13.6); only vector-primed spliced products inside the size range of the standard count, and any band that also appears in the mock or no-template lane is excluded. For one construct, host and preparation, *f* is the sum of the peak areas of every product other than the normal one divided by the sum of the peak areas of all counted products. Replicate unit: independent preparation; the insert is human, the host species is as written down (14.2). Δ of a variant preparation is its f minus the mean f of the wild-type preparations of the same construct, host and round.

Correction of f: the skipped product is shorter by 107 nt and amplifies better (section 8). A second mixing series (normal against exon-5-skipped product, 0.05, 0.10, 0.25, 0.50 and 0.90 skipped by amplicon mass, pair V2, M2': 484 and 377 nt) gives a curve of observed against known fraction; f of the skipped product is read through it. Products of other sizes (cryptic acceptors, longer intron-derived products) are not corrected and are flagged as uncorrected; the 2-nt pair of 14.3 needs no correction (the sizes differ by 2 nt).

1. **Detection floor L (per construct and host, fixed before the variant peaks are read and frozen for any extension to six preparations).** L is the largest of: 0.05 (a stated choice); the smallest level of the 14.3 series that is seen in all three runs of the series, where "seen" means a peak of at least three times the height of the highest peak in the no-template lane in the same window; and twice the range of f over the wild-type preparations of the first round of three.
2. **Fitness.** If L is above 0.10, or any wild-type preparation has f of 0.10 or more, the run cannot release a NORMAL call (section 3, last row: a wild type with aberrant products cannot be read); ABERRANT calls remain possible and are reported with the reason.
3. **A preparation is positive if Δ is at least L.** A preparation with no counted product above the highest peak of the no-template lane has failed; it is reported and replaced, never counted.
4. **Calls over three preparations.** NORMAL: no preparation positive, and Sanger sequencing of the dominant band shows c.409-c.410-c.411 intact (section 3). ABERRANT: two or three positive. UNDECIDED: exactly one positive; run three more (six in all) and then call ABERRANT if three or more are positive, NORMAL if one or none (with the Sanger condition), else UNDECIDED, reported as such. An ABERRANT call is PARTIAL when the median f of the positive preparations is below 1 minus L, COMPLETE when it is 1 minus L or more. Every preparation's f, Δ and the range are reported; a consistent Δ between 0.03 and L is reported as a small excess below the calling floor and is not called aberrant.
5. **What a call releases.** Only NORMAL for every construct run, in both hosts of 14.2, with every control below passed, releases the missense follow-on of section 9. NORMAL in one host and anything else in the other releases nothing and is reported as host-dependent. PARTIAL, COMPLETE and UNDECIDED release nothing by themselves; the ratio and its spread are reported (section 8) and the next step is not decided by this brief. Wild type at 0.05 to below 0.10 is reported as it is and the variant is called against L.
6. **Controls that must pass for a release.** The wild-type construct shows the normal product as the dominant one (f below 0.10); the three positive controls and the negative control of section 5 are called as expected by this section (positives ABERRANT, negative NORMAL); the two first-exonic-base controls of 14.3 item 1 are called as stated there; the 2-nt series resolves the 0.25 level as two peaks and L is at most 0.10 (item 2); the no-reverse-transcriptase, mock-transfected and no-template lanes carry no counted product.

### 14.2 A second host of neural lineage before "normal" releases anything

A "normal" result needs two hosts: the first is HEK293T (section 6) unless another is written down; the second must be of neural lineage, human if possible, written down before the run together with the culture state (undifferentiated or differentiated), passage and date. Candidates verified in a public catalogue on 2026-12-03:

| Candidate | Catalogue record (Cellosaurus API, 2026-12-03) | Species | Source tissue term | Supplier numbers in the record |
|---|---|---|---|---|
| SH-SY5Y | CVCL_0019 | human | neuroblastoma | ATCC CRL-2266; DSMZ ACC-209; ECACC 94030304 |
| Neuro-2a | CVCL_0470 | mouse | mouse neuroblastoma | ATCC CCL-131; DSMZ ACC-148; ECACC 89121404 |

SH-SY5Y is the preferred second host because the insert is human. A minigene or splicing reporter transfected into SH-SY5Y is described in the abstracts of five papers returned by PubMed on 2026-12-03 for `SH-SY5Y minigene splicing` (5 records): PMID 18065781 (an LDLR exon 12 minigene, allele effect on inclusion), PMID 16230627 (a tau minigene, RT-PCR), PMID 37108583 (AGRN minigenes), PMID 23648111 (a Bim minigene), PMID 30606728 (SULT4A1 minigene splicing assay). Neuro-2a is allowed if SH-SY5Y cannot be used, with the species change written down. Not verified here: that constructs made with the vector of section 13 transfect and splice in either line; that either line is available from a supplier today; that the culture state used carries a neuron-type splicing programme; the WWOX RNA level of either line (the Human Protein Atlas record of 2026-12-03 says "detected in all" cell lines and gives no per-line value in the fields read), so vector-anchored primers stay required. "Neural lineage" here means the catalogue's tissue term, not a measured splicing programme.

### 14.3 Controls added to the plate

1. **First-exonic-base control pair with published outcomes.** Two variants of the human gene COL4A5 (reference transcript NM_000495.5), each the first base of its exon, from a published minigene study (Zhang et al. 2024, PMID 38400605): c.2918G>A, aberrant (partial exon skipping in the paper; SpliceAI maximum delta score 0.07; NNSplice acceptor score 0.65 wild type, 0.34 mutant) and c.3017G>T, no change (SpliceAI 0.05; NNSplice 0.89 and 0.49). Build each, with its wild-type counterpart, as the exon with 250 nt of flanking intron each side in the same vector, as the exon 8 control of section 5; the exon boundaries come from the reference transcript record read by the laboratory (not computed here), so the product sizes are V plus the exon length (section 13.4). Their outcomes were measured in the paper's own minigene and cells, not in this vector and host: the expectation is the same direction, not the same fraction. **Pass criterion: c.2918G>A is called ABERRANT (PARTIAL expected) and c.3017G>T is called NORMAL under 14.1; if the aberrant control is not called ABERRANT in a host, that host cannot release a "normal" for c.410G>A and the result is reported as such.** This pair is also the check of the calling rule on a published partial outcome.
2. **A 2-nt size standard and its series.** Two spliced products made as cloned spliced-form inserts (plasmid or synthetic fragment, concentration measured by the laboratory's fluorometric or equivalent DNA assay): the normal one and the same with the first two bases of exon 5 removed (the product of an acceptor at c.412, section 13.5: 216 and 214 in M1 and 484 and 482 in M2', pair V2; 329 and 327, 597 and 595 for pair V1). Mixed by amplicon mass so that the shorter product is 0.05, 0.10, 0.25 and 0.50 of the total; three technical repeats of each mixture, amplified with the same labelled primer. The series is run on a capillary run before the variant preparations are read (it fixes L, item 1 of 14.1) and the 0.10 mixture is run again in the sample run as a check. It shows whether two peaks 2 nt apart are resolved.
3. **No-reverse-transcriptase lane and mock-transfected lane for every sample**, carried through RT-PCR, and a no-template (water) lane per run.

### 14.4 Limits of this section

No wet result; every threshold is an untested choice; the second host is a lineage claim from a catalogue; the control pair is from one gene and one paper, with outcomes measured in other conditions, and its constructs need exon coordinates the laboratory reads from the reference transcript; whether the vector and flanks of section 13 let the control exons splice is untested; the correction curve of 14.1 is defined for the skipped product only. A prior for the outcome from public massively parallel splicing datasets is not part of this section.

## 15. Readings of the calling rule, the count of the whole plate, an order of work, and the ordering tables (ADV-400, 2026-12-03, after a receiver-style cold read of sections 13 and 14; where this section and section 14 disagree about a point named here, this section is current)

Every choice below is a stated, untested choice made so that two laboratories apply section 14 to the same traces and reach the same call. Each can be changed only by a dated line written before the variant peaks of that run are read (section 14).

### 15.1 Readings of section 14.1 and 14.3

1. **Rounding.** Compute every f in decimal arithmetic (not binary floating point) and round it half-up to two decimals. The mean wild-type f is formed from those rounded values and is not rounded again; delta is the rounded f of the variant preparation minus that mean; a preparation is positive if delta is at least L, compared without further rounding. L is the largest of 0.05, the series level of item 3 of this list and twice the range of the rounded wild-type f; 1 minus L is exact. Example: wild type 0.02, 0.04, 0.04 (mean 0.0333) and variant 0.08 give delta 0.0467, below a floor of 0.05, so the preparation is not positive.
2. **Counted product, failed preparation.** A product is counted if its peak is at least three times the highest peak of the no-template lane in the same size window. This one test serves for "seen" in item 1, for "counted" in the definition of f and for "failed" in item 3 (a preparation with no counted product has failed and is replaced).
3. **The series that sets L.** The 2-nt series (14.3 item 2) is run once per construct size set (M1: 216 and 214; M2': 484 and 482 for pair V2) with the labelled primer, three technical repeats per mixture, in three runs; its result serves both hosts. "Seen" is a counted product at the 2-nt size (item 2 above) whether or not it is resolved from the main peak; "resolved" (14.1 item 6) means two separate peaks. L is formed per construct and host, because the wild-type range belongs to the host. The floor derived from the hardest case (a product 2 nt from the normal peak) is applied to every product; it is conservative for products that separate fully.
4. **Round.** A round is three variant preparations with its own three wild-type preparations of the same construct, host, transfection day and capillary run. In the extension to six preparations the three new variant preparations are paired with three new wild-type preparations and delta uses the mean wild type of its own round; L stays frozen. "Every wild-type preparation has f below 0.10" is the one test of item 2 and item 6.
5. **Extension.** It is made only after exactly one positive of three. Two or three positives of three are ABERRANT without extension; after an extension three or more positives of six are ABERRANT, one or none are NORMAL (with the Sanger condition), two are UNDECIDED and are reported with every f. This asymmetry is a stated choice and has not been tested.
6. **Correction of f.** A curve (the five mixtures of 14.1, three technical repeats each, observed against known skipped fraction) is made for each construct whose result can be PARTIAL or COMPLETE by a skipped product: M1 (216 and 109), M2' (484 and 377) and the exon 34 control (208 and 109); the skipped form of M1 and of the exon 34 control is the vector-exon product alone (V, 109 nt for V2). Let N, S and O be the peak areas of the normal product, of the product lacking the whole test exon, and of every other counted product. Let s_obs = S/(N+S) and let s_true be the curve value for s_obs. Then f = (s_true x (N+S) + O) / (N+S+O); O is not corrected and is flagged. For a construct without a curve (the exon 8 control, the exon 35 control) f is computed from the raw areas and labelled UNCORRECTED: an uncorrected NORMAL call stands (raw f overstates the shorter product); an uncorrected ABERRANT call is reported as "by raw areas" and carries no PARTIAL or COMPLETE label.
7. **Unresolved 2-nt peaks.** If the 0.25 level of the series is not resolved as two peaks (14.1 item 6), the run cannot release NORMAL; ABERRANT calls from other products remain; the 2-nt area is then added to the normal peak and the Sanger trace of the band is reported.
8. **What PARTIAL and COMPLETE do not say.** They state the size of the non-normal fraction, not its kind. Report beside every call the identity and fraction of each product (exon skipped, the 2-nt product, other acceptors, intron-derived).
9. **Controls.** "Called ABERRANT" means PARTIAL or COMPLETE. The three positive controls of section 5 must be called ABERRANT; the outcome of c.410-2A>G has never been measured, and if it is not called ABERRANT the minigene cannot see acceptor loss, that control fails and nothing is released (this is a finding about the construct, not about c.410G>A). The aberrant COL4A5 control (c.2918G>A) passes if called ABERRANT (PARTIAL or COMPLETE) and fails if called NORMAL or UNDECIDED; c.3017G>T passes if called NORMAL. Pass or fail is judged in each host separately.
10. **Constructs of the variant.** M1 and M2' are called separately. Release needs NORMAL in both, in both hosts. A difference between M1 and M2' in one host is reported as construct-dependent (section 4); it releases nothing.
11. **Pair V2 and its fallback.** V2 is untested. It is accepted if, with the wild-type M1 and M2' in the first host, it gives one dominant product of the expected size in all three wild-type preparations and no counted product in the mock, no-RT and no-template lanes. If not, pair V1 (published; sizes in 13.5, 14.3 and 15.4) replaces it for every construct of that host, and the series and curves are made again with V1, recorded in a dated line before any variant peak is read.
12. **Blanks.** One no-RT reaction per independent preparation (the same RNA, amplified without reverse transcriptase); one mock-transfected well per host and transfection day, taken through RT-PCR with and without RT; one no-template (water) reaction per PCR run. This replaces "for every sample" of 14.3 item 3.
13. **Spliced-form standards (14.3 item 2).** Each standard is a synthetic fragment or plasmid that carries the sequence of the whole spliced product from the forward primer site to the reverse primer site (vector-exon parts from the vector sequence file, insert-exon parts from the sequences in section 7 and 15.4), mixed by mass of DNA.

### 15.2 Counting the whole plate (from the rules as written; the core needed for a release)

| Group | Constructs | Count |
|---|---|---|
| M1 | wild type, c.410G>A | 2 |
| M2' | wild type, c.410G>A, c.516+1G>A, c.410-2A>G, c.517-2A>G | 5 |
| exon 8 backbone control | wild type, S318L (c.953C>T) | 2 |
| COL4A5 first-exonic-base pair (15.4) | exon 34 wild type and c.2918G>A; exon 35 wild type and c.3017G>T | 4 |
| **Core total** | | **13** |

Per host, 13 constructs x 3 independent preparations = 39; two hosts = **78 independent preparations**, from at least two sequenced clones per construct (26 clones). PCR reactions: 78 with RT, 78 without RT, at least 4 mock (2 hosts x with and without RT), plus one no-template per run: at least 160 capillary samples. Standards: 7 spliced-form templates (normal 216, 484 and 208; the 2-nt forms 214 and 482; the skipped forms 377 and 109); series 2 size sets x 4 levels x 3 repeats x 3 runs = 72 injections; curves 3 constructs x 5 levels x 3 repeats = 45 injections; the 0.10 mixture is repeated in each sample run. The number of capillary runs follows from the instrument's plate format (the samples fill at least two 96-well runs); the series and curves run first. Optional, not needed for a release: the series c.410G>T, c.410G>C, c.411G>T and the sibling c.406A>G in M2' (+4 constructs, +24 preparations at two hosts); the three plasmid masses of section 8 for the M2' wild type in the first host (+6 preparations); an extension to six (+3 variant and +3 wild-type preparations per construct and host called UNDECIDED). With two hosts the plan is large; the order below lets a laboratory stop after any step with an interpretable result.

### 15.3 Order of work

1. On receipt of the vector, read its sequence: confirm the two vector exons, the orientation, and that V is 222 (V1) and 109 (V2); if the laboratory can, transfect the empty vector and amplify with both pairs, which should give the "no insert exon" band (222, 109) and so serve as a size marker.
2. Clone M1, M2', the exon 8 control and the two COL4A5 exon inserts (15.4); make the variants and controls by mutagenesis; sequence two clones of each.
3. Build the 7 spliced-form standards; run the series and curves; fix L (14.1 item 1) and write it down. Accept or replace pair V2 (15.1 item 11) with the wild-type constructs and mock lanes in the first host.
4. Run round 1 of all 13 constructs in the first host, call each, check the controls (14.1 item 6).
5. Repeat in the second host (14.2). Extend any UNDECIDED construct (15.1 item 5).
6. Report as in section 10.

### 15.4 Ordering tables

**Insert primers (BP route; 4 G, then the 25-nt attB site, then 24 nt of insert; not ordered, not specificity-checked; Tm of the insert part only, by the model of section 2; lengthen the insert part if the laboratory wants a higher Tm).** attB1 on the forward primer, attB2 on the reverse primer, as in section 13.2; the insert is read in the plus-strand direction from vector exon 2 to vector exon 3; confirm the orientation on the vector file.

| Insert | Insert nt | Primer | Insert part 5' to 3' | Tm (C) | Full primer 5' to 3' |
|---|---|---|---|---|---|
| M1 | 607 | F | `GGGGCTGCCCTGTTCATGGTAAGA` | 62.4 | `GGGGACAAGTTTGTACAAAAAAGCAGGCTGGGGCTGCCCTGTTCATGGTAAGA` |
| M1 | 607 | R | `AGGAAGAAACATTCTCAAACCCCT` | 56.0 | `GGGGACCACTTTGTACAAGAAAGCTGGGTAGGAAGAAACATTCTCAAACCCCT` |
| M2' | 1,575 | F | `AGTTATTGTATGTTACAGCGTATG` | 51.2 | `GGGGACAAGTTTGTACAAAAAAGCAGGCTAGTTATTGTATGTTACAGCGTATG` |
| M2' | 1,575 | R | `GGTTCACCTTAACAGGGCCAATAT` | 56.7 | `GGGGACCACTTTGTACAAGAAAGCTGGGTGGTTCACCTTAACAGGGCCAATAT` |
| exon 8 control | 765 | F | `TTCCCGTGTACAGGCATGCCACCA` | 64.4 | `GGGGACAAGTTTGTACAAAAAAGCAGGCTTTCCCGTGTACAGGCATGCCACCA` |
| exon 8 control | 765 | R | `TAAGGACTTTCAGCCATACTTAAC` | 52.4 | `GGGGACCACTTTGTACAAGAAAGCTGGGTTAAGGACTTTCAGCCATACTTAAC` |
| COL4A5 exon 34 | 599 | F | `ATTGTAAGAAAATGAGGCCCAAAA` | 53.5 | `GGGGACAAGTTTGTACAAAAAAGCAGGCTATTGTAAGAAAATGAGGCCCAAAA` |
| COL4A5 exon 34 | 599 | R | `TGTGTATACCCTGCTGCCACAAAA` | 58.7 | `GGGGACCACTTTGTACAAGAAAGCTGGGTTGTGTATACCCTGCTGCCACAAAA` |
| COL4A5 exon 35 | 590 | F | `AACAAGGTGTTCTGGTAACTTTTT` | 53.3 | `GGGGACAAGTTTGTACAAAAAAGCAGGCTAACAAGGTGTTCTGGTAACTTTTT` |
| COL4A5 exon 35 | 590 | R | `GAAGTTTAAATAAAAGGGGGTATA` | 48.4 | `GGGGACCACTTTGTACAAGAAAGCTGGGTGAAGTTTAAATAAAAGGGGGTATA` |

The COL4A5 exon 35 reverse insert part has a low Tm (48.4 C); extend it by a few bases.

**The two COL4A5 control exons (GRCh38, chrX, plus strand; read from the public Ensembl record of transcript ENST00000328300, version 11, on 2026-12-03, with c. numbering counted from the A of the ATG of that record).** Both control variants are the first base of their exon in that record, which supports, and does not by itself prove, that its numbering is that of the reference NM_000495.5 of 14.3: check c.2918 and c.3017 against your own copy of NM_000495.5 before ordering.

| Exon | c. span | Exon nt | Exon chrX | Insert (exon with 250 nt of intron each side) | Insert nt | Intron end before the exon / exon start / exon end / intron start after |
|---|---|---|---|---|---|---|
| 34 | c.2918-c.3016 | 99 | 108,624,236-108,624,334 | 108,623,986-108,624,584 | 599 | AG / `GTATAC` / AG / GT |
| 35 | c.3017-c.3106 | 90 | 108,625,705-108,625,794 | 108,625,455-108,626,044 | 590 | AG / `GTCCCA` / AG / GT |

RT-PCR products of the control constructs (V plus the exon length; the skipped form is V alone): exon 34, pair V2 208 (normal) and 109 (skipped), pair V1 321 and 222; exon 35, pair V2 199 and 109, pair V1 312 and 222. The first base of both exons is a G, as in c.2918G>A and c.3017G>T.
