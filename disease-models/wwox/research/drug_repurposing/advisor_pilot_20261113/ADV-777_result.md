# ADV-777 result · what the held Repudi 2021 sources state about the GSE158681 / GSE158682 arms, and which live rows ask for cell resolution without naming the driver axis

Date 2026-12-20. Actor: IT Orchestrator successor (ACTOR_ID `orchestrator`). Report only, one increment.
Perimeter kept: already-held public material at identifier and document depth; no search, no download, no spend, no outside contact; no tracked edit other than this file; no ranking, portfolio or map change; no timer. ADV-775 untouched; SCI_CODEX not involved.

Sources read (all held):
- GEO metadata: `files/coordination/SLC7A11_20261216/STRATEGY/GSE158681.soft`, `GSE158682.soft`; `SCI_CODEX/timecourse/inputs/GSE158681_series_matrix.txt.gz`, `GSE158682_series_matrix.txt.gz`, `GSE158681_biosamples.xml`, `GSE158682_biosamples.xml`; `files/deepening_downloads/l_lysine_loop_20261124/GSE158681_ena.tsv`, `GSE158682_ena.tsv`.
- Paper: `files/fulltext/PMID33914858_Repudi2021_Brain_operator_supplied.txt` and `PMID33914858_Repudi2021_OUP_browserprint_pdftotext.txt` (main text, held).
- Supplement: `.../PMID33914858_Repudi2021_Brain_operator_supplied_supplement/extracted/awab174-suppl_data/` File009 (supplementary methods and legends, text), File012 and File013 (xlsx; sheet names and column headers read with stdlib `zipfile`).

## Part (a) · what each source states, and what it does not

### Verbatim, GEO

| Item | Statement |
|---|---|
| GSE158681 design | "RNA was isolated from whole hippocampi of the Wwox mutant along with their corresponding controls at P17. Total of 14 samples are analyzed, 7 samples are control. Samples are grouped. WT (n=3) vs KO (n=2), S-Ctrl (n=2) vs S-KO (n=3), N-WT (n=2) vs N-KO (n=2)" |
| GSE158682 design | "RNA was isolated from cortices of the Wwox mutant mice along with their corresponding controls at P17. Total of 7 samples are analyzed. CRTX-S-KO (n=3) samples comapred to the CRTX-S-Ctrl (N=4)." |
| Library prep | TRizol; KAPA Stranded mRNA-Seq Kit KK8421; "Multiplex samples Pool (1.5pM including PhiX 1%) was loaded in NextSeq 500/550 High Output v2 kit (75 cycles) cartridge … single-Read". Identical text on every sample. |
| Batch | One sentence only, in the processing text: "Batch correction was included in some of DESwq2 designs." |
| Sample attributes (series matrix and BioSample) | age (P17), genotype label ("S-Control", "Wwox deletion in neurons", "N-Control", "Wwox deletion in Neural Stem and Progenitors", "Wwox- null", "Wild type"), source/tissue (Hippocampus; cortex in GSE158682). Nothing else. |
| ENA run tables | Both `GSE158681_ena.tsv` and `GSE158682_ena.tsv` hold a header row only (columns run, study, experiment accession, fastq bytes) and no data rows. No run, lane, flow-cell or date field is held. |

### Verbatim, paper main text (held full text)

- Wwox-null: "maintained in an FVB background".
- Wwox flox/flox: loxP sites flanking exon 1.
- Cre lines named with stocks: Synapsin I-Cre, Jax 003966, B6.Cg-Tg(Syn1-cre)671Jxm/J; Nestin-Cre, Jax 003771, B6.Cg-Tg(Nes-cre)1Kln/J (a gift); Olig2-Cre, 025567; GFAP-Cre, B6.Cg-Tg(Gfap-cre)77.6Mvs/2J.
- "All the conditional models were maintained in a C57BL6/J;129sv mixed genetic background. All conditional models contained the Rosa26-loxp-STOP-tdTomato reporter allele."
- Genotyping by PCR from tail or ear DNA; SPF unit; 12-h light/dark cycle; institutional ethics approval.
- Sex: only the electrophysiology section says "either male or female mice aged P13 to P17". No sex is stated for the RNA-seq or snRNA-seq animals.
- Fig 3A legend: cortex "total n = 7, S-Control, n = 4; S-KO, n = 3"; hippocampus "total n = 5, S-Control, n = 2; S-KO, n = 3", at P17. This matches the GEO counts for the Syn1 arms in both tissues.
- Fig 3F legend: snRNA-seq of "S-Control (n = 1) and S-KO (n = 1) at P17".
- Supplementary Fig 4A legend (File009): "wildtype (n = 3), N-Control (n = 2), S-Control (n = 2) with Wwox null (n = 2), N-KO (n = 2), S-KO (n = 3) from hippocampi (total n = 14) collected at P17"; main text: "Samples are grouped according to their WWOX status rather than the Cre-recombinase promotor".
- The main-text Methods contain no RNA-seq, snRNA-seq, library, sequencing or batch section; those are in File009.

### Verbatim, supplement File009 (the real methods)

- RNA: TRizol; RIN ≥ 7; library preparation and sequencing "by the Genomic Applications Laboratory at the Hebrew University's Core Research Facility"; KAPA kit; single-read 75 cycles, NextSeq 500; Salmon on mm10; DESeq2 on raw Salmon counts.
- Batch: "Where batch effect is expected (in case of two different tissues) the Limma tool is applied." This is the only batch statement. It names tissue as the batch variable; it assigns no sample to a batch, run or cartridge.
- snRNA-seq: 10x Chromium 3' V3, "targeting 10,000 cells"; "Quantification was performed separately on S-Control samples and S-KO"; cellranger 3.0.2 estimated "3182/2920 cell count" for S-Control/S-KO; "For each group, S-Control and S-KO, genes were prefiltered… The two groups, S-Control and S-KO were then integrated for mutual cluster identification." The text speaks of "S-Control samples" (plural) in one sentence and of one library per group elsewhere; it never states how many animals or captures sit under each group.
- File012 sheet `SKO_vs_S_Crtl_6_6_Crtx,hippo` and File013 sheet `KO_WT_7_vs_7_unBatch`: column headers are library names only (for example `S-KO1_Cortex_NrmlCount`, `S-KO1_Hippo_NrmlCount`, `WT1_Hippo_NrmlCount`, `N-KO1_hippo_NrmlCount`). No batch, litter, sex or animal column. The meaning of "unBatch" in the sheet name is not defined in any held text.

### Answer per arm (stated / not stated)

| Arm | Animal or library number | Background | Cre | Litter | Sequencing batch |
|---|---|---|---|---|---|
| Hippocampus, global null (KO n=2 vs WT n=3) | n=2 vs 3 libraries (GEO, Supp Fig 4A) | Null line "maintained in an FVB background" (paper). Background of the WT comparators not stated. | none (germline null) | not stated | not stated |
| Hippocampus, Syn1 (S-KO n=3 vs S-Ctrl n=2) | 3 vs 2 libraries; also Fig 3A | "C57BL6/J;129sv mixed" (paper, conditional models) | Syn1-Cre, Jax 003966 | not stated | not stated |
| Hippocampus, Nestin (N-KO n=2 vs N-WT/N-Ctrl n=2) | 2 vs 2 libraries | same mixed background | Nestin-Cre, Jax 003771 | not stated | not stated |
| Cortex, Syn1 (GSE158682, S-KO n=3 vs S-Ctrl n=4) | 3 vs 4 libraries; also Fig 3A | same mixed background | Syn1-Cre | not stated | not stated; the Limma statement treats tissue as the batch |

What is NOT stated anywhere held, as a measured absence at the depth read:
- Litter structure for any RNA-seq arm (the only "littermates" mentions are generic or concern MBP staining).
- Sex for any RNA-seq arm.
- Sequencing batch, run date, lane, flow cell or cartridge assignment for any sample; whether the 14 hippocampal libraries or the 7 cortical libraries shared one pool or cartridge.
- Whether the same animal supplied both its cortex and hippocampus library. The library names pair S-KO1-3 and S-Ctrl across tissues, but that is an inference from names only, not a statement.
- Whether Ctrl in the Nestin arm is wild type or Cre-only or flox-only (GEO calls it "N-WT" in the design text and "N-Control" in the sample labels and the supplement).
- The background of the S-KO colony specifically: the paper gives one blanket statement for all conditional models (mixed C57BL6/J;129sv); no strain statement is specific to the Syn1 line. The ADV-397 finding that the S-KO background is in no open source holds for open sources; the held operator-supplied text does carry the blanket statement above.

### Flag against the IT.md section 11 wording and ADV's eight-sample reading

The paper's Fig 3F legend states snRNA-seq on "S-Control (n = 1) and S-KO (n = 1)" and File009 states quantification "separately" per group. ADV's listing of eight GSE158684 samples (GSM4805504-511, S_Ctrl1-4 and S_KO1-4) is sourced through ADV and I did not verify it. The paper's n = 1 per group and GEO's four named samples per arm are not reconciled by any held text. Consequence: `IT.md` section 11 ("one pool per genotype describes the held matrices, not the experiment") stays correct as worded, but it should carry one more clause: the paper itself says n = 1 per genotype for the snRNA-seq, so the paper's own wording and the GEO listing disagree until one of them is read for what a "sample" is. The six held GSE158684 files carry no per-sample key (`IT-sources.md`), so the held data cannot adjudicate. I have not edited `IT.md`; I will add the clause on request.

## Part (b) · live rows that require cell-resolved data without naming the driver axis

Method: regular-expression scan of the live rows' free-text fields (portfolio statuses waiting/active; map statuses OPEN, IN_PROGRESS, CLAIMED_THIS_BATCH) for per-cell, cell-resolved, single-nucleus, snRNA, cell-autonomous or compartment-distinction wording, then a second scan of the same row for any driver-axis term (Cre, Nestin, Syn1, S-KO/N-KO, geometry, driver, GSE158681). This is a census of wording, not of substance, exactly as RP-081's own outcome says; a row listed is a row whose text asks for the cell-resolved route, not proof that the driver axis would answer it.

### Portfolio (`research_portfolio.tsv`, 42 live rows of 81; 28 rows carry the language anywhere; the following are the live rows whose resume_when or next_action names the cell-resolved requirement)

| Row | Where the requirement sits | Driver axis named in that field? |
|---|---|---|
| RP-081 | resume_when: "any replicated WWOX neural source with per-sample labels, from which a per-cell quantity can be estimated with between-sample variance"; next_action routes to ADV-775 only | No. (Its body names the File013 ranking as "possibly one compartment change seen twice" but not the three-geometry design as an instrument.) |
| RP-023 | resume_when: "a neocortical single-nucleus table of a Wwox-null background becomes available" | No (the row mentions S-KO elsewhere, for a lactate series, not as a discriminating contrast) |
| RP-017 | resume_when: "a measurement that separates soluble signal, cell composition and contact" | Not as an instrument. The row text contains driver-axis terms in other sentences; none proposes the cross-geometry contrast. This is the row ADV says the axis belongs to. |
| RP-003 | next_action: states no branch is met with a reachable source, cites the RP-023 snRNA branch as consumed | No |
| RP-012 | resume_when: series "with at least three animals per cell" (design, not an instrument question) | No |
| RP-015 | next_action: neuron share and "per-cell level" by NeuN/calbindin | Driver terms present for other reasons; not as an alternative instrument for the per-cell question |
| RP-043 | next_action: no raw scRNA, an acquisition; "ion-channel composition versus within-type expression" not repeated | Not as an instrument |
| RP-045 | next_action: model predicted O-LM loss validated "by IHC and snRNA-seq" | No |
| RP-054 | next_action: n per cell/arm design for OPC maturation | Cre terms present in the design text; not as a compartment discriminator |
| RP-057 | next_action: "compartment question for TX-003 is already asked and answered in held records" | No |

Rows that carry the language but are closed, done or parked (RP-019, RP-021, RP-024, RP-028, RP-032, RP-033, RP-036, RP-038, RP-040, RP-044, RP-078) are not live and are not listed as targets. RP-008, RP-018, RP-042, RP-046, RP-066, RP-073, RP-079 matched only on loose words (composition, compartment) in other contexts and need a human read before being counted; I did not decide them.

### Open-question map (`batch_sci_20261105/map/open_questions_map.tsv`, 238 rows, 188 live; 14 matched)

Asks for cell-resolved data or a single-cell route, no driver axis named in the question, decision or blocking text:
- WO-04 (ISR sign "by cell type and stage"), WO-07, WO-09, WO-36, NR-03, NR-04 (all five route to "the single-cell route that does not need new wet-lab material", blocking text points to `DELTA_FOR_IT39.md` delta C), RS-NP3A1 (lower Pvalb: fewer cells or less per cell; "nucleus-resolved snRNA by library, or per-animal PV immunostaining, at least 3 animals"), RS-NP4G1 (cell-autonomous oligodendroglial reading against the neuron-driven one; INV-06), IT46-Q04, IT47-Q03 (per-cell translation), ADV-MDT11-NQ1 ("animal-level or neuron-resolved WWOX snRNA deposit with at least three samples per arm").

Matched with a driver-axis term somewhere in the row text, but not as an alternative instrument for the compartment question:
- WO-33 (E-MTAB-14792 single-cell deposit returns HTTP 403), RS-NP3A5 (asks whether a GSE158684 pool difference is a genotype effect, "Cre activity beyond neurons, non-cell-autonomous change", or a pool-level or class-calling artefact: the closest row to the cross-geometry question; it names the neuron-targeted pool but not the Nestin or global-null arms as a contrast), IT56-Q04 (per-cell sIPSC values from the Breton 2021 authors).

Rows closest to ADV's point: RS-NP4G1 and RS-NP3A5 (cell-autonomous versus neuron-driven or non-cell-autonomous), and RP-017/RP-081 on the portfolio side.

### One line: is the three-arm structure of GSE158681 recorded outside `flavin_recovery_20261220`?

Yes. `wwox_data_census_it6_20261029.md` line 75 ("three deletion genotypes"), `mouse_wwox_p17_it6_p4_20261029/PRE_ANALYSIS.md` line 26 (the full design text and sample titles) and `advisor_pilot_20261113/ADV-474_result.md` line 33 ("GSE158681 hippocampus, three models; n per arm 2 to 4") record it; the design text sits as well in `brainstorm_20261116/adv429_sterol_reach_rival_sci_20261204/geo_gse158681_design_text.txt`. Many library tables (perampanel, memantine, ethosuximide, ganaxolone, perampanel_ampa_splicing) list the sample names. None of them ties the three geometries to the compartment question.

## Bottom line

(a) Cre lines, stocks and a blanket mixed C57BL6/J;129sv background for the conditional models are stated in the held full text; the null line is "FVB". Library counts per arm are stated and agree between GEO, Fig 3A and Supplementary Fig 4A. Litter, sex and sequencing batch are recorded for none of the arms. The only batch statement says Limma was applied where "two different tissues" make a batch effect expected, and GEO says batch correction "was included in some" DESeq2 designs. An unrecorded field is a result: a cross-geometry contrast would rest on arms whose batch assignment cannot be checked from any held record.
(b) The wording census above; no row was edited.
