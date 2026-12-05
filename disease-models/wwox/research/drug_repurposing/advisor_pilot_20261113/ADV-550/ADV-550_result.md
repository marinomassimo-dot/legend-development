# ADV-550 — two card repairs, the reopen splitter and in-vivo exposure figures (result)

Window: SCI, one bounded increment, 2026-12-05, own worktree `sci-adv550` (branch `worktree-sci-adv550`, main merged at b71a173f0 and again before the final build, see 5). No delegate, no web-fetch helper, no mandate bound, SCI_CODEX not contacted, no link edited. No dose, regimen, concentration or exposure figure of any drug is written here: every card sentence quoted below has its digits replaced by `#`, and removed figures are described by kind, unit and place. Predictions were fixed first in [`predictions_before_reading.md`](predictions_before_reading.md).

Cost (`session_model_census.py --json --dir <own project folder>`): model claude-sonnet-5-5 on all 139 turns, effort high, no mid-run model change, no delegate; birth context 32,463, peak context 249,376, mean context 159,997; cache read 22,000,730 tokens, cache creation 238,670, output 110,220 (measured before the landing commit; the landing itself adds a few turns).

## Headline

1. **Item A done, one ADV-548 KIND A text was wrong and was not used.** Metformin and free Neu5Ac are repaired with the card getting shorter (findings box 317 → 309 characters for metformin and 377 → 374 for Neu5Ac; whole-card text 922 → 914 and 780 → 777). ADV-548's Neu5Ac wording "GM3 and downstream-ganglioside ratios overlapped between the groups" does not match the dossier's own table (the GM3-to-Lac ratio of both affected lines lies above both control lines in cortical neurons and in immature astrocytes), so the card says what the dossier says (what cannot be inferred), not that. Both KIND A fixes of ADV-548 for metformin lengthen the card by about 190 characters, so the FASN/ACC1 sentence went to the dated note (KIND B) and only the PSENEN sentence is corrected in place.
2. **Item B done.** The splitter now recognises any sentence-initial "Reopen"; **11 cards change by construction** (exactly the 11 ADV counted), the other 21 register sentences with "Reopen with|on|at|the|after" sit on cards that already carry a forward block from the comparison table, so their card HTML is unchanged. A regression test fails on the old regex and passes on the new.
3. **Item C done for class (1).** Of 42 cards, **19 print an in-vivo exposure figure (class 1): all 19 figures removed from the card text** (22 places; the dated notes describe them, the dossiers keep them); 22 cards print only in-vitro assay concentrations (class 2, untouched, counted for the operator); 1 card (pyridoxamine) prints two figures that are a measured level of an endogenous metabolite, not an exposure of the drug: left and listed. The 19 figures no longer occur anywhere in the built page.
4. **Rebuild:** 242 cards, 31 changed (11 reopen split + 20 text), new section hash in 5, 0 unreviewed dosing hits, tag/title/strand/role/link targets/labels identical on all 242, Decision box identical.

## 0. Predictions scored (`predictions_before_reading.md`)

| Prediction | Found | Score |
|---|---|---|
| P-A1 at least one ADV-548 KIND A needs a correction | the Neu5Ac sentence: "ratios overlapped between the groups" is not what the dossier table shows (3 cell types × 2 ratios: overlap in 3 of 6 comparisons only) | hit |
| P-A2 at least two of four KIND A texts lengthen the card | both metformin KIND A texts lengthen (about +190 and +130 characters when the FASN sentence is written with its PMID inside it); the Neu5Ac S2 lengthens by 68 but S3 shortens by 71 | hit (resolved by KIND B on the FASN/ACC1 sentence) |
| P-A3 the Neu5Ac plasma figure needs no generator change | correct: a register edit; the figure stays in the dossier digitisation table | hit |
| P-B1 11 to 60 cards change | exactly 11 (21 more sentences are on cards whose forward block already comes from a table) | hit at the lower edge |
| P-B2 no gain of internal text, no lost sentence | 10 of 11: the old forward text (the research question) moves to the "Research question" paragraph of the detail block, the Reopen sentence moves to the forward block; for 1 (N-acetyl-D-mannosamine) the card had no forward block and gains one (the card has no question). Nothing is printed twice and no sentence disappears | hit |
| P-B3 old generator fails the new test, new passes, old tests pass | confirmed with a copy of the scripts folder carrying the old regex: 1 failure (first at "Reopen with"), 10 other tests ok; new: 11 of 11 | hit |
| P-C1 at least 70 percent of figures are class 2 | 42 of 63 distinct figures (66.7 percent) | **refuted, narrowly** |
| P-C2 class 1 on at most 12 cards | 19 of 42 cards | refuted |
| P-C3 at least 3 figures unclassable | 2 (pyridoxamine); memantine's reference level classed (1) through the cycle register line that calls it an adult cerebrospinal-fluid reference | refuted |
| P-C4 at least one sentence unreadable after removal | one (celecoxib: the next sentence "The pediatric model reuses the adult cohort" lost its referent, so the sentence is kept as a source statement without the level) and seven where the removed figure made a comparison (kept as "below"/"lower") | hit |
| P-R1 / P-R2 242 cards, 0 unreviewed dosing hits | yes / yes | hit |

## 1. Item A — metformin and free Neu5Ac

Method: the two-kind method of ADV-547 (KIND A = correct to what the cited source says, identifier inside the sentence, passage quoted; KIND B = delete, moved to the dated note, nothing deleted from history). Sources re-opened on 2026-12-05 through the Europe PMC full-text route (no challenge page met): Dimas 2019, PMID 31063129 (PMC6504237); Sabir 2025, PMID 40804080 (PMC12350760). Dossier lines read: `metformin/native_targets_and_disposition_20261127.md` (GSE158684 row), `metformin/wwox_ampk_nuclear_coverage.tsv`, `n_acetylneuraminic_acid/sialin_line_countercheck_20261126.md`. The ADV-548 exact-test log (`LOG_psenen_exact.txt`) was read, not rerun.

| # | Card | Old sentence | New sentence | Kind | Source locator (passage quoted) | Characters old → new |
|---|---|---|---|---|---|---|
| A1 | metformin | PSENEN RNA falls in the assigned neuronal pools and rises in OPC assignments. | In one nuclei pool per genotype (GSE######, P## mouse hippocampus), PSENEN RNA per million UMIs is lower in the excitatory and inhibitory assignments and higher in the OPC assignment, with no replicate. | A (corrected, identifier inside) | GSE158684 series record: "hippocampal nuclei isolated from S-Control ... and S-KO ...", one control and one knockout matrix; dossier row: "Two nuclear pools, one per genotype. Marker-class pseudobulk CPM"; table `wwox_ampk_nuclear_coverage.tsv`: gene UMIs for the three assignments, same direction as the per-million values; dossier: "Neither an OPC PEN2 deficit nor an across-lineage ACACA deficit is established" | 77 → 202 (A1 and A2 together 210 → 202) |
| A2 | metformin | The developmental reference detects ACC# Ser## and the FASN control distinguishes first ensheathment from existing sheath thickness. | (deleted; the card has no sentence in this place) | B | FASN clause overstated: Dimas 2019 (PMID 31063129), Olig2-Cre Fasn conditional knockout, n = 3 mice per arm: "P14 optic nerves of mutant mice displayed a higher percentage of axons not-yet encased by myelin compared to controls" with no g-ratio difference in that nerve (supplement figure legend), but "Overall hypomyelination at P14 in cMU as shown by g-ratio analysis" in the spinal cord (Fig. 3c legend). ACC1 clause: the site is only in Table S2 of Hardt 2023 (PMID 37594553), not opened; unverified, not shown wrong | 130 → 0 |
| A3 | free Neu5Ac | A comparison across donors shows why mature ganglioside and NCAM-associated chemistry must be measured separately from GM# and the free parent. | In iPSC-derived neural cells from two SLC##A#-deficient and two healthy donors (PMID ########), one GM# ratio or elevated free parent does not show mature ganglioside product, which must be measured separately. | A, with the NCAM clause B | Sabir 2025 (PMID 40804080): "iPSC-derived neural cell types from two individuals with FSASD, each harboring distinct SLC17A5 variants, and compared them to cells from two healthy donors"; the text has no occurrence of NCAM (searched in the full text, 2026-12-05); dossier: "Neither global hyposialylation nor successful mature product formation can be inferred from a single ratio or elevated whole-cell free parent" | 143 → 211 |
| A4 | free Neu5Ac | The two NANS-deficient siblings' sampled plasma maxima around # µmol/L leave oral CNS exposure and a WWOX-specific deficit unresolved. | Oral CNS exposure and a WWOX-specific deficit remain unresolved. | B (figure removed; ADV-548's KIND B text) | Tran 2021 (PMID 34258226): the main text prints no level, only "Oral administration of free NeuNAc increased plasma free NeuNAc over 2 h after supplementation and decreased rapidly within the same day (Day 1; Fig. S1 A)"; the card's figure was digitised by the programme from the supplementary panel (`pediatric_plasma_digitization.tsv`, untouched) | 134 → 64 |

Card totals (visible card text, characters): metformin 922 → 914; free Neu5Ac 780 → 777. Findings box: metformin 317 → 309, Neu5Ac 377 → 374 (the box still ends with "Retained as a tracer and mechanistic comparator."). Neither card lengthens.

**Why A1 and A3 differ from ADV-548's KIND A text.** (i) A1: ADV-548 wrote raw gene UMI counts per pool; the two pools differ in depth (about 12.4 and 10.3 million total UMIs in the excitatory assignment), so the card now states the per-million direction the dossier prints and keeps the replicate limit; the raw counts "14 and 31" stay in the dossier line quoted. (ii) A3: ADV-548's clause "GM3 and downstream-ganglioside ratios overlapped between the groups" is only true of 3 of the 6 cell-type × ratio comparisons in the dossier table (the downstream-to-GM3 ratio overlaps in cortical neurons and immature astrocytes and separates in mature astrocytes; the GM3-to-Lac ratio separates in cortical neurons and immature astrocytes and overlaps in mature astrocytes), so a general "overlapped" would be a new error. The card keeps what the dossier says cannot be inferred. (iii) the ADV-548 KIND A text for the FASN sentence adds about 130 characters; the assignment forbids lengthening the card, so the whole sentence was moved (KIND B) and the corrected FASN reading is recorded in the dated note [`metformin/reviewed_delta_20261205.md`](../../continuous_compounds/metformin/reviewed_delta_20261205.md) for a later sentence that carries the PMID inside it.

Not touched: sultiame S3 (absence sentence without a search record), RT001 S2 and the Hardt supplement: named by ADV-548 for later rounds, no source opened here.

## 2. Item B — reopen splitter

Change: `framework/scripts/repurposing_compound_analyses.py`, in `render_card`: `(?=Reopen\s+(?:for|when|if)\s+)` → `(?=Reopen\s+\w)` (sentence-initial "Reopen" followed by any word; the register census gives for|136, with|24, on|4, when|3, at|2, the|1, after|1, if|1, so the explicit list of the assignment and the general form give the same 11 changed cards today; the general form also covers "Reopen once", "Reopen only"). Test: `test_a_reopen_sentence_goes_to_the_forward_block_whatever_word_follows_reopen` (eight openers; one count of the sentence per card; a "Reopen" inside a sentence leaves the paragraph whole). Verified on a copy of the scripts folder with the old regex: the new test fails ("Park pending a test. Reopen with a matched readout." stays in the findings box); the other 10 tests pass on both.

Census (172 cards hold a sentence that starts with "Reopen"; 140 are split by the old regex): 32 cards are not split by it; 21 of those have a comparison-table forward block and a "Why it matters" box already, so the card HTML is byte-identical; 11 change:

| card | last sentence of the old findings box | last sentence of the new findings box | old forward block (first sentence) | new forward block (first sentence) | card characters |
|---|---|---|---|---|---|
| d_cycloserine | Reopen the mechanism for a measured reserve-by-exposure comparison with direct release, late charge and evoked ... | ...native entorhinal decay shortened with no detected peak effect. | Does the effect change sign when co-agonist reserve is matched and initial recruitment is preserved? | Reopen the mechanism for a measured reserve-by-exposure comparison with direct release, late charge and evoked ... | 739 → 757 |
| edaravone | Reopen at measured neural exposure for an early lipid-specific effect and preserved maturation or patterned function. | Neither establishes native WWOX membrane oxidation. | Does measured free drug suppress native phospholipid peroxide propagation before a rise in GSH or GPX# activity ... | Reopen at measured neural exposure for an early lipid-specific effect ... | 767 → 785 |
| guanfacine | Reopen on measured low-exposure selective suppression of excess recurrent activity ... | The rat CA# result was on a much lower concentration scale, with uncertain neural transfer. | In juvenile WWOX superficial cortex, can measured exposure improve recruitment and preserve inhibition ... | Reopen on measured low-exposure selective suppression ... | 910 → 928 |
| l_tryptophan | Reopen with measured local exposure and source-resolved products ... | Adult samples establish tissue delivery but leave precursor origin unresolved. | At matched free precursor and competing amino acids, does WWOX alter allocation ... | Reopen with measured local exposure and source-resolved products ... | 696 → 714 |
| mefloquine | Reopen on direct native Wwox coupling and spatial bursts under an orthogonal Gjd# perturbation ... | Cortical GJD# RNA did not show a robust shift under library omissions. | Does verified reduction of native interneuron junctional conductance change spontaneous Wwox burst spread ... | Reopen on direct native Wwox coupling and spatial bursts ... | 856 → 874 |
| menaquinone_4 | Reopen with measured neural hydroquinone, native lipid or GAS# engagement and matched function. | The dietary isotope comparison separates intact delivery from side-chain rebuilding, and FSP# can supply hydro... | Does reduced MK-# suppress native lipid oxidation and restore glial or circuit function at verified exposure ... | Reopen with measured neural hydroquinone, native lipid or GAS# engagement ... | 777 → 795 |
| miglustat | Reopen on isomer-resolved native excess with selective lipid turnover ... | Human NPC CSF monohexosylceramide changes leave the individual isomers unresolved ... | At measured neural exposure, does reduced GlcCer synthesis outweigh slower GBA#-dependent clearance ... | Reopen on isomer-resolved native excess with selective lipid turnover ... | 861 → 879 |
| n_acetyl_d_mannosamine | Reopen with measured neural parent and preferential restoration of an absolute product ... | ...about ### times the highest reported GNE phase # oral group geometric peak. | (no forward block) | Reopen with measured neural parent and preferential restoration of an absolute product ... | 609 → 636 |
| n_acetylglucosamine | Reopen at measured neural exposure for more new sheaths and improved conduction. | In a genetic comparator, motor behavior improved without detectable restoration of myelin markers. | Can intact precursor increase branched glycans and surface PDGFRα in WWOX oligodendrocyte-lineage cells ... | Reopen at measured neural exposure for more new sheaths and improved conduction. | 956 → 974 |
| nicotinic_acid | Reopen with measured neural substrate and route-resolved NAD recovery ... | Adult formulation peaks vary over ##-fold in one crossover. | At the same measured exposure, does nicotinic acid restore WWOX neural NAD and functional recovery ... | Reopen with measured neural substrate and route-resolved NAD recovery ... | 715 → 733 |
| riluzole | Reopen with measured free neural exposure and a fixed-input clearance result ... | A synthetic replay shows why an early glutamate decline cannot establish net clearance. | At measured free exposure, does a shorter glutamate tail after fixed input reflect greater uptake ... | Reopen with measured free neural exposure and a fixed-input clearance result ... | 741 → 759 |

Accounting (script `ADV-550/section_compare.py`, sentence level, all three places of each card): no card gains internal text and none loses a sentence. The only new tokens are the paragraph label "Research question" (the old forward sentence moves into that existing detail paragraph, as on every card that has a Reopen sentence split by the old code) and, for N-acetyl-D-mannosamine, the forward-block heading. The Reopen sentence is printed once on every card, before and after. The card gains 18 characters (the label) on ten cards and 27 on the one that had no forward block; this is a by-construction change of the same kind as ADV-515's, not an added claim.

## 3. Item C — the 42 cards of `ADV-548/LOG_figure_scan.txt`

Classification by context in the card and in the compound's dossier (replicate unit and species are in the dossier line named in the register line). A figure is one printed value or range (a range and a figure printed twice on one card count once). Counts: **63 figures: class 1 = 19, class 2 = 42, not classable = 2**.

| Class | Cards | Figures |
|---|---|---|
| (1) in-vivo exposure: removed | acetyl-L-carnitine, amiloride, baricitinib, celecoxib, etifoxine, idebenone, meclizine, memantine, methsuximide, nalfurafine, nicotinamide, free Neu5Ac, phenytoin, salbutamol, sodium phenylbutyrate, sodium selenate, terazosin, trehalose, 2-deoxy-D-glucose | 19, one per card (22 places: etifoxine and salbutamol print it in the checkpoint line and again in the comparison table) |
| (2) in-vitro assay concentration: not touched | acadesine, acetoacetate, acipimox, alpha-tocotrienol, amantadine, baclofen, calcitriol, cannabidiol, carbamazepine, edaravone, lamotrigine, losigamone, mefloquine, mitapivat, N-acetyl-D-mannosamine, piracetam, propionate, radiprodil, remacemide, spermidine, valnoctamide, miglustat, plus the class 2 figures on idebenone, meclizine, nalfurafine, nicotinamide, phenytoin, salbutamol, sodium phenylbutyrate, terazosin, trehalose, 2-deoxy-D-glucose | 42 |
| not classable: left and listed | pyridoxamine | 2: an eight-week change in adult plasma methylglyoxal (nM-type) and a spinal methylglyoxal difference in a mouse study (nM-type): measured levels of an endogenous metabolite as a pharmacodynamic readout, not an exposure of the drug; ADV decides |

Cards with only class (1): 9 (they leave the scan: 42 → 33 cards with a unit-bearing figure); cards with both: 10; class (2) only: 22; pyridoxamine only: 1.

Every figure (class 1 listed with its place; class 2 listed by kind). "Place" is the register line; units are described, never copied:

| Card | Figure | Class | Reason from context | Action |
|---|---|---|---|---|
| acadesine | neural bath, mM-type | 2 | bath of an ex vivo probe | none |
| acetoacetate | functional IC50 in proteoliposomes, mM-type; two assay chloride levels, mM-type | 2 | VGLUT proteoliposome assay (dossier row 1) | none |
| acetyl-L-carnitine | a median plasma level (µM-type) of acetylcarnitine after oral use in a higher-dose healthy group | 1 | measured plasma level in people | sentence removed whole |
| acipimox | C2C12 nominal level, mM-type | 2 | culture | none |
| alpha-tocotrienol | two EC50 values in Q7 cells, µM-type | 2 | cell assay | none |
| amantadine | assay magnesium level, mM-type | 2 | recombinant assay condition | none |
| amiloride | a mean total plasma peak (µM-type) in adolescents with cystic fibrosis | 1 | measured plasma level | figure removed, fold kept |
| baclofen | racemic wrapping bath, µM-type | 2 | bath | none |
| baricitinib | a CSF median (nM-type) in five children with another disease | 1 | measured CSF level | figure and conversion parenthesis removed |
| calcitriol | two nominal culture levels, nM-type (a range and one level) | 2 | cultures | none |
| cannabidiol | nominal slice level, µM-type | 2 | epileptic rat slices | none |
| carbamazepine | two cell-system levels, µM-type | 2 | PC12 and an independent cell system | none |
| celecoxib | an adult lumbar CSF mean maximum (ng/mL-type) in 9 adults | 1 | measured CSF level | figure removed; sentence kept as a source statement |
| edaravone | nominal level, µM-type | 2 | PC12 culture | none |
| etifoxine | an estimated adult unbound plasma level (nM-type), twice | 1 | estimated level in people | removed in both places |
| idebenone | a mouse CSF range (nM-type) | 1 | measured CSF level in mice | sentence removed whole |
| idebenone | acute neuronal comparison, µM-type; ATP response level, nM-type | 2 | cell and slice assays | none |
| lamotrigine | two levels, µM-type | 2 | juvenile cortical field slice and adult hippocampus (circuit.md: prefrontal slice, male rat) | none |
| losigamone | level in rat stellate cells, µM-type | 2 | cell assay | none |
| meclizine | pediatric day-14 mean total plasma range (µM-type) | 1 | measured plasma level | figure removed; "are lower" |
| meclizine | neuronal OCR nominal level, µM-type | 2 | cell assay | none |
| mefloquine | juvenile rat slice level, µM-type | 2 | slice | none |
| memantine | a reference level (µM-type) the model uses; the cycle register calls it an adult cerebrospinal-fluid reference | 1 | "level quoted as a clinical or exposure reference" | figure removed |
| methsuximide | an estimated systemic free exposure range (µM-type) | 1 | estimated level in people | figure removed |
| mitapivat | purified PKM2 response, nM-type | 2 | recombinant enzyme | none |
| N-acetyl-D-mannosamine | nominal bath, mM-type | 2 | cell bath | none |
| free Neu5Ac | two siblings' sampled plasma maxima (µmol/L-type), digitised | 1 | measured plasma level in two children | removed (A4) |
| nalfurafine | adult dialysis cohort mean total plasma level (nM-type) | 1 | measured plasma level | sentence removed whole |
| nalfurafine | fibre-formation level; nominal half-effect on dopamine release, both nM-type | 2 | mixed glia and acute release assays | none |
| nicotinamide | adult mean CSF level (µM-type, 19 labeled follow-ups) | 1 | measured CSF level | figure removed |
| nicotinamide | SARM1 probe signal level, µM-type; nominal neurite test level, mM-type | 2 | assays | none |
| phenytoin | acute pediatric free plasma range (µM-type) | 1 | measured plasma level | sentence removed whole |
| phenytoin | nominal juvenile rat cortical level, µM-type | 2 | slice | none |
| piracetam | two levels in rat CA1 and a different preparation, µM-type | 2 | slices | none |
| propionate | human neurite level, µM-type | 2 | culture | none |
| pyridoxamine | adult plasma methylglyoxal change and a spinal methylglyoxal difference, nM-type | not classable | endogenous metabolite, not the drug | left, listed |
| radiprodil | illustrative bath level, nM-type | 2 | model point from curve parameters | none |
| remacemide | nominal level, µM-type, printed twice | 2 | synaptosome and slice assays | none |
| salbutamol | pediatric dry-powder total plasma peak (nM-type), twice | 1 | measured plasma level | figure removed in both places; "below" |
| salbutamol | rat culture condition, nM-type | 2 | culture | none |
| sodium phenylbutyrate | older group's mean sampled parent peak, total plasma (µM-type) | 1 | measured plasma level | figure removed; "below" |
| sodium phenylbutyrate | apparent recombinant PDK2 Ki, µM-type | 2 | recombinant assay | none |
| sodium selenate | a bound on mean parent (µM-type) from adult week-24 CSF total selenium | 1 | derived from CSF samples in people | figure removed |
| spermidine | nominal level, nM-type | 2 | source-data replay of a culture figure | none |
| terazosin | reported adult lumbar mean (nM-type) | 1 | measured CSF level | clause removed |
| terazosin | nominal level, µM-type | 2 | cell assay | none |
| trehalose | oral macaque CSF mean (µM-type) | 1 | measured CSF level in macaques | figure removed; "below" the bath |
| trehalose | lowest identified preconditioning bath, µM-type | 2 | bath | none |
| 2-deoxy-D-glucose | adult epilepsy mean peak blood levels (µM-type range) | 1 | measured blood level | figure removed; "below" |
| 2-deoxy-D-glucose | nominal slice exposures, mM-type range | 2 | slices | none |
| valnoctamide | CA1 level, mM-type | 2 | slice | none |
| miglustat | nominal juvenile neurite response, µM-type | 2 | cell assay | none |

**Residual for ADV (not touched, ADV decides).** (a) Ten sentences on ten cards print a fold ratio that ties an in-vitro level to an in-vivo level, without a unit (acadesine, acipimox, amiloride, baclofen, dantrolene, guanfacine, l-theanine, miglustat, sodium phenylbutyrate, soticlestat; scan `fold_scan.py`): they allow back-calculation only if the in-vitro level is also printed; they are not unit-bearing figures. (b) The 42 class 2 figures are counted for the operator. (c) The scan pattern misses units outside its list (for example mass per litre or per gram); a broader scan of the 242 cards was not run in this round. (d) Research-report PDFs linked from cards (baricitinib's note says one is older than the repair) were not opened or edited.

### Sentence ledger, class (1) (old → new; kind B throughout; locator = the dossier files of the compound, where the figure stays)

| Card | Old (digits masked) | New | Locator |
|---|---|---|---|
| acetyl-L-carnitine | Adult median plasma C# after oral use was ##.# µM in the higher-dose healthy group. | (removed) | `acetyl_l_carnitine/oral_plasma_comparison.tsv`, `stage_exposure_and_disposition_20261126.md` |
| amiloride | The #.#### µM mean total plasma peak in adolescents with cystic fibrosis is about ###-fold below the nominal mouse cortical ASIC IC##. | The mean total plasma peak in adolescents with cystic fibrosis is about ###-fold below the nominal mouse cortical ASIC IC##. | `amiloride/comparisons.tsv` |
| baricitinib | ... baricitinib was measurable in cerebrospinal fluid: median about ##.# nM across ## samples (our molar conversion of the paper's three-figure mass-concentration median; the paper does not say whether this is total or free drug), about ## to ##% of the blood level ... ; "... it calls the cerebrospinal fluid figure a total concentration" | ... measurable in cerebrospinal fluid across ## samples (the paper does not say whether this is total or free drug), about ## to ##% of the blood level ...; "... the cerebrospinal fluid level ..." | `baricitinib/comparisons.tsv`; Frémond 2023, PMID 37171742 |
| celecoxib | The adult lumbar CSF mean maximum was #.# ng/mL in # adults with samples. | The adult lumbar CSF data come from # adults with samples. | `celecoxib/evidence_and_disposition_20261127.md` |
| etifoxine (line) | Estimated adult unbound plasma parent is #.## nM. | (removed) | `etifoxine/comparisons.tsv` |
| etifoxine (table) | Human free plasma parent is estimated at #.## nM. Tspo declines in bulk ... | Tspo declines in bulk ... | same |
| idebenone | Oral mouse CSF contained #–## nM parent. | (removed) | `idebenone/exposure_and_disposition_20261126.md` |
| meclizine | ... while the unadjusted pediatric day-14 mean total plasma values convert to #.###–#.### µM. | ... while the unadjusted pediatric day-14 mean total plasma values are lower. | `meclizine/exposure_replay.tsv` |
| memantine | At a #.## µM reference, predicted NMDA charge block differed by only ... | At a reference level, predicted NMDA charge block differed by only ... | `memantine_20261123/` and the cycle register memantine rows |
| methsuximide | Estimated systemic free exposure was ##–### µM, compatible with a partial native relay effect ... | Estimated systemic free exposure was compatible with a partial native relay effect ... | `methsuximide/README.md`, `comparison.tsv` |
| nalfurafine | An adult dialysis cohort reached mean total plasma #.#### nM. | (removed) | `nalfurafine/comparisons.tsv` |
| nicotinamide | The released adult data give ##.## µM mean CSF in ## NAM-labeled follow-ups, and a SARM1 base-exchange probe registers a signal at ##.## µM. | The released adult data give a mean CSF level in ## NAM-labeled follow-ups, and a SARM1 base-exchange probe registers a signal at ##.## µM. | `nicotinamide/turnover_and_disposition_20261127.md` |
| phenytoin | Acute pediatric free plasma was #.##–##.## µM. | (removed) | `phenytoin/pediatric_exposure_20261127.md` |
| salbutamol (line) | ... mean total plasma peak was #.## nM versus a ## nM positive sampled salbutamol condition in an unrelated rat culture. | ... mean total plasma peak was below a ## nM positive sampled salbutamol condition in an unrelated rat culture. | `salbutamol/source_values.tsv`, `exposure.tsv` |
| salbutamol (table) | Pediatric dry-powder total plasma peak was #.## nM and a distinct rat culture salbutamol response was sampled at ## nM. | Pediatric dry-powder total plasma peak was below the ## nM at which a distinct rat culture salbutamol response was sampled. | same |
| sodium phenylbutyrate | The older group's mean sampled parent peak was ### µM total plasma versus an apparent recombinant PDK2 Ki of ### µM. | The older group's mean sampled parent peak in total plasma was below an apparent recombinant PDK2 Ki of ### µM. | `sodium_phenylbutyrate/exposure_and_disposition_20261127.md` |
| sodium selenate | Mean adult week-24 CSF total selenium limits mean parent to at most #.### µM in those samples. | Mean adult week-24 CSF total selenium bounds mean parent from above in those samples. | `sodium_selenate/speciation_and_disposition_20261127.md` |
| terazosin | The reported adult lumbar mean is #.## nM and juvenile free neuronal exposure is unresolved. | Juvenile free neuronal exposure is unresolved. | `terazosin/first_comparison.md`, `exposure_comparison.tsv` |
| trehalose | Oral macaque CSF mean is about #.# µM, while the lowest identified neural preconditioning bath is ### µM. | Oral macaque CSF mean is below the lowest identified neural preconditioning bath of ### µM. | `trehalose/route_and_flux_20261126.md` |
| 2-deoxy-D-glucose | Adult epilepsy mean peak blood levels were #.#–##.# µM, compared with the nominal #–## mM slice exposures. | Adult epilepsy mean peak blood levels were below the nominal #–## mM slice exposures. | `two_deoxy_d_glucose/glycolytic_reserve_and_disposition_20261127.md`, `exposure.tsv` |

The "below"/"lower" rewordings state the comparison that the removed figure made against the in-vitro level kept in the same sentence (same unit, removed figure wholly below it); no new source and no new clause. Where the sentence was the figure alone (acetyl-L-carnitine, etifoxine line, idebenone, nalfurafine, phenytoin) it was removed whole, and no later sentence refers to it (celecoxib was the one that did, hence its rewording). The in-vivo level of the etifoxine and salbutamol dossier stays in `comparisons.tsv` and `source_values.tsv` in other units.

Dated notes written (one per compound, no figure in any of them): `continuous_compounds/<slug>/reviewed_delta_20261205.md` for the 17 other compounds above and for metformin and free Neu5Ac (with source passages), and `memantine_20261123/reviewed_delta_20261205.md`.

## 4. Changed cards by item (31)

- **Item A (2):** metformin, n_acetylneuraminic_acid.
- **Item B (11):** d_cycloserine, edaravone, guanfacine, l_tryptophan, mefloquine, menaquinone_4, miglustat, n_acetyl_d_mannosamine, n_acetylglucosamine, nicotinic_acid, riluzole (edaravone, miglustat and n_acetyl_d_mannosamine also print class 2 figures, untouched).
- **Item C (18; the 19th class (1) card, free Neu5Ac, is counted under A):** acetyl_l_carnitine, amiloride, baricitinib, celecoxib, etifoxine, idebenone, meclizine, memantine, methsuximide, nalfurafine, nicotinamide, phenytoin, salbutamol, sodium_phenylbutyrate, sodium_selenate, terazosin, trehalose, two_deoxy_d_glucose.
- Net: 11 + 2 + 18 = 31; the three groups do not overlap.

Card text characters before → after (whole visible card text): acetyl_l_carnitine 794 → 710; amiloride 1233 → 1223; baricitinib 5011 → 4912; celecoxib 813 → 798; etifoxine 1343 → 1243; idebenone 803 → 762; meclizine 1373 → 1357; memantine 1298 → 1296; metformin 922 → 914; methsuximide 844 → 833; n_acetylneuraminic_acid 780 → 777; nalfurafine 1314 → 1252; nicotinamide 1247 → 1245; phenytoin 958 → 911; salbutamol 1431 → 1426; sodium_phenylbutyrate 898 → 893; sodium_selenate 710 → 701; terazosin 1237 → 1191; trehalose 861 → 847; two_deoxy_d_glucose 801 → 780. No card of A or C gets longer.

## 5. Rebuild and checks

Build: `repurposing_shareable_package.py --pages-out` (the `repurposing_view.py package` route of the order), once on the landed main 1b9d1f80e (ADV-551 included; built in a detached worktree) and once on this branch after merging that main (merge commit f3e704a8a). Section check (`ADV-464/section_check.py`, `LOG_section_check.txt`):

| | cards | section sha256 | bytes |
|---|---:|---|---:|
| landed main 1b9d1f80e | 242 | `b185be0475b695bbda8f364eb0e18c76dcb66879131c061b8c55cd3730c25da8` | 486,494 |
| this branch (the expected hash of the next deploy, if main does not move) | 242 | `32b8b580d0e96cb29b884923f7cf41238eebe4fa82e69709a2db4c8252934d73` | 486,325 |

Added cards 0, removed 0, changed 31 (the list of section 4). Earlier base of the same work (main at b71a173f0, before ADV-551 landed) was `6774570bebf37491cdca9310dd926e00928656aafd916803412a4172f631aaf9`; the 31 changed cards are the same on both bases.

- **Tag, title, strand, role, link targets, link labels:** identical on all 31 changed cards (`compare_cards.py`, `LOG_compare_cards.txt`: 31 lines, every line "DIFFERENT []"); the Decision box is present before and after on idebenone and trehalose, the only changed cards that carry one; the other 211 cards are byte-identical.
- **Dose scan** (`ADV-476/dose_scan.py --reviewed`, `LOG_dose_scan.txt`): `TOTAL unreviewed dosing hits: 0 | reviewed non-dosing hits: 5 | files scanned: 42`.
- **Figure scan** (`ADV-548/figure_scan.py`, `LOG_figure_scan_after.txt`): cards with a unit-bearing figure 42 → 33; none of the 19 class (1) figures occurs anywhere in the built page (checked on every page file against the figure strings, which are kept out of this repository).
- **Own files:** a scan of this result, the predictions and the 20 dated notes for number-plus-unit patterns finds none.
- **Structured-data integrity** (`scripts/test_structured_data_integrity.py`, read before committing): Ran 5 tests, OK.
- **Tests, final lines:** `test_repurposing_compound_analyses.py`: "Ran 11 tests in 0.013s" / "OK" (10 existing plus the new one). `test_repurposing_view.py`: "Ran 241 tests in 944.515s" / "OK" (the last output lines are the browser-fixture lines of the suite; exit status 0). `repurposing_view.py check`: "view is current (full, it)" and "view is current (shareable, en)", exit 0. All three run on the merged tree (f3e704a8a).

## 6. Validation rule

- **Decision named:** whether the next deploy carries the two repaired cards, the reopen split and the removal of in-vivo exposure figures; the expected section hash.
- **Minimum useful result (met):** two cards repaired with a shorter text; 11 cards by construction; 19 exposure figures out of the card text; the expected hash in 5.
- **GO action:** merge and deploy; ADV decides the 42 class 2 figures, the ten fold-ratio cards, the two pyridoxamine figures and whether a broader unit scan is wanted; the three ADV-548 unverified items (Hardt supplement, RT001 S2, sultiame S3 search record) remain for a later round.
- **NO-GO consequence:** the two cards keep a direction claim on one pool per genotype, a tissue-specific FASN reading stated generally, an NCAM statement without a measurement and a digitised plasma figure; 11 cards keep the reopening condition inside the findings; 19 cards print an exposure figure.
- **Inconclusive use:** the pyridoxamine classification (endogenous metabolite level) stays open until ADV rules; the class 1/class 2 split rests on the card and dossier context read here, not on a second reader.

## Files in this folder

`predictions_before_reading.md`, this result, `section_compare.py` (sentence accounting of the card sections), `LOG_*` of the checks named in 5.
