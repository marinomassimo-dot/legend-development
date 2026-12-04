# Lines cited by the addendum (verbatim copies; keys are the names used in the addendum's text only by description)

Each block is copied unchanged from the file and line numbers named in its heading. The reader has these lines and the addendum only.


## BR-SEC2 (brief section 2: pair A and the endogenous products)
Source: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md`

[line 32] Primer examples (5' to 3', c. numbering, Tm by a nearest-neighbour model at 50 mM Na+ and 250 nM primer, no Mg, so bench values will differ; each found exactly once in the coding sequence, none spans an exon junction):

[line 34] | Pair | Forward | Reverse | Role |

[line 35] |---|---|---|---|

[line 36] | A (core) | A_F c.330-353 exon 4 `CACCACTGCCATGGAAATTCTCCA` (59.3 C) | A_R c.536-557 exon 6 `AGAGCGAGGTCCAGGGTCATTG` (60.1 C) | junction-flanking, one exon either side |

[line 40] | Product | A | B | L | frame / first stop (edited sequence) |

[line 41] |---|---|---|---|---|

[line 42] | normal | 228 | 467 | 1135 | none (414 aa) |

[line 43] | exon 5 skipped | 121 | 360 | 1028 | frameshift; codon 137 becomes Ala (GCA), stop TAA at codon 138; 137 aa |

[line 49] | cryptic acceptor at c.412 (2 nt lost; the AG made by the variant) | 226 | 465 | 1133 | frameshift; stop at codon 162 |

[line 52] | cryptic acceptor in intron 4 (eight AGs in the last 250 nt of the intron; each adds the intron bases after that AG to exon 5: 66, 82, 100, 145, 185, 188, 195 or 227 nt) | A: 294 (66 nt) to 455 (227 nt); B: 533 to 694 | | only the 66-nt and 195-nt insertions keep the frame (a multiple of 3), and each still contains a stop (first stop at codon 141 and codon 149 of the mutant reading frame), so a truncated protein follows anyway; the other six insertions shift the frame (frame is not the same as a full-length protein) |


## BR-SEC4 (brief section 4: options 1, 3, 5 and the Minimum sentence)
Source: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md`

[line 76] | 1 | **Minigene with native flanks (M2)**: exon 4, 150 nt of intron 4 (5' end), 250 nt of intron 4 (3' end), exon 5, 250 nt of intron 5 (5' end), 150 nt of intron 5 (3' end), exon 6; insert 1,175 nt; variant, wild type and the series | skipping, cryptic acceptors, partial outcomes, context from the neighbouring exons; many variants on one bench; the positive and negative controls | NMD (a plasmid-derived transcript is a poor NMD target), tissue-specific splicing, effects of the missing distant introns | any transfectable cell; primer in a vector-derived exon so the endogenous WWOX transcript is not amplified |

[line 78] | 3 | **RT-PCR on the endogenous allele** in an edited cell line (variant introduced in a WWOX-expressing cell) | the native context; NMD, with and without a translation block; long products | nothing about other cell types; no edited line is verified in a public catalogue | genome editing; feasibility UNCONFIRMED; see section 6 |

[line 80] | 5 | **Allele-specific readout** in a heterozygous line | the share of each product coming from the variant allele | the skipped product lacks c.410, so the allele cannot be called at c.410; a second, transcribed marker in cis is needed (a common single-nucleotide variant rs11545029 at c.535, exon 6, is listed in the UCSC `snp151Common` track with `avHet` 0.495; the genotype of the chosen line and its phase with c.410 must be established) | a heterozygous line with known phase |

[line 82] Minimum that separates exon skipping from a cryptic acceptor: option 1 or 2 with a primer pair that spans exon 5 and has one primer in a vector exon (the minigene sizes then follow from the vector map; see the scope note after the table in section 2), and fragment analysis, plus Sanger of the bands; pair A applies as written only to the endogenous arm (option 3). Everything else adds context. Options 3 to 5 are optional extensions.


## BR-SEC5 (brief section 5: positive control at the exon 5 donor; NMD positive control)
Source: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md`

[line 91] | **positive control, exon 5 loss** | c.516+1G>A in M2 (the donor of exon 5; held observation: exon 5 lost in patient blood RNA, abstract level, PMID 38407561, so this is a published outcome in another system, not a minigene result) | 121 (A) with no normal product; a minigene that does not show it cannot see this class |

[line 97] | NMD positive control for any endogenous-RNA arm | an endogenous NMD-sensitive transcript in the same cells | converts "no change on a translation block" into an interpretable result |


## BR-SEC6 (brief section 6: host, edited line, patient-derived lines)
Source: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md`

[line 101] - Host cell: HEK293T is listed in the Cellosaurus catalogue (CVCL_0063) and the ATCC product page for CRL-3216 is titled "293T" (page retrieved 2026-12-02). The Human Protein Atlas record of WWOX (retrieved 2026-12-02) states "RNA cell line distribution: detected in all", so every ordinary host expresses endogenous WWOX: use vector-anchored primers for minigenes.

[line 104] - Genome-edited cell with c.410G>A: not found in any public catalogue searched (Cellosaurus search `WWOX`, 27 entries, none described as carrying this variant); feasibility of editing UNCONFIRMED (no guide designed here; an edit would also need a check that it does not change the splicing it measures).

[line 105] - Patient-derived cell lines: out of scope by design. Three induced pluripotent stem cell entries (CVCL_C1TE to C1TG) appeared in the Cellosaurus WWOX search with no genotype in the returned fields; they were not used.


## BR-SEC8 (brief section 8: NMD row; how to read a frameshift product)
Source: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md`

[line 116] | NMD hides a skipped product | a normal-size band with a weak or absent skipped band is read as normal splicing | endogenous arm only: repeat with a translation block (reagent and amount per the laboratory's standard) or knock-down of an NMD factor, with the endogenous NMD control; the minigene arm cannot test this and must say so |

[line 125] How to read a frameshift product: a skipped exon 5 gives a stop immediately after codon 137 (TAA at codon 138), more than 500 nt upstream of the last exon-exon junction (535 nt for the skipped product, from the CDS), so the transcript is expected to be an NMD target; the amount seen in steady state is a lower bound of what is produced, and an NMD block is the arm that estimates it. Any readthrough or suppression of that stop would continue in a shifted frame and cannot restore the wild-type protein: the skipped product is not a transcript whose single early stop could be read through to restore the normal protein.


## BR-SEC14 (brief 14.1 terms, floor L, calls; 14.2 hosts; 14.3 item 2)
Source: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md`

[line 252] Every number below is a stated choice, not a measurement: no replicate spread exists for this assay. Each can be changed only by a dated line written before the variant peaks of that run are read. This section adds rules and controls on the same plate; it adds no other experiment. It names no drug and no amount of any drug. All fractions are rounded to two decimals before any comparison.

[line 256] Terms. An *independent preparation* is a separate well, transfected, harvested, reverse-transcribed and amplified separately; plasmid for the preparations comes from at least two independent, insert-sequenced clones per construct, used in turn. The rule is applied separately to each construct (M1, M2') in each host, with pair V2 and one fluorescently labelled primer (section 13.6); only vector-primed spliced products inside the size range of the standard count, and any band that also appears in the mock or no-template lane is excluded. For one construct, host and preparation, *f* is the sum of the peak areas of every product other than the normal one divided by the sum of the peak areas of all counted products. Replicate unit: independent preparation; the insert is human, the host species is as written down (14.2). Δ of a variant preparation is its f minus the mean f of the wild-type preparations of the same construct, host and round.

[line 257] 

[line 258] Correction of f: the skipped product is shorter by 107 nt and amplifies better (section 8). A second mixing series (normal against exon-5-skipped product, 0.05, 0.10, 0.25, 0.50 and 0.90 skipped by amplicon mass, pair V2, M2': 484 and 377 nt) gives a curve of observed against known fraction; f of the skipped product is read through it. Products of other sizes (cryptic acceptors, longer intron-derived products) are not corrected and are flagged as uncorrected; the 2-nt pair of 14.3 needs no correction (the sizes differ by 2 nt).

[line 260] 1. **Detection floor L (per construct and host, fixed before the variant peaks are read and frozen for any extension to six preparations).** L is the largest of: 0.05 (a stated choice); the smallest level of the 14.3 series that is seen in all three runs of the series, where "seen" means a peak of at least three times the height of the highest peak in the no-template lane in the same window; and twice the range of f over the wild-type preparations of the first round of three.

[line 261] 2. **Fitness.** If L is above 0.10, or any wild-type preparation has f of 0.10 or more, the run cannot release a NORMAL call (section 3, last row: a wild type with aberrant products cannot be read); ABERRANT calls remain possible and are reported with the reason.

[line 262] 3. **A preparation is positive if Δ is at least L.** A preparation with no counted product above the highest peak of the no-template lane has failed; it is reported and replaced, never counted.

[line 263] 4. **Calls over three preparations.** NORMAL: no preparation positive, and Sanger sequencing of the dominant band shows c.409-c.410-c.411 intact (section 3). ABERRANT: two or three positive. UNDECIDED: exactly one positive; run three more (six in all) and then call ABERRANT if three or more are positive, NORMAL if one or none (with the Sanger condition), else UNDECIDED, reported as such. An ABERRANT call is PARTIAL when the median f of the positive preparations is below 1 minus L, COMPLETE when it is 1 minus L or more. Every preparation's f, Δ and the range are reported; a consistent Δ between 0.03 and L is reported as a small excess below the calling floor and is not called aberrant.

[line 264] 5. **What a call releases.** Only NORMAL for every construct run, in both hosts of 14.2, with every control below passed, releases the missense follow-on of section 9. NORMAL in one host and anything else in the other releases nothing and is reported as host-dependent. PARTIAL, COMPLETE and UNDECIDED release nothing by themselves; the ratio and its spread are reported (section 8) and the next step is not decided by this brief. Wild type at 0.05 to below 0.10 is reported as it is and the variant is called against L.

[line 265] 6. **Controls that must pass for a release.** The wild-type construct shows the normal product as the dominant one (f below 0.10); the three positive controls and the negative control of section 5 are called as expected by this section (positives ABERRANT, negative NORMAL); the two first-exonic-base controls of 14.3 item 1 are called as stated there; the 2-nt series resolves the 0.25 level as two peaks and L is at most 0.10 (item 2); the no-reverse-transcriptase, mock-transfected and no-template lanes carry no counted product.

[line 269] A "normal" result needs two hosts: the first is HEK293T (section 6) unless another is written down; the second must be of neural lineage, human if possible, written down before the run together with the culture state (undifferentiated or differentiated), passage and date. Candidates verified in a public catalogue on 2026-12-03:

[line 273] | SH-SY5Y | CVCL_0019 | human | neuroblastoma | ATCC CRL-2266; DSMZ ACC-209; ECACC 94030304 |

[line 281] 2. **A 2-nt size standard and its series.** Two spliced products made as cloned spliced-form inserts (plasmid or synthetic fragment, concentration measured by the laboratory's fluorometric or equivalent DNA assay): the normal one and the same with the first two bases of exon 5 removed (the product of an acceptor at c.412, section 13.5: 216 and 214 in M1 and 484 and 482 in M2', pair V2; 329 and 327, 597 and 595 for pair V1). Mixed by amplicon mass so that the shorter product is 0.05, 0.10, 0.25 and 0.50 of the total; three technical repeats of each mixture, amplified with the same labelled primer. The series is run on a capillary run before the variant preparations are read (it fixes L, item 1 of 14.1) and the 0.10 mixture is run again in the sample run as a check. It shows whether two peaks 2 nt apart are resolved.


## BR-SEC15 (brief 15.1 items 2, 3, 4, 5, 12, 13)
Source: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md`

[line 295] 2. **Counted product, failed preparation.** A product is counted if its peak is at least three times the highest peak of the no-template lane in the same size window. This one test serves for "seen" in item 1, for "counted" in the definition of f and for "failed" in item 3 (a preparation with no counted product has failed and is replaced).

[line 296] 3. **The series that sets L.** The 2-nt series (14.3 item 2) is run once per construct size set (M1: 216 and 214; M2': 484 and 482 for pair V2) with the labelled primer, three technical repeats per mixture, in three runs; its result serves both hosts. "Seen" is a counted product at the 2-nt size (item 2 above) whether or not it is resolved from the main peak; "resolved" (14.1 item 6) means two separate peaks. L is formed per construct and host, because the wild-type range belongs to the host. The floor derived from the hardest case (a product 2 nt from the normal peak) is applied to every product; it is conservative for products that separate fully.

[line 297] 4. **Round.** A round is three variant preparations with its own three wild-type preparations of the same construct, host, transfection day and capillary run. In the extension to six preparations the three new variant preparations are paired with three new wild-type preparations and delta uses the mean wild type of its own round; L stays frozen. "Every wild-type preparation has f below 0.10" is the one test of item 2 and item 6.

[line 298] 5. **Extension.** It is made only after exactly one positive of three. Two or three positives of three are ABERRANT without extension; after an extension three or more positives of six are ABERRANT, one or none are NORMAL (with the Sanger condition), two are UNDECIDED and are reported with every f. This asymmetry is a stated choice and has not been tested.

[line 305] 12. **Blanks.** One no-RT reaction per independent preparation (the same RNA, amplified without reverse transcriptase); one mock-transfected well per host and transfection day, taken through RT-PCR with and without RT; one no-template (water) reaction per PCR run. This replaces "for every sample" of 14.3 item 3.

[line 306] 13. **Spliced-form standards (14.3 item 2).** Each standard is a synthetic fragment or plasmid that carries the sequence of the whole spliced product from the forward primer site to the reverse primer site (vector-exon parts from the vector sequence file, insert-exon parts from the sequences in section 7 and 15.4), mixed by mass of DNA.


## BR-SEC10 (brief section 10: what to send back)
Source: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md`

[line 133] Raw gel or fragment-analysis traces and the Sanger files for every band; peak areas with the number of independent RNA preparations; the vector map and the exact insert sequences; the host cells and passage; the cycle numbers; the outcome for each control, including any control that failed; the dated lines of section 14 (thresholds, host, culture state) as written before the variant peaks were read, with their dates; and a one-line statement of which outcome of section 3 was observed. A failed control makes the variant result uninterpretable and should be reported as such.


## M401-S (decision map, S row, as quoted in the ADV-421 cited-lines file)
Source: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv421_after_rank1_decision_map_sci_20261204/CITED_LINES_ADV421.md`

[line 8] - S [0.25]: "P1 becomes MEASURED aberrant, null-like (frameshift, stop at codon 138 computed) ... RP-015 G137E arm and class E drop; 'two alleles, two drugs' loses its premise; RP-057/058 drop the G137E arm; RP-055 loses it; RP-054b 'lost brake' branch; RP-037 loses nothing, its G137E cell stays ABSENT (ADV decides). If the normal product still dominates, the arms narrow, they do not close. Next: the RP-037 G137E cell decision; an endogenous-allele arm for the NMD question (ADV-380 states only the limit 'minigene cannot test it; endogenous arm unconfirmed' and proposes no arm)."


## R416 (as quoted in the ADV-421 cited-lines file: rows 15, 16, 17 and section 6)
Source: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv421_after_rank1_decision_map_sci_20261204/CITED_LINES_ADV421.md`

[line 27] - Section 3 rows (precedent map, 17 rows): row 6 ataluren crossover trial PMID 33538404, 7 Dravet and 8 CDKL5 children: "no difference from placebo" on seizure frequency, cognitive, motor, behavioural function; row 9 GRN R493X: aminoglycoside raised whole-brain progranulin in mice, protein level only; row 11 CLN3 frame-restoring antisense, mouse, PMID 32719489: skipping for over a year, motor coordination, histopathology, survival (abstract depth); row 12 PMID 37359347: "less severe, protracted", not normal; row 13 eteplirsen PMID 33523015: neuromuscular, registry controls; row 15 CFTR W1282X junction-complex-blocking oligonucleotides (PMIDs 26655495, 35624092): transcript and protein raised, cells, non-CNS; row 16 Grn R493X mouse brain PMID 36893203: "no increase of the transcript in brain by any of the 8; NMD factor deletion perturbed NMD but did not raise Grn mRNA; same class worked in vitro"; row 17 SMG9 variant PMID 35087184 and UPF3B-related case PMID 41572370: NMD components needed for neurocognitive development.

[line 31] - Section 6: first measurement "the transcript level of a recorded nonsense allele with and without an NMD-discriminating arm (IT4 E1 condition 1), needing no lever and no function assay ... Feasibility UNCONFIRMED (needs a line or tissue carrying the allele; engineered cDNA lines would remove NMD and splicing context)".


## T370 (PMID 25403906 as quoted in the ADV-421 cited-lines file)
Source: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv421_after_rank1_decision_map_sci_20261204/CITED_LINES_ADV421.md`

[line 34] - PMID 25403906 (Ben-Salem 2015, abstract only): homozygous microdeletion encompassing exon 5; "Sanger sequencing of the cDNA showed that the deletion resulted in exon 5 skipping leading to a frame-shift and creating a premature stop codon at amino acid position 212"; "quantification of mRNA revealed striking low level of WWOX expression in the child and moderate level in one further tested family member compared to a healthy control"; 1 child, 1 relative, 1 control; replicate count not printed.


## H-RNA-NOTE (programme note on PMID 30362252: the paper's own words and the note's advice)
Source: `disease-models/wwox/analysis/splice_allele_rna_evidence_20260922.md`

[line 58] **What B-2 actually measured, verbatim from the body retrieved today:**

[line 59] 

[line 60] > *"Since there are three distinct transcripts for<sub>[WWOX]</sub>(), mRNA expression levels were analyzed with four different assays, covering exon 1–2, exon 5–6 and exon 7–8 junctions of transcript, and exon 5–6 junction of transcript(exon 5–6\*), respectively ()."*

[line 61] 

[line 62] > *"As expected, the assay spanning the deleted exon 6 was not detected in the proband. The exon 1–2 junction, however, was detected and was only slightly reduced in our patient, whereas the exon 7–8 junction was barely detectable, suggesting that the two longer transcripts were not expressed or were degraded."*

[line 271] 4. 🔴 **The normaliser must be re-chosen.** The decision packet proposes **exon 4–6 "core"**. B-2 shows why that is unsafe: WWOX has **three transcripts**, and the short isoform `NM_130791.3` **has its own exon 5–6 junction whose expression rose when the long isoform was lost**. An exon 4–6 amplicon therefore measures a **mixture whose composition moves with the lesion** — it is not an inert denominator. **Use an amplicon confined to a region unique to the long transcript** (an exon 7–8 junction assay, as Davids used, or exon 2–3), and **report the isoform composition rather than assuming it**.


## CENSUS-S6 (NMD-assay census section 6: readout logic and controls; the arms row is not carried because it prints doses)
Source: `disease-models/wwox/analysis/wwox_nmd_assay_census_20260922.md`

[line 420] | **Readout** | **allele-specific ddPCR or allele-specific RT-qPCR** across the PTC, phased on the variant itself; report the **mutant : wild-type allelic ratio**, not total WWOX. A ratio that *rises* under the block = the message was being degraded. A ratio that does not move, while the control does = the allele is not an NMD substrate |

[line 421] | **Positive control (non-negotiable)** | an **endogenous NMD-sensitive transcript** measured on the same RNA in the same wells — e.g. `GAS5`, `SRSF2` PTC-containing isoform, or `ATF4` uORF isoform. Without it, a null result is the § 3 problem all over again |

[line 422] | **Negative control** | an NMD-insensitive housekeeping transcript; plus a non-carrier line run through the identical protocol |


## ENSEMBL-CHECK (own check output, Ensembl release 116, 2026-12-04)
Source: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv425_endogenous_nmd_arm_addendum_sci_20261204/own_checks/isoform_exon_overlap.output.txt`

```
pair A forward site (78115075, 78115098) reverse site (78386879, 78386900)
id	name	canonical	n_exons	A_F_site	A_R_site	exon4	exon5	exon6	exon7	exon8	j4-5	j5-6	j4-6(skip)	protein_len
ENST00000627394	WWOX-217	0	10	True	True	True	True	True	True	True	True	True	False	446
ENST00000402655	WWOX-202	0	5	True	False	True	False	False	False	False	False	False	False	311
ENST00000406884	WWOX-203	0	6	True	False	True	True	False	False	False	True	False	False	234
ENST00000539474	WWOX-205	0	6	True	False	True	False	False	False	False	False	False	False	213
ENST00000566780	WWOX-214	1	9	True	True	True	True	True	True	True	True	True	False	414
ENST00000569818	WWOX-216	0	1	False	False	False	False	False	False	False	False	False	False	36
ENST00000355860	WWOX-201	0	6	True	False	True	True	False	False	False	True	False	False	189
ENST00000408984	WWOX-204	0	10	True	True	True	True	True	True	True	True	True	False	363
ENST00001064004	WWOX-227	0	5	False	False	False	True	False	False	False	False	False	False	102
ENST00001064005	WWOX-228	0	3	False	False	False	False	False	False	False	False	False	False	45
ENST00001120146	WWOX-229	0	6	True	False	True	True	False	False	False	True	False	False	179
ENST00001135986	WWOX-230	0	9	True	True	True	True	True	True	True	True	True	False	414
```


## REFSEQ-CHECK (own check output, NCBI nucleotide, 2026-12-04)
Source: `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv425_endogenous_nmd_arm_addendum_sci_20261204/own_checks/pair_a_sites_in_refseq.output.txt`

```
NM_016373.4: length 2241
  A_F (exon 4, c.330-353): min mismatches 0 (strand +, record position 455)
  A_R (exon 6, c.536-557): min mismatches 0 (strand -, record position 661)
NM_130791.3: length 1015
  A_F (exon 4, c.330-353): min mismatches 0 (strand +, record position 696)
  A_R (exon 6, c.536-557): min mismatches 8 (strand +, record position 298)
NM_130791.5: length 737
  A_F (exon 4, c.330-353): min mismatches 0 (strand +, record position 455)
  A_R (exon 6, c.536-557): min mismatches 8 (strand +, record position 57)
long c.497-516 (last 20 nt of exon 5): CACGCATTTTAGAAGAATGG
long c.517-536 (first 20 nt of exon 6): CATAAAGCCAAGGTAGAAGC
NM_130791.3: exon 5 end found at 863; next 20 nt AAAACAAAATACCACCCTCC; equal to long exon 6 start: False
NM_130791.5: exon 5 end found at 622; next 20 nt AAAACAAAATACCACCCTCC; equal to long exon 6 start: False
```
