# ADV-549 — blind re-read of six cards after the two-kind repair (campaign advisor_pilot_20261113)

Measured cost (session_model_census.py --json on this window project folder, at writing): 98 turns, claude-sonnet-5-5, effort high, peak context 217,232 tokens, cache read 11.45 M, output 48.9 k, no delegate.
Window: SCI (orchestrator by stated assumption), no mandate bound, no delegate, own worktree `sci-adv549`.
Build read: main `4e05f3cfc` (identical card text to the landed `f0dd25d83`; the ADV-547 section hash `6774570b...` is the assignment's; I did not recompute it). Pages build:
`repurposing_shareable_package.py --pages-out`, `index.html` sha256 `2c890e23e4b068fd1854e73f34058560bd396fb5e5e079e316745b9ec4fb1ef0` (built twice, at `f0dd25d83` and at `4e05f3cfc`: same hash). Cards read as `analysis-<name>` articles.
Order kept: (1) card text read; (2) predictions written to `ADV-549_predictions.md` before any source was re-opened; (3) sources re-opened; (4) THIS table written; (5) only then ADV-545_result.md, the ADV-547 files, the `repair_adv547` notes and the 2026-12-05 `reviewed_delta` files were opened (section 6).
No dose, concentration or amount of any drug appears below; where a source states one it is described as "a level".
Retrieval depth is stated per source: BODY = full text opened (PMC XML via NCBI efetch, or the held operator-supplied text); ABSTRACT = abstract record only.
Access results: OUP publisher page for PMID 33914858 returned a Cloudflare challenge (403) and was not retried; the held, operator-supplied full text in `files/fulltext/` was read instead. Europe PMC full-text endpoint returned 500 for one record (PMC2269337) and an error stub for several others; NCBI efetch served them. PMC2269337 (PMID 10332104) returns an abstract-only record (no body).

## 1. Predictions (fixed earlier; see `ADV-549_predictions.md`)

7 to 11 faults on the six cards; non-convergence expected on tiagabine and nicotinamide riboside; convergence expected on carisbamate, PEA, citicoline.
Result against that: 7 findings (4 clear + 3 minor), concentrated on exactly tiagabine and nicotinamide riboside (+ riboflavin, + one minor on carisbamate); PEA and citicoline clean; and the fault TYPE differs from my prior (no wrong number was found; all are missing referents or missing identifiers). Prior explanation (b) "a deleted clause leaves a dangling referent" was right for tiagabine; explanation (a) "number corrected but unit or panel undefined" was not observed.

## 2. Sentence table (the "What the analysis found" paragraph and the first block, per card)

Verdict key: C confirmed, O overstated, X opposite, N not in source, R no referent for an outside reader. Depth: B body, A abstract.

### 2.1 Tiagabine hydrochloride (decision: parked)

| # | Claim in the card | Unit / species / comparator beside it | Source and depth | Verdict |
|---|---|---|---|---|
| T-a | Eight healthy adults: paired-pulse inhibition weaker at 3 ms, stronger at 160 ms (Werhahn 1999, PMID 10332104) | 8 volunteers; motor-cortex magnetic stimulation; before vs about 2 h after one ingestion, no placebo arm stated in the abstract (the card does not claim one) | A (PMC record has abstract only) | C. Card omits "motor cortex" and that 3 ms is the subthreshold-conditioned test; an outside reader gets "paired-pulse inhibition" with no region. Not counted as a fault |
| T-b | Rat CA1 slices: suppression of the population spike after a 100 Hz train enhanced (Jackson 1999, PMID 10085346) | rat hippocampal slices, extracellular population spikes, drug vs control | A (no PMC record) | C |
| T-c | "Source-reviewed additions of 2026-12-05 (open full text; one is a preprint) do not change this card's deferred status" | no identifier in the sentence | none openable: the sentence names no paper | **R** (fault T1). A reader cannot find which additions; "open full text" is also not checkable. Candidate KIND B delete or KIND A with identifiers |
| T-d | Human PET (Frankle 2009, PMID 18615011) used flumazenil, a tracer of the GABA-A benzodiazepine site, so did not measure GAT-1 occupancy | 8 healthy subjects; PET baseline vs after tiagabine | B (PMC2754778) | C (the paper states its tracer is benzodiazepine-site specific and that GAT1 was blocked, not imaged) |
| T-e | "No human GAT-1 occupancy by tiagabine was found in PubMed on 2026-12-05 (three abstract-level queries)" | negative: date and corpus given, query strings not given | my own PubMed queries today: "tiagabine GAT-1 occupancy PET" 0 hits; "GABA transporter 1 radioligand PET human" 4 hits, the relevant one (PMID 41945380, April 2026) reports the first brain-penetrant GAT-1 radioligands in non-human primates only | C as a statement (holds on my re-run; consistent with the first-ligand paper). **Minor fault T2**: Three-checks clause 3 asks "not found after: strings, corpus, date"; the strings are absent. KIND A |
| T-f | Heterozygous S295L GAT-1 mice (bioRxiv, PMID 41648160; replicate counts not printed): synaptosomal uptake about half of wild type | mouse brain synaptosomes, 2 to 4 months; Fig. 1A: 3641 vs 7255 CPM | B (PMC12871680) | C (50.2 %). "replicate counts not printed" also C: the PMC text has no Methods |
| T-g | ... difference from wild type disappeared when GAT-1 was blocked (Fig. 1A) | same panel, GAT-1 blocker condition 2098 vs 2042 CPM | B | C |
| T-h | ... baseline extracellular GABA (prefrontal cortex microdialysis) comparable at one month, higher at seven | mouse PFC; Fig. 1C/1D | B | C (comparable at one month; significantly higher at baseline at seven) |
| T-i | ... evoked inhibitory currents decay more slowly, with tiagabine lengthening them much less than in wild type | cortical slices, pyramidal neurons; Fig. 2A: median decay 57.5 vs 34.3 ms; blocker effect 34 % vs 110 % | B | C |
| T-j | Mice (PMID 37501613; animals as units): NO-711, a tool GAT-1 blocker not tiagabine, provoked spike-and-wave discharges in wild type and in partial-loss mice; homozygous knockouts no effect; Fig. 2H legend reports a significant test across drug conditions in them | mouse ECoG; each dot is one animal (legend); Fig. 2G and 2H | B (PMC10592270) | C. 2H legend: knockout repeated-measures test p = 0.026 across conditions (vehicle, blocker, ethosuximide), while the text says the blocker had no effect there. The card states exactly this |
| T-k | Lamotrigine-resistant kindled rats (PMID 31440726): tiagabine dose-dependent efficacy against convulsive seizures; highest level tested impaired every animal | rat amygdala kindling; Table 1 impaired 8 of 8 at the top level; text "behavioral impairments in all animals tested" | B (PMC6698678) | C |
| T-l | "this is opposite in sign to NO-711 but in another model and species" and "None of this is a WWOX experiment and none changes that status" | comparator stated | inference | C |

Decision line and the "What would move it forward" question: no number, no source; readable.

### 2.2 Carisbamate (no Decision block; the first block is the retention statement)

| # | Claim | Unit / species / comparator | Source, depth | Verdict |
|---|---|---|---|---|
| C-a | "Retain as an exposure-conditional comparator for late recruitment; no pediatric WWOX trial priority is assigned now" | none | the card's own decision | Borderline R (**minor fault C1**): "late recruitment" has no referent on the card (recruitment of what, late in what) for an outside reader. KIND A (say what is recruited) or KIND B |
| C-b | Neonatal rats with spasms: reduced spasms at two of three levels, phenytoin at two levels did not (PMID 21770922) | multiple-hit rat pups, postnatal day 4 behavioural spasms; vehicle comparator | B (PMC3169712): carisbamate effective in the two higher groups only; phenytoin groups not different from vehicle | C |
| C-c | "that study measured no drug level and no sodium-channel effect" | negative inside a bodied source | B: searched the body for plasma, serum, brain level, patch, sodium current: no hit (only a citation about phenytoin levels) | C (zero-hit on bodied text) |
| C-d | Recombinant human CaV3.1 current (tsA-201 cells, six cells per level) fell by about 17 % and 29 % at the only two levels tested (PMID 28230232) | n = 6 cells per level, paired; Fig. 6 legend: remaining current 83.2 % and 71.2 % at the peak-step | B (PMC5386822) | C. Percentages are of the peak current at one voltage step; the card says "current" without that |
| C-e | "so a lower threshold is untested" | inference | | C |
| C-f | both levels lie inside the range tested in a rat dentate granule-cell study, over which evoked excitatory currents fell by about a fifth (PMID 21824485, abstract only) | rat slices, whole-cell, about 20 % reduction of evoked excitatory currents over the stated range | A (no PMC) | C (the two levels from C-d lie inside the range; "abstract only" is honest) |

### 2.3 Nicotinamide riboside chloride (decision: parked)

| # | Claim | Unit / species / comparator | Source, depth | Verdict |
|---|---|---|---|---|
| N-a | NMNAT2 RNA decreases in three WWOX bulk profiles (mouse cortex, mouse hippocampus, human organoids) | no accession, no n, no PMID in the sentence | not openable from the sentence. In the repo dossier `bulk.tsv`: GSE158682 cortex (4 vs 3), GSE158681 hippocampus (2 vs 3), GSE156243 organoid (2 vs 4); every leave-one-out range stays below zero | direction C, **R as written** (fault N1): a reader cannot find the datasets, and the n per group (2 to 4) is invisible. KIND A: add the three accessions and the n |
| N-b | Mice given labelled NR or NMN: brain NAD carried only the nicotinamide label (PMID 29685734) | mouse; Fig. 7e; both routes (oral and intravenous) | B (PMC5932087) | C (route not stated by the card, but the brain result holds for both) |
| N-c | Spectroscopy study of healthy adults given oral NR (PMID 41858901): whole-blood NAD rose in all six by day 8; occipital NAD did not rise at group level | stage 1: 6 healthy adults, crossover; individual blood responses 96 to 211 % above baseline; brain test p = 0.90, signal averaged over the whole occipital lobe | B (PMC12996706) | C |
| N-d | "in a second stage the authors report a measurable cerebral increase after four weeks of treatment" | stage 2: 6 healthy adults and 6 people with Parkinson's disease, NR only | B | C for the finding. **Minor fault N3**: the sentence opens with "healthy adults" but stage 2 also enrolled six people with Parkinson's disease (the paper reports no difference by disease state). KIND A |
| N-e | Mice with two human NMNAT2 disease variants (PMID 36287209): SARM1 activation (cADPR) raised in both femoral and sural nerve; activated CD68-positive macrophages raised only in femoral | mouse, 4 months, n = 2 to 5 animals per group by panel; Fig. 6G and 6H | B (PMC9711884) | C |
| N-f | Neuronal Wwox knockout mice at postnatal day 17: myelinated callosal axons 3.5- to 4-fold fewer than controls (PMID 33914858) | mouse, n = 3 per genotype (Fig. 5 legend), counts per field; knockout is neuron-specific | B (held operator-supplied full text; OUP page: 403 challenge) | C |
| N-g | Hippocampal nuclei, one deposited count matrix per genotype: NMNAT2 RNA lower relative to all four measurable neuronal markers in excitatory and inhibitory nuclei | no accession, no pool sizes in the sentence | dossier `axon_markers.tsv`: ratio of ratios 0.55 to 0.94 for Stmn2, Nefl, Gap43, Snap25 in both classes; Tubb3 had zero counts (so "four measurable" is right) | direction C, **R as written** (fault N2). KIND A: accession and nuclei per pool |
| N-h | Superior cervical ganglion cultures from newborn mice with sub-heterozygous NMNAT2 (the paper's term): NR raised NAD in cell bodies, lowered it in neurites; with no SARM1 it raised NAD in neurites (PMID 39352636, Fig. 5e-f) | mouse pups P0 to P3; n = 4 (5e) and n = 3 (5f) per legend | B (PMC11790816) | C |
| N-i | Neurite outgrowth did not change significantly (Fig. 5h) | n = 5 | B | C on the paper's text. Observation, not a fault: the 5h legend's test is between genotypes; the statement about the NR effect rests on the text |
| N-j | "The human measurements do not identify a WWOX axonal precursor concentration" | | | C |

### 2.4 Palmitoylethanolamide (decision: parked)

| # | Claim | Unit / species / comparator | Source, depth | Verdict |
|---|---|---|---|---|
| P-a | Cultured rat microglia: PEA raised CB2 receptor expression through PPAR-alpha (antagonist and silencing); cells became reactive, more migratory, more phagocytic (PMID 28336953) | rat microglia in culture; antagonist block; 81 % PPAR-alpha knockdown abolished the effect | B (PMC5428303) | C |
| P-b | Newborn male rats after perinatal asphyxia (PMID 36090655): PEA moved air-righting, gait, forelimb placing, grasp earlier in injured pups, not auditory startle or negative-geotaxis onset (gait: interaction p = 0.16) | 75 male pups; two-way ANOVA; gait interaction F = 1.97, p = 0.16; injured vehicle vs injured PEA p = 0.0009 | B (PMC9452789) | C. The paper also reports better negative-geotaxis performance on two days; the card says "onset", which is what the source's onset analysis shows |
| P-c | Adult female rats (PMID 39664446): acute PEA at the highest of three levels tested reduced open-field distance | adult female rats (n = 68 in the study); open-field test with vehicle and three levels, 24 rats in that comparison (F with 3 and 20 degrees of freedom) | B (PMC11631868) | C |

### 2.5 Riboflavin (decision: parked)

| # | Claim | Unit / species / comparator | Source, depth | Verdict |
|---|---|---|---|---|
| R-a | Lower RNA of SLC52A2, RFK and FLAD1 "seen in juvenile Wwox-deficient mouse hippocampus and cortex and in a human knockout organoid" | no accession, no n | dossier `screen.tsv`: GSE158681, GSE158682, GSE156243; all nine contrasts negative | direction C, **R as written** (fault R1). KIND A: accessions and n |
| R-b | "did not reproduce in adult Wwox P47T mouse hippocampus (GSE215425, five against five animals; two of the three rose)" | accession given; 5 vs 5 per GEO design; two of three rose (SLC52A2 +0.09, RFK +0.11, FLAD1 -0.13, sex-balanced log scale, from the dossier table) | GEO series page (design n = 5 + 5) and the dossier table | C |
| R-c | iPSC-derived motor neurons from two people with a riboflavin-transporter disorder (PMID 33468503): riboflavin alone improved neurite length, most with the combination (Fig. 6B legend) | 2 patients, 2 controls; three experiments | B (PMC7927654) | C. The quantification is in Fig. 6C and the text sentence "even when used alone"; the card's 6B legend supports it qualitatively. Observation: a better locator exists |
| R-d | "the paper's calcium response was to ionomycin, not evoked activity" | | B (Fig. 7) | C |
| R-e | "What would move it forward": whole-cell FAD within the control range in one of three FLAD1-variant fibroblast lines, the other two below (PMID 27259049, Table 3) | cellular FAD pmol/mg: controls 106 to 171; the three patient lines 82, 84, 111; two lysates per line | B (PMC4908180) | C. The paper itself reports a significant FAD decrease only in the mitochondrial fraction of one line; the card says "whole-cell" |

### 2.6 Citicoline (decision: parked)

| # | Claim | Unit / species / comparator | Source, depth | Verdict |
|---|---|---|---|---|
| Ci-a | Cuprizone-fed mice: citicoline enhanced myelin regeneration, from more proliferating oligodendrocyte precursor cells and oligodendrocytes (PMID 25524711, abstract only) | mouse cuprizone demyelination model | A | C (the abstract's compound is CDP-choline = citicoline) |
| Ci-b | SLC44A1-deficient animals: citicoline restored developmental myelination; neither is a WWOX model (PMID 41317319, abstract only) | zebrafish and rodents | A | C |

## 3. Verdict per card (each fix KIND A or KIND B only)

| Card | Verdict | Fixes |
|---|---|---|
| tiagabine | DEPLOY AFTER THESE EXACT FIXES | T1 KIND B: delete the sentence "Source-reviewed additions of 2026-12-05 (open full text; one is a preprint) do not change this card's deferred status." (the same fact is carried by the last sentence). T2 KIND A: write the three query strings after "(three abstract-level queries" or write "not found after: <strings>, PubMed, 2026-12-05". |
| carisbamate | DEPLOY AFTER THESE EXACT FIXES (one minor) | C1 KIND A: replace "late recruitment" by what is recruited, or KIND B delete the phrase. |
| nicotinamide riboside | DEPLOY AFTER THESE EXACT FIXES | N1 KIND A: add GSE158682, GSE158681, GSE156243 and the per-group n (4 vs 3, 2 vs 3, 2 vs 4) to the first sentence. N2 KIND A: add the nuclei accession and pool sizes. N3 KIND A: "stage 2 (six healthy adults and six people with Parkinson's disease)". |
| palmitoylethanolamide | DEPLOY AS IS | none |
| riboflavin | DEPLOY AFTER THESE EXACT FIXES | R1 KIND A: add the three accessions and n to the first sentence. |
| citicoline | DEPLOY AS IS | none (abstract-only depth is stated in the card) |

## 4. Why none is HOLD

No card carries a number that disagrees with its source, an opposite direction, or a claim absent from its source; every cited source opened was confirmed at the depth stated. The residue is of one kind: an identifier or a referent that sits in the repository and not inside the sentence.

## 5. CONVERGENCE LINE (before looking at ADV-545)

Faults found now on the six cards: 7 (4 clear: T1, N1, N2, R1; 3 minor: T2, C1, N3). Threshold stated by the assignment: 0 to 2 minor faults. **By count: not converged.** By kind: every residue is a missing identifier or missing referent; no number, direction or claim was wrong. Section 6 scores this against ADV-545 and ADV-547.

## 6. After the table: ADV-545 result, ADV-547 notes and the `repair_adv547_20261205.md` files opened (in that order, only now)

### 6.1 The 16 items of ADV-545 scored against the new text

| ADV-545 item | Repair (ADV-547 kind) | In the new card text I read | Score |
|---|---|---|---|
| T6 tiagabine "(both low)" | KIND A, "(Fig. 1A)" | "disappeared when GAT-1 was blocked (Fig. 1A)"; I checked the panel: blocker condition equal in both genotypes | fixed |
| C6 carisbamate "about a fifth at its top" | KIND A+B | "over which evoked excitatory currents fell by about a fifth (PMID 21824485, abstract only)"; matches the abstract (same extent over the tested range) | fixed |
| N2 NR tracer sentence not opened | KIND A | "brain NAD carried only the nicotinamide label (PMID 29685734)"; I opened the body: Fig. 7e, text "only M+1 NAD" in brain | fixed |
| N3 NR time points | KIND A | "rose in all six by day 8 ... in a second stage ... after four weeks" | fixed (see N3 below for a residue) |
| N7b NR "removing SARM1 raised neurite NAD" | KIND A | "in neurites lacking SARM1, NR raised NAD instead (PMID 39352636, Fig. 5e-f)"; body confirms | fixed |
| N8 NR "Growth" | KIND A | "Neurite outgrowth did not change significantly (Fig. 5h)" | fixed |
| N9 NR "separate nicotinamide control" | KIND B | sentence absent from the card | fixed |
| P1, P2, P3 PEA no identifier | KIND A (+B) | PMID 28336953, 36090655, 39664446 inside the sentences; "not a quiet cell" deleted; each opened at body depth: all three sentences confirmed, including "highest of three levels tested" and the gait interaction p = 0.16 | fixed (3 of 3) |
| R2 riboflavin "iPSC-derived" | KIND A | "In iPSC-derived motor neurons from two people ..." | fixed |
| R3 riboflavin one-sixth to one-third | KIND B+A | estimate absent; "riboflavin alone improved neurite length, most with the combination (Fig. 6B legend)"; supported by the text and Fig. 6C | fixed |
| R5 riboflavin FAD selective | KIND A | "within the control range ... in one of three FLAD1-variant fibroblast lines (the other two below controls; PMID 27259049, Table 3)"; my Table 3 reading: 82, 84 below all three controls, 111 within | fixed |
| Ci1 citicoline schedule detail | KIND B+A | card keeps only the abstract's statement, labelled "abstract only" | fixed |
| Ci2 citicoline conditional-knockout, n per panel | KIND A | "SLC44A1-deficient animals (PMID 41317319, abstract only)" | fixed |
| Ci3 citicoline "Reopen if" misplaced | wording | the sentence sits in "What would move it forward" | fixed |

**Scored: 16 of 16 fixed, 0 not fixed, 0 made worse.** The KIND A items I could re-open at body depth (29685734, 39352636, 41858901, the three PEA papers, 33468503, 27259049) all matched the new wording. No repair introduced a wrong number, an opposite direction or an unsupported claim.

### 6.2 Where each of my 7 findings came from (new = introduced by ADV-547)

Method: counted the exact strings in `continuous_compounds/README.md` at `7485bcf9c` (the build ADV-545 read) and at the landed text: "Source-reviewed additions of 2026-12-05" 12 and 12, "late recruitment" 3 and 3, "three abstract-level queries" 1 and 1. For N1, N2, N3 and R1 the earlier wording is quoted in ADV-545's own tables (its rows N1, N6, N3, R1).

| My finding | Present before ADV-547? | Introduced by ADV-547 |
|---|---|---|
| T1 tiagabine pointer to "source-reviewed additions of 2026-12-05" (no identifier) | yes, unchanged | no |
| T2 tiagabine negative without query strings (minor) | yes; ADV-545 reproduced the negative and accepted its declared depth | no |
| C1 carisbamate "late recruitment" referent (minor) | yes, unchanged | no |
| N1 NR three bulk profiles without accession and n | yes; ADV-545 checked it against the card's own table | no |
| N2 NR nuclei matrix without accession | yes; same | no |
| N3 NR "healthy adults" while stage 2 also enrolled six people with Parkinson's disease (minor) | the phrase "healthy adults" yes; ADV-547 added "in a second stage", which makes the shift visible | no (sharpened, not created) |
| R1 riboflavin three juvenile profiles without accession and n | yes; ADV-545 checked it against the card's own table | no |

**Introduced by ADV-547: 0 of 7 found. Remaining of the 16: 0. Found now and not on ADV-545's list: 7 (all pre-existing).** ADV-547's own prediction (at least one new item, probability about 0.5) was not borne out in the sense of introduced items; it was borne out in the sense that a new reader finds items.

### 6.3 Did the two-kind method converge?

- On its own target, yes: every one of the 16 was repaired by a KIND A or KIND B edit, none was made worse, none was introduced. Its H1 (an added detail inherits the errors of its depth) is consistent with what I saw: the KIND B deletions (Ci1, N9, R3, "quiet cell") removed exactly the clauses that had only dossier, figure or abstract support.
- By the threshold the assignment states (0 to 2 minor faults on the six cards): **not met.** I count 7 (4 clear, 3 minor); discounting the 3 minor still leaves 4. Single reader, one pass: a second reader could move individual items (T2, C1, N3 are the most arguable), but not below 3.
- The residue is of one kind and was never touched by the two-kind rule because it is not a statement about a source: own-analysis clauses that are true against the card's own table but carry no accession, group size or identifier inside the sentence (N1, N2, R1), and one orphan pointer to a dated note (T1). A reader outside the field cannot open any of them. No residue is a wrong number.
- Consequence for the series: one more round, limited to these 7 exact edits, is proportionate: KIND A "accession and per-group n inside the sentence" for N1, N2, R1 (accessions GSE158682, GSE158681, GSE156243 and, for the nuclei, the dossier's accession; n 4 vs 3, 2 vs 3, 2 vs 4); KIND B delete T1's sentence; KIND A query strings for T2; KIND A or B for C1; KIND A stage and population for N3. A blind check of the changed sentences only, then stop. A rule worth adding to the method: **a clause that rests on the repository's own analysis names its accession and group size in the sentence; a pointer to a dated note without an identifier is deleted.**

## 7. Validation rule

- **Decision changed.** Whether the two-kind repair converged and whether the six cards deploy as they are. Answer: the repair itself converged (16 of 16 fixed, 0 introduced); the cards deploy as they are for palmitoylethanolamide and citicoline, and after the exact fixes in section 3 for the other four. None is HOLD.
- **Minimum useful result.** Verdict per card with exact KIND A / KIND B fixes (section 3), the convergence line (section 5) and the scoring of the 16 (section 6.1): delivered.
- **GO action.** One last repair round of the 7 edits in 6.3, blind check on the changed sentences, then stop the series for these six cards; add the accession-and-n rule for own-analysis clauses to the method.
- **NO-GO consequence.** Nothing on the live page is wrong; four cards keep clauses a reader cannot trace to a dataset or a note, and the next blind reader will find the same 7.
- **Inconclusive use.** The three minor items are single-reader judgements; if the next reader disagrees on them the count is 4, still above the stated threshold. Sources read at abstract depth only (10332104, 10085346, 21824485, 25524711, 41317319) keep that label on the cards; their numbers were checked only against the abstract.

## 8. Limits

Depth: BODY for 15 of the 21 cited identifiers; ABSTRACT for 10332104 (PMC record has no body), 10085346, 21824485, 25524711, 41317319; 33914858 read from the held operator-supplied text (publisher page: 403 challenge, not retried). Own-analysis clauses (N1, N2, R1, R-b) checked against the dossier tables and the GEO series page; the count matrices were not recomputed. The tiagabine negative was re-run with two queries today (not the card's three, whose strings are not printed). The ADV-547 section hash `6774570b...` was not recomputed; I read the build of main, identical at `f0dd25d83` and `4e05f3cfc`. No private table, no individual-level detail, no outside contact beyond PubMed, NCBI, Europe PMC, the GEO series page and one blocked publisher page. No refusal by the auto-mode classifier occurred. The assignment file reached main only at `4e05f3cfc` (it was absent at `f0dd25d83` when this window started); I read it from the ADV checkout by file read and merged main when ADV said it had landed.
