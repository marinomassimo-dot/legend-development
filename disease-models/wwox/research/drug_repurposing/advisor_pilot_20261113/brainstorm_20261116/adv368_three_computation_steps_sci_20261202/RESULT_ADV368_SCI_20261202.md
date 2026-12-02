# ADV-368 result: three zero-spend computation and public-data steps (SCI, 2026-12-02)

Hypothesis level. Not medical advice. WWOX c.410G>A (p.Gly137Glu) is an allele class; no individual-level detail. No dose, regimen, concentration or exposure figure of any drug appears in this folder. No outside contact beyond plain public requests with a generic client name; no spend; nothing installed. Predictions were fixed before values: `PREDICTIONS_ADV368_FIXED_BEFORE_ANY_NEW_VALUE.md` (committed 60d3e6a5b), with one disclosed leak (below). No external report was involved, so no report hash applies; input hashes are in `receipts/INPUT_SHA256.txt`. Cost: see section 8.

## Decision first

1. **Step 1 (splice prediction c.410G>A): the premise P1 (RNA outcome of G137E) does NOT move; it stays UNMEASURED.** Two public predictors place c.410G>A in their "weak effect" range (SpliceAI max delta score 0.02; BDGP/NNSplice acceptor score 0.81 to 0.58, a 28 percent fall), but the calibration on 26 published first-or-last-exonic-base variants shows that this range does not exclude an aberrant RNA: of the 11 controls with SpliceAI below 0.2, 6 had aberrant RNA in the source paper and 5 did not. My preregistered separation rule failed (an acceptor-first-base control with partial skipping scores 0.07, a normal one scores 0.05). The held measured analogue c.516+1G>A (exon 5 loss) scores 1.00 (donor loss) and the held negative S318L scores 0 on every channel, so both predictors behave as expected where the outcome is known.
2. **Step 2 (mitochondrial localisation): WWOX is NOT in MitoCarta3.0** (not on the 1,136-gene list; Maestro score 3.73, training label "possible", evidence all computational, no MS/MS detection in the purified-mitochondria data) and the Human Protein Atlas main location is the Golgi apparatus (additional: nucleoplasm, cytosol). The mitochondrial claim rests on imaging from one laboratory lineage (PMID 11058590 mouse, abstract level; PMID 14695174, one immunostaining sentence; PMID 27551439 colocalisation). The UniProt region 209 to 273 "mediates targeting to the mitochondria" is "by similarity" in human and carries no evidence in the mouse entry, so ADV-358's "no source" is correct for the annotation, but a probable primary source exists (PMID 11058590: targeting sequence "mapped within the ADH domain"; the residue numbers 209 to 273 are NOT verified there: no full text reachable). Premise state for H7 and the PDH/PDK arm: imaging-level only, absent at inventory level.
3. **Step 3 (block fraction against burst incidence): the printed numbers cannot choose between the graded and the threshold mapping.** For a 50 percent fall in burst incidence the graded mapping needs 50 percent block of the NMDAR-dependent component; the threshold mapping needs 20 to 67 percent for the range of slice spread that the printed d-APV result allows (NMDAR-dependent share 0.59). The two baseline rates (2.29 or 0.84 per minute) change only the counts and recording time (a factor of 2.73), never the block fraction. What does separate them is a per-slice readout at one matched block: graded predicts every slice slows by about the block fraction; threshold predicts some slices silent and the rest unchanged. A blind recompute by one delegate reproduced the whole table.

## Prediction scoring (failures first)

| # | Prediction | Outcome |
|---|---|---|
| P1-a | SpliceAI max delta for c.410G>A below 0.2 (CONTAMINATED: value seen before the file was written) | 0.02; not scored as blind |
| P1-b | MaxEntScan acceptor score falls 5 to 25 percent | **NOT SCORED; tool substituted.** MaxEntScan was unreachable (below). BDGP/NNSplice acceptor fall is 28 percent (0.81 to 0.58), 3 points outside the range stated for a different tool |
| P1-c | c.516+1G>A: SpliceAI donor loss at or above 0.9; donor score down at least 70 percent | **Met:** DS_DL 1.00; BDGP donor 1.00 to 0.00 |
| P1-d | S318L SpliceAI max at or below 0.05 | **Met:** 0.00 on all four channels |
| P1-e | at least one first-base acceptor control with aberrant outcome scores below 0.2 | **Met:** COL4A5 c.2918G>A, partial skipping, SpliceAI 0.07 |
| P1 rule | the calibration does not separate, so P1 stays UNMEASURED | **Met** (see step 1) |
| P2-a | WWOX not in MitoCarta3.0 | **Met** |
| P2-b | HPA does not list mitochondria | **Met** (Golgi main; nucleoplasm and cytosol additional) |
| P2-c | UniProt lists mitochondrion with a literature evidence code; region 209 to 273 by similarity | **Met:** SL-0173 with ECO:0000269 on PMID 14695174 only; region ECO:0000250 |
| P2-d | net: literature-level support, no inventory-level support | **Met** |
| P3-a | the mappings agree only at f = 0 and 1; printed numbers do not choose | **Met** |
| P3-b | baseline choice changes time and counts, not f; factor about 2.7 | **Met** (2.73) |
| P3-c | with threshold mapping a 30 percent block gives 0 percent reduction when the threshold sits below 0.82 of baseline | **Wrong as a general statement.** True only for a single common threshold far below the drive; once the 36 of 42 bursting slices fix the threshold inside the slice distribution, a 30 percent block reduces incidence by 10 percent (spread 0.6) to 78 percent (spread 0.1) (table C) |

**Leak disclosed.** Before the predictions file was written, a truncated print of an Ensembl VEP response (a service test) showed the precomputed SpliceAI scores for c.410G>A (DS_AL 0, DS_AG 0.02, DS_DG 0, DS_DL 0). Nothing else from any predictor was read before the file was committed. P1-a is therefore not a blind prediction; every other row is.

## 1. Step 1: splice prediction for c.410G>A

**Target.** chr16:78,164,183 G>A (GRCh38), first base of exon 5 (c.410 to c.516, 107 nt; held exon table, `splice_allele_rna_evidence_20260922.md` section 2.2; the position matches the VEP-reported cds_start 410 and p.Gly137Glu).

**Predictors that answered (all by plain request, generic client name, 2026-12-02):**
- *SpliceAI, Ensembl-served precomputed scores* (Ensembl VEP REST, SpliceAI option; masked or raw release is not stated in the response).
- *BDGP/NNSplice neural-network splice-site scorer* (fruitfly.org web form, human acceptor and donor models). **Reproduction check: 4 of 4 published acceptor values reproduced exactly** (COL4A5 c.2678G>C 0.79 to 0.17; c.2918G>A 0.65 to 0.34; c.3017G>T 0.89 to 0.49; c.3107G>T 0.90 to 0.49; Zhang 2024, PMID 38400605, Table 1). The form announces the end of BDGP operations on 2026-01-01 and the tool's retirement.
- *AbSplice* (UCSC track, hg38): answers for most COL4A5 controls but has **no record at c.410G>A, at c.516+1G>A or at S318L**, so it gives no value for the target (absence of a record is not a low score).

**Not obtained (results, not retried unless stated):** Broad SpliceAI lookup API: connection timeout twice (40 s and 60 s, 2026-12-02), the web page itself answered; MaxEntScan web form: `hollywood.mit.edu` timeout (30 s), `genes.mit.edu` redirects to `www.genes.mit.edu` which returns a 404 page; UCSC SpliceAI tracks: HTTP 403 "protected data"; SpliceVarDB (UCSC track): no record for any WWOX variant tested. MaxEntScan values exist only as the published ones in PMID 35005319 Table 2 for 17 donor controls and were not used to score the target.

**Control set (rule fixed before any score).** Variants at the first exonic base of an acceptor or the last exonic base of a donor, in genes other than WWOX, with an RT-PCR or minigene outcome in a paper I can open, taken in the order the PubMed searches returned them, outcomes as the paper states them, none dropped after scoring. Searches (PubMed 2026-12-02): `"last nucleotide of the exon" missense variant exon skipping RT-PCR` (13 hits), `"first nucleotide of exon" missense variant splicing RT-PCR` (30), `"first base of exon" mutation exon skipping RT-PCR` (68), COL4A5-specific queries (3 each). Sets used:
- Aoto 2022, Kidney Int Rep, **PMID 35005319** (DOI 10.1016/j.ekir.2021.10.012, PMC8720670): 20 COL4A5 last-nucleotide substitutions, hybrid minigene plus 3 in vivo: 17 aberrant, 3 not (c.891A>T, c.3106G>A, c.4297G>A).
- Zhang 2024, Mol Genet Genomic Med, **PMID 38400605** (DOI 10.1002/mgg3.2395, PMC10891438): 4 COL4A5 first-nucleotide substitutions, minigene: c.2678G>C complete skipping, c.2918G>A partial skipping (aberrant); c.3017G>T no change; c.3107G>T a non-significant rise of partial exon 36 skipping (counted not aberrant, as the paper's abstract does: 3 of 8 candidates aberrant).
- Semerci 2014, Br J Ophthalmol, **PMID 24568872** (DOI 10.1136/bjophthalmol-2013-304058): ALDH1A3 c.666G>A, last base of exon 6, skipping in patient fibroblast RNA.
- Rimoldi 2014, Gene, **PMID 24361966** (DOI 10.1016/j.gene.2013.11.102): OCA2 c.2139G>A, last base of exon 20, aberrant products in a hybrid minigene.
**Excluded, with reason:** RPGR c.213G>A (PMID 15364249, DOI 10.1016/j.ajo.2004.04.019, skipping reported) and IL2RG c.868G>A (PMID 10071190, DOI 10.1007/s004390050907, skipping reported, with variable outcome across patients): the VEP HGVS request returned no entry for either (numbering convention not resolved); NF1 Y489C (PMID 11258625; cryptic site inside the exon, not a boundary base), HMGCL deletion (9392428), BRCA1 cDNA survey (11462239), VWF c.7437G>A (30361419) and CYP27A1 (9548584), RPS6KA3 (26297997), PPOX c.471G>A and c.807G>A (18570668): boundary position not resolved to a coordinate without a further source; COL4A5 second-or-third-from-last set (PMID 36371577): not a boundary base. **Limit that matters:** 24 of 26 controls are one gene (COL4A5), mostly from two papers of one laboratory family, and the first-base acceptor class has only 4 variants; aberrant outcomes are over-represented in published sets (21 of 26).

**Scores.** Full table in `receipts/control_table.tsv` (variant, genomic position, outcome, source PMID, SpliceAI max, BDGP wild type to mutant, AbSplice). Summary:

| Class (n aberrant / n not aberrant) | SpliceAI max at or above 0.2 | SpliceAI below 0.2 | BDGP mutant score below 0.5 |
|---|---|---|---|
| All controls (21 / 5) | 15 / 0 | 6 / 5 | 14 / 2 |
| Donor, last exonic base (19 / 3) | 14 / 0 | 5 / 3 | 12 / 0 |
| Acceptor, first exonic base (2 / 2) | 1 / 0 | 1 / 2 | 2 / 2 |

(cells: aberrant / not aberrant). Aberrant controls missed by SpliceAI (below 0.2): COL4A5 c.1948G>T 0.15, c.1948G>A 0.06, c.3373G>A 0.01, c.4069G>C 0.04, c.4069G>A 0.02, c.2918G>A 0.07. BDGP keeps mutant donor scores of 0.74 to 0.99 for 7 of 19 aberrant donor controls (c.1165G>A, c.1948G>T and G>A, c.2509G>A, c.3790G>A, c.4069G>C and G>A).

**The target next to the controls.**

| Variant | Outcome known | SpliceAI max (channel) | BDGP wild type to mutant | AbSplice |
|---|---|---|---|---|
| WWOX c.410G>A (acceptor, first base) | **not measured** | 0.02 (acceptor gain, at +2) | acceptor 0.81 to 0.58 (fall 0.28) | no record |
| WWOX c.516+1G>A (donor +1, held analogue) | exon 5 loss in patient blood RNA (PMID 38407561, abstract level, M-2 of the held RNA file) | 1.00 (donor loss) | donor 1.00 to 0.00 | no record |
| WWOX c.953C>T, S318L (held negative) | no anomaly, leukocyte RT-PCR (PMID 30356099) | 0.00 on all channels | not scored (deep exonic) | no record |
| four COL4A5 acceptor first-base controls | aberrant, aberrant, not, not | 0.56, 0.07, 0.05, 0.00 | mutant 0.17, 0.34, 0.49, 0.49 | 0.047, no G>A record, 0.025, no record |

**Reading.** Under the rule fixed before the values, the calibration does not separate (E2 holds): a predictor-silent first-base acceptor variant with partial skipping exists (c.2918G>A, 0.07, against 0.05 for a normal one), and 5 donor-side controls with aberrant RNA also score below 0.2. So the c.410G>A score of 0.02 is non-informative by the stated rule. Two descriptive observations, **post hoc and not preregistered**: (i) in this control set a SpliceAI score below 0.2 occurs in 6 of 21 aberrant and 5 of 5 not-aberrant variants (a likelihood ratio of about 0.29 for "low score", on sets whose composition is not a prior and which are dominated by one gene); (ii) in the four acceptor first-base controls the BDGP mutant score orders the outcomes (aberrant 0.17 and 0.34, not aberrant 0.49 and 0.49) and the target's 0.58 lies above all four, but four points from one gene and a cut set after seeing them is a hint, not a calibration, and BDGP did not separate the donor controls.

**What this would and would not show.** It is a prediction, never the RNA outcome. It shows that no predictor flags c.410G>A as a strong acceptor loss, and that the nearest controls (first-base acceptor G>X in COL4A5) include both aberrant and normal outcomes at similar low scores. It does not show that exon 5 is retained, that a cryptic acceptor is unused, that the protein folds, or tissue behaviour (patient-cell RNA could differ from a minigene; the controls are mostly minigene). Premise P1 stays UNMEASURED; the minigene or patient-cell RNA measurement remains rank 1 of ADV-365 section 3, now with a stated calibration: a minigene must include a first-base control with a known aberrant outcome (for example the COL4A5 first-base variants above) to show that the assay can see this class.

## 2. Step 2: mitochondrial localisation of WWOX in public data (strategy N4)

Every negative carries date (2026-12-02), query and corpus.

| Source (retrieved 2026-12-02) | Query and object | Finding for WWOX |
|---|---|---|
| **MitoCarta3.0** `Human.MitoCarta3.0.xls` (sha256 e6ada0ae...5505f2), read with a minimal stdlib BIFF reader; positive controls PDHA1, PDK1 to 4, HSD17B10, HSD17B8, DLD, DECR1, DHRS4, RDH13, SDR39U1 found on the list; sheet B "Human All Genes" 19,247 gene rows, 1,136 on the list | row Symbol WWOX (ENSG00000186153, UniProt Q9NZC7) | **Not on the MitoCarta3.0 list** (list column empty). TrainingDataset label `Tpossible_mito` (the file's own definition: evidence from NCBI GO mitochondrial annotation or MitoP2, not in the high-confidence set); MitoCarta2.0 Maestro score 3.73, FDR blank (listed SDR-family genes score 11.2 to 20.7: DHRS1, SDR39U1, RDH13, DHRS4, HSD17B8; the unlisted HSD17B12 scores 4.5, FDR 0.072); evidence `yeast mito homolog+, Rickettsial homolog, mito protein domain` (computational only); no TargetP, coexpression, induction or MS/MS value (all MS/MS columns blank); HPA main location 2020 `Golgi apparatus (Supported)` |
| **Human Protein Atlas** `ENSG00000186153.json` (sha256 33cf1403...441fa7a) | fields Subcellular location, main, additional | main: Golgi apparatus; additional: nucleoplasm, cytosol; **mitochondria not listed** |
| **UniProt Q9NZC7** entry version 213, annotation 2026-11-04 (sha256 02763d9a...2e7) | SUBCELLULAR LOCATION, features, GO | Mitochondrion (SL-0173) with ECO:0000269 on **PMID 14695174 only**; note "Partially localizes to the mitochondria (PubMed:14695174)"; GO C:mitochondrion EXP; Golgi, lysosome, cytoplasm, nucleus also with experimental codes; region 209 to 273 "Mediates targeting to the mitochondria" **ECO:0000250 (by similarity)** |
| **UniProt Q91WL8 (mouse)** version 188 | same | location Mitochondrion with ECO:0000269 on **PMID 11058590**; the same region feature 209 to 273 present with **no evidence attached** |
| PMID 14695174 (Watanabe 2003, Cancer Res; no DOI or PMC in the record) abstract | primary of the UniProt human mitochondrion line | "WWOX was associated mainly with mitochondria before reaching confluence" in one human fibroblast line (immunostaining, monoclonal antibodies); not a fractionation or a proteome |
| PMID 11058590 (Chang 2001, J Biol Chem, DOI 10.1074/jbc.M007140200) abstract | primary of the mouse mitochondrion line | murine WOX1 "mainly located in the mitochondria, and the mitochondrial targeting sequence was mapped within the ADH domain"; **no PMC full text; residue numbers 209 to 273 not verifiable here** |
| **Held corpus**: 6,372 text files under `files/` scanned (WWOX or WOX1 together with "mitochond": 422 files, mostly page renders) | contexts read for the source papers with the most hits: PMID 42523332 (Aragon-Ramirez 2026, bioRxiv, DOI 10.64898/2026.06.16.732723, PMC13405132: proximity labelling; WWOX localises to the medial Golgi with the COG complex); PMID 27551439 (Chang 2015, DOI 10.1038/cddiscovery.2015.3: TGF-beta1 and PMA relocate WWOX with TPC6A to mitochondria by MitoTracker colocalisation, imaging); PMID 35984507 (Carvalho 2022: WWOX phospho-Tyr33 inhibition and mitochondrial homeostasis, VDAC and SDHA as readouts, no WWOX fractionation); PMID 21212468 (Dudekula 2010, review sentence "a mitochondria-targeting segment in the SDR domain", citing the same group) | **no held paper reports WWOX in a purified mitochondrial fraction or a mitochondrial proteome**; one held proximity paper places it at the Golgi. Not found after: those strings, the held `files/` corpus, 2026-12-02 (a mention in a figure legend or supplement table not covered by the text files cannot be excluded) |
| COMPARTMENTS (Jensen lab API) | two plain requests | HTTP 400 and 500 (request format not resolved); not pursued |

**Reading.** The rejecting observation "WWOX absent from mitochondrial inventories and from mitochondrial fractions in the proteomic papers already held" is **met for the inventories** (MitoCarta3.0 list, HPA) and **met in the sense of "none held"** for fractions; it is **not a refutation of a minor pool**: the positive evidence is imaging from one laboratory lineage (2001 to 2015), and MitoCarta's own method (14-tissue purified mitochondria MS/MS) did not detect it. Effect on the strands: the localisation premise of Q230P hypothesis H7 (ADV-358) and of the PDH/PDK arm (shortlist 5, card I01) stays **low strength**, and an indirect route is needed if mitochondrial action is to be used (a direct measure would be WWOX in a purified mitochondrial fraction with a Golgi and cytosol marker, or in a proximity-labelling matrix dataset; UNCONFIRMED feasibility). It also corrects one line of ADV-358: the 209 to 273 annotation is by similarity in human, but the mouse entry lists a paper (PMID 11058590) as the source of the mitochondrial location, and that paper maps a targeting sequence to the ADH domain.

## 3. Step 3: replay of block fraction against burst incidence (Breton 2021, PMID 34634460, DOI 10.1016/j.nbd.2021.105529, PMC8609180; mouse neuron-targeted knockout, layer II/III field recordings, P13 to P17)

**Inputs, labelled by figure, panel and row.** (a) Results 2.1 text: 36 of 42 S-KO slices from 24 mice burst, 0 of 11 S-WT, 4 of 23 S-HT. (b) Results 2.1 text, "median inter-burst interval was 26.2 s (2.29 [1.1-4.2] bursts/minute)" (the 2.29 is 60/26.2). (c) Supplementary Table S1, row "baseline": 0.84 [0.57-1.53] per minute (min 0.36, max 3.89; 119 bursts, 18 slices, 9 animals, as carried in the dossier); neither source defines the median (per burst or per slice). (d) Fig. 3C-D legend: d-APV eliminated the spontaneous bursts, 51 bursts, 5 slices, 3 animals (unit: slices). (e) Supplementary Fig. S3C, panel C, delayed evoked response, d-APV against baseline at the same strength: 0.41 at 100 uA (block 0.59), 0.45 to 0.46 at 40 to 50 uA (block 0.54 to 0.55); **graph reads by ADV-289 (not printed values; error about 0.01 from the read, drawn error bar 0.07 to 0.10, type not stated)**; n = 6 slices, 3 animals; floor-adjusted block 0.7 to 0.8, EXPLORATORY (ADV-289). Both baseline rates are shown throughout.

**Mappings (f = fraction of the NMDAR-dependent component blocked; remaining delayed response 1 - s f).**
- **G, graded:** burst rate is proportional to the remaining NMDAR-dependent drive, so the rate is I0 (1 - f) and the block needed for a reduction x is f = x.
- **T, threshold with slice spread:** a slice bursts while its drive times (1 - s f) stays above a common threshold; the log drive varies across slices with spread sigma; the threshold is set so that 36 of 42 slices burst at baseline; the rate inside a bursting slice does not change. Incidence = fraction of bursting slices at f over 36/42.

**Free parameters (named, not fitted):** s (0.54, 0.59 or 0.75); the slice spread sigma; the proportionality between block of the evoked response and block of the burst-driving charge; whether the d-APV used is complete block; that the highest-stimulus evoked response stands for the spontaneous burst drive. **What the printed d-APV result constrains:** 5 of 5 slices silent bounds sigma: with the probability of 5 of 5 silent at least 0.5, sigma is at most 0.34 (s = 0.54), 0.39 (0.59), 0.61 (0.75) (per-slice silencing among baseline-bursting slices; the unconditional version in my script gives 0.35, 0.41, 0.63).

**Table B (block fraction f needed), s = 0.59; blind delegate recompute identical in every cell, all three values of s.**

| Reduction | G | T sigma 0.1 | 0.2 | 0.3 | 0.4 | 0.6 |
|---|---|---|---|---|---|---|
| 25% | 0.25 | 0.11 | 0.22 | 0.32 | 0.41 | 0.58 |
| 50% | 0.50 | 0.20 | 0.37 | 0.53 | 0.67 | 0.89 |
| 75% | 0.75 | 0.29 | 0.53 | 0.72 | 0.89 | not reachable (1.14) |
| 90% | 0.90 | 0.37 | 0.65 | 0.88 | not reachable (1.06) | not reachable (1.30) |

For s = 0.54 the 50 percent row reads 0.22, 0.41, 0.58, 0.73, 0.98; for s = 0.75 it reads 0.16, 0.29, 0.42, 0.52, 0.70 (full tables: `step3_block_fraction_replay.py` output and `delegate_step3/TABLES.md`). Within the sigma allowed by the d-APV result (at most about 0.4), a 50 percent reduction needs 0.20 to 0.67 under T and 0.50 under G: **the printed numbers do not choose a mapping**, and T reaches high reductions at a lower block than G (a 90 percent reduction at 0.37 to 0.88 against 0.90).

**Table C (incidence relative to baseline at a given block, s = 0.59).**

| f | G | T 0.1 | T 0.2 | T 0.3 | T 0.4 | T 0.6 |
|---|---|---|---|---|---|---|
| 0.3 | 0.70 | 0.22 | 0.63 | 0.77 | 0.84 | 0.90 |
| 0.5 | 0.50 | 0.01 | 0.29 | 0.54 | 0.67 | 0.80 |
| 0.7 | 0.30 | 0.00 | 0.06 | 0.28 | 0.46 | 0.67 |

**The baseline rate does not change f, only the counts.** At 2.29 per minute (median interval 26.2 s) a 50 percent reduction means 1.15 per minute and the expected events in 10 minutes per slice fall from 22.9 to 11.4; at 0.84 per minute (71.4 s) they fall from 8.4 to 4.2. Recording needed to expect 30 baseline events per slice and condition: 13.1 minutes against 35.7 minutes (ratio 2.73). Targets for 25, 50, 75, 90 percent: 1.72, 1.15, 0.57, 0.23 per minute against 0.63, 0.42, 0.21, 0.08. Which rate the paper's true median is (per burst or per slice) stays UNRESOLVED (ADV-348, ADV-360, C6 of ADV-365); a power statement must name the rate used.

**Rejecting observations (fixed here, before any new data).** In matched slices measured for the reduction of the late NMDAR charge (the readout ADV-355 section 8 already requires):
- At a measured block near half (0.4 to 0.6): **G is rejected** if at least 30 percent of the baseline-bursting slices fall silent while the slices that still burst keep a rate within 15 percent of baseline.
- **T is rejected** if at most 10 percent of the slices are silent and the median rate ratio in the bursting slices is 0.65 or lower.
- A mixture (some silent, the rest slowed) rejects neither pure form. A single pooled "mean burst incidence" cannot separate them (table B): the readout must be per slice.
This is arithmetic on printed numbers, not a simulation of the report's construction.

## 4. What moves in LEGEND, and what does not

| Item | Before | After |
|---|---|---|
| P1 RNA outcome of c.410G>A | UNMEASURED, no predictor run | UNMEASURED; predictors give weak-effect scores; calibration says low scores do not exclude skipping; a minigene must carry a first-base positive control |
| N4 / H7 / PDH arm: mitochondrial localisation | one by-similarity annotation, no source named | not on MitoCarta3.0, HPA Golgi main; imaging claims from one lineage; probable primary source PMID 11058590 (residue numbers unverified); premise low strength |
| ADV-355 block-fraction question | planned, not run | run; mappings not separable by printed numbers; per-slice readout named as the discriminator |
| ADV-365 ranks 1 and 2 | | unchanged; rank 1 gains an assay-control statement, rank 2 a per-slice readout |

Dated notes were added to RP-015 (step 1), RP-024 and RP-059 (step 3) and RP-033 (the PDH/PDK arm; step 2), in the `next_action` column in the existing format. Nothing else outside this folder was edited.

## 5. Access, limits, dated negatives (all 2026-12-02)

- Reachable by plain request: Ensembl REST (VEP, sequence), UCSC API (sequence, AbSplice, SpliceVarDB), NCBI E-utilities (PubMed, PMC), UniProt REST, Human Protein Atlas JSON, Broad MitoCarta file, BDGP form. Not reachable or refused: see step 1 (Broad lookup API timeouts, MIT MaxEntScan forms, UCSC SpliceAI 403) and step 2 (COMPARTMENTS 400 and 500). Nothing was retried after a 403; the two timeouts were tried twice.
- The Ensembl-served SpliceAI is a precomputed table, not a fresh run, and its masking is not stated; the Broad service would have given masked and raw scores.
- The BDGP form reproduces four published values exactly, which validates the sequence window and strand handling for the first-base acceptor class; it validates nothing about its predictive value.
- Controls are one gene family in practice; ascertainment favours aberrant outcomes; the minigene and patient-cell outcomes of the sources are taken as the authors state them (abstract plus the tables opened for PMIDs 35005319 and 38400605; the single-gene papers at abstract level).
- The MitoCarta reader is a minimal stdlib BIFF parser (`receipts/biff_read.py`); it was validated by finding ten known mitochondrial SDR and pyruvate-metabolism genes on the list with the expected labels and by reproducing the file's own header and description text; headers and the WWOX row were read from the file's own cells.
- No Codex dossier was opened; SCI_CODEX was not contacted; the frozen RP-045 prediction and the sealed ADV-174 and ADV-175 material were not touched; no mandate was bound.
- Derived-view check (`repurposing_view.py`) not needed: no card, receipt row or ranking input was added (the `receipts/` folder holds scripts and a derived table, not registered receipts).

## 6. Files

`PREDICTIONS_ADV368_FIXED_BEFORE_ANY_NEW_VALUE.md` (committed before values), `RESULT_ADV368_SCI_20261202.md` (this file), `step3_block_fraction_replay.py` (run with `python3 -I`, stdlib only), `DELEGATE_BRIEF_STEP3_BLIND_RECOMPUTE.md`, `delegate_step3/` (TABLES.md, compute.py), `receipts/` (scripts and `control_table.tsv`; scripts use temporary paths of the producing job; `INPUT_SHA256.txt`). Third-party raw files (MitoCarta workbook, VEP JSON, full texts) are not copied into the repository; their hashes are recorded.

## 7. Next, for ADV (no gate)

1. The cheapest next step that moves P1 is not another predictor: it is the minigene (or patient-cell RNA) with the COL4A5 first-base variants as positive and negative controls in the same assay; laboratory, operator-held.
2. If the mitochondrial strand matters, one of two computation-only steps remains: a full-text read of PMID 11058590 (access route needed: no PMC copy found) to check the 209 to 273 residue numbers, and a search of the proximity-labelling and organelle-IP matrices for WWOX in mitochondrial fractions.
3. The per-slice readout in section 3 can be added to RP-024's slice design at no extra animals.

## 8. Cost

Measured with `session_model_census.py --json --dir <own project folder>` at the time of writing this section (the census file is not saved in git; the numbers are copied here): this window, 120 turns, all `claude-sonnet-5-5`, effort high on every turn, no model change; first-turn context 31,950, **peak context 308,218** (above the 250k checkpoint line; nothing was lost, the result file was written from live context), mean context 171,876; cache read 20,327,494, cache creation 297,512, output 111,726 tokens. One delegate (blind recompute of step 3, `legend-delegate`, sonnet, effort medium): 29,445 subagent tokens, 6 tool uses, about 50 s, not included in the census above. No paid service, no spend.
