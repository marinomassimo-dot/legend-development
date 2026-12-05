# ADV-552 — sixth cold audit of six unread live cards (result)

Window: SCI, one bounded increment, 2026-12-05, own worktree `sci-adv552` (main merged at 7b681453f). No delegate, no web-fetch helper, no card, register, generator or link edited, no mandate bound, SCI_CODEX not contacted. No dose, regimen, concentration or exposure figure of any drug is written here (figures read in papers are described, not copied; the two concentration figures printed on the lamotrigine card are redacted in `cards_as_rendered.txt`). Predictions were fixed first in [`predictions_before_reading.md`](predictions_before_reading.md), the cards were read cold in [`cold_read_notes.md`](cold_read_notes.md), and only then were register cells, dossiers and primary sources opened.

Cost (`session_model_census.py --json --dir <own project folder>`, measured at 72 turns before the result was written; the final figure is in the message to ADV): model claude-sonnet-5-5 on all 72 turns, effort high, no mid-run model change, no delegate; birth context 32,445, peak context 191,037, mean context 114,845; cache read 8,088,372, cache creation 180,331, output 51,490.

## 0. What was read

| Item | Value |
|---|---|
| Build read | `repurposing_shareable_package.py --pages-out` from main 7b681453f; section `compound-analyses` sha256 `b185be0475b695bbda8f364eb0e18c76dcb66879131c061b8c55cd3730c25da8` (equals the deploy hash named in the ADV-552 commit), 242 cards (`LOG_extract_cards.txt`). I built from the landed main rather than fetching the live page; no live-page comparison was made |
| Decision box | present on lamotrigine and acetazolamide (tag "Follow-up deferred"); absent by design on ambroxol (ADV-540 removed the box when the first sentence restates it), and absent on the three "Targeted comparison" cards (0 of 146 such cards carry one) |
| Bodied primary text opened (Europe PMC XML) | 34015330 (Ury 2021, J Biol Chem, HEK293/HAP1 transporter knockouts); 27194101 (Gerin 2016, ribitol, fibroblasts and mice); 30150693 (Cataldi 2018, FKRP-mutant mice); 33513091 (Ortiz-Cordero 2021, FKRP-mutant myotubes); 35408914 (Pantoom 2022, ambroxol in GBA1 fibroblasts); 29362387 (Magalhaes 2018, ambroxol in mouse cortical neurons); 28216145 (human neural crest-derived neurons, Stem Cell Reports 2017); CHD2 and SLC6A1 acetazolamide series (PMC11450644: record has a body only partly, Table 1B read; PMC12716284); GEO series records GSE158681, GSE158682, GSE156243, GSE158684 |
| Official document opened | EMA assessment report of the cenobamate adolescent study (PDF sha256 prefix `f79be3b2` equals the hash the dossier states) |
| Abstract only (efetch record, no body) | 16498613 (Huang 2006, lamotrigine, rat prefrontal slice); 25031410 (Pothmann 2014, lamotrigine/carbamazepine, rodent hippocampus; the publisher does not allow XML full text and Europe PMC returned HTTP 500 for the body); 31063770 (Nakamura 2019, cenobamate, rat CA3 neurons); 25937211 (Hamidi and Avoli 2015, acetazolamide, adult rat slices; body not available as XML) |
| Route stopped (a result) | `onlinelibrary.wiley.com/doi/10.1002/jnr.20797` returned HTTP 403 (Huang 2006). A fetch of an academia.edu copy of the same paper (the locator on the dossier's own receipt) was refused by the auto-mode classifier ("Unauthorized Access"); I did not retry or work around it. Not retried: the PMC article pages (ADV-548 recorded a reCAPTCHA challenge there) |
| Repository's own derived tables used only to check own-analysis clauses | acetylcysteine `bulk.tsv` and `nuclei.tsv` (one added calculation, `slc1a2_exact.py`); lamotrigine `cortical_field.tsv` (read, not copied) |

## 1. Selection (rule applied, how, runner-ups)

**(a) Exclusion by content, as in ADV-544 and ADV-548.** `exclusion_scan.py` (ADV-548's script, own folder and `ADV-548/exclude.json` ignored, ADV-548's own result and notes now scanned) and `rank_all.py` over the 242 slugs, with the (b) list extended by ADV-548's six. A slug is excluded when an ADV-4xx/5xx result or folder shows its card was read blind or repaired; a mention in a mass list, a scan row, a runner-up line, a round-claim content read that edited nothing, or a mass generator change (ADV-515, 520, 539, 540) does not exclude. The literal slug grep leaves 15 never-mentioned cards (`LOG_exclusion_scan.txt`: d-biotin, decanoic acid, fosmetpantotenate, inosine, ivabradine, l-carnosine, l-citrulline, l-glutamine, l-serine, myo-inositol, potassium bromide, pyridoxine, r-lipoic acid, thiamine, triacetin; baclofen, cannabidiol and three more left that tier when ADV-548 listed them). **As in ADV-548 this is a judgement and widens the pool; the verdicts do not depend on it.** The literal fifteen are the next increment if ADV wants the strict reading.

**(b)** Excluded without scanning: the ADV-537 ten, ADV-536 four, ADV-538 four, ADV-541 four, ADV-544 six, tideglusib, the ADV-545 six, taurine, and the ADV-548 six.

**Rank.** Distinct link targets in the register cell, then rendered links, then card words (fixed in ADV-544/548), counted before any reading. No never-read card has more than 2 targets (all cards with 3 targets, creatine, pridopidine and soticlestat, were read or repaired). The six with 2 targets, 3 rendered links and the most words:

| rank | card | targets in cell | PMIDs in cell | rendered links | card words | prior involvement found by content |
|---:|---|---:|---:|---:|---:|---|
| 1 | ribitol | 2 | 0 | 3 | 109 | ADV-548 runner-up line only |
| 2 | lamotrigine | 2 | 0 | 3 | 104 | other cards' sentences (the lamotrigine-resistant rat model in tiagabine/rufinamide cards of ADV-529/531/532/545/549) and one ADV-476 scan row (unit-bearing sentences); never itself read. ADV-548 did not list it among its runner-ups because the literal grep flagged it |
| 3 | acetylcysteine | 2 | 0 | 3 | 99 | ADV-486 list of 15 unread rounds, ADV-520 wording list, ADV-548 runner-up line |
| 4 | ambroxol | 2 | 0 | 3 | 96 | ADV-540 (a generator rule removed its Decision box; the card text was not read), ADV-520, ADV-548 runner-up |
| 5 | cenobamate | 2 | 0 | 3 | 90 | ADV-486 list of unread rounds, ADV-476 scan, ADV-548 runner-up |
| 6 | acetazolamide | 2 | 0 | 3 | 83 | ADV-473/478 round-claim reads (rounds, not the card) and the ADV-548 runner-up line; tie with d-BHB at 83 words, **declared tie-break: slug alphabetical** |

**Runner-ups in order:** d-BHB (83 words), triheptanoin (81), then the cards with 2 rendered links (acamprosate, baclofen, diazoxide, ebselen, gamma-glutamylcysteine, guanfacine, tryptophan, melatonin, miglustat, nicotinic acid, and others in `LOG_rank_all.txt`); docosahexaenoic acid (47 words) is in the same tier. **Finding about the rule (again):** every selected card has zero PMIDs and two links in its register cell, both to the programme's own dossier pages; the rule cannot rank by literature support. The register line is also the card's text verbatim (checked after the cold read), so the register cell holds no source the card lacks.

## 2. Predictions scored (`predictions_before_reading.md`)

| Card | Predicted | Found | Score |
|---|---|---|---|
| ribitol | identity or subject confusion, a muscle claim carried to brain | identity right; both sentences confirmed; the card itself says muscle | refuted |
| lamotrigine | sodium claim without species; unit figures; a WWOX-mouse calculation | species absent, two concentration figures printed; no WWOX content on the card | partly hit |
| acetylcysteine | a redox claim taken from a cell model stated as generic | the sentence is the dossier's reanalysis of WWOX transcript data (right against its table); species and genotype absent; the second sentence is a forward statement in the "found" slot | refuted for the claim, hit for the missing scope |
| ambroxol | Gaucher or Parkinson-model claim with no identifier | the sentence states no result at all (three readouts "separate"); the sources are mouse cortical neurons, GBA1-variant fibroblasts and human neurons | hit (referent missing) |
| cenobamate | adult-trial evidence generalised to children | "Adolescent plasma is measured" is confirmed against the EMA report; instead the card never says the programme parked it | refuted / other fault |
| acetazolamide | episodic-ataxia result carried as seizure evidence | the two series are CHD2 and SLC6A1 epilepsy, not named on the card; the "lead" rests on adult rat slices, not WWOX | partly hit |

Generic: (1) undefined comparator in "What the analysis found" on at least one: **hit** (lamotrigine, acetazolamide, ambroxol). (2) no fused label, no internal working-log text: **hit** (six of six). (3) 1 to 3 of six with a factually unsupported or overstated clause, 0 or 1 HOLD: **refuted at the low end**: none of the 14 finding sentences is wrong against its source; 0 HOLD. (4) at least four of six without a PMID in the first block: **hit to the maximum** (six of six). (5) found paragraph above the ADV-531 median (262.5 characters) on at least four of six: **refuted** (2 of 6: acetylcysteine 313, cenobamate 298). (6) Decision box on the deferred cards: **hit** for lamotrigine and acetazolamide, and **ambroxol is by design without one** (ADV-540).

E1 (own calculation clipped without referent) fits 4 of 6 cards; E2 (literature claim generalised past its paper) fits none of the six. The counterexample I named for E1 (every found-sentence carries an identifier) did not occur anywhere.

## 3. Per-card audit (sentence level for "What the analysis found"; the disposition sentence is not a claim)

Labels: confirmed · confirmed as the dossier's own calculation · confirmed at abstract level · unverified (body or supplement not opened) · overstated · not in source · no referent · no search record. "Unclear to an outsider" is kept apart from "wrong".

### 3.1 Ribitol — DEPLOY AS IS

| # | Card sentence | What it rests on (unit, species, comparator) | Verdict |
|---|---|---|---|
| S2 | "Whole-cell donor can rise while phosphoribitol incorporation fails." | Ury et al. 2021 (PMID 34015330), human HEK293 and HAP1 cell lines with CRISPR knockouts of the Golgi transporters SLC35A1 and SLC35A4, three independent experiments: "Cellular CDP-ribitol levels were unaffected or increased when SLC35A1 and/or SLC35A4 was knocked out", while "inactivation of both SLC35A1 and SLC35A4 simultaneously almost completely abolished ribitol incorporation in the glycan of α-dystroglycan" (Fig. 2F, Fig. 3F) | confirmed; the card omits cell line, the transporter knockout that causes it, and that "donor" is CDP-ribitol; the sentence is true only for that perturbation |
| S3 | "Positive ribitol studies pairing donor with functional product concern muscle." | the three held positives that measured the donor and a functional glycan in the same preparation: FKRP-mutant mouse muscle (PMID 30150693: "Ribitol increases levels of ribitol-5P and CDP-ribitol" in heart and skeletal muscle, with improved glycosylation), and human FKRP-mutant myotubes (PMID 33513091, Fig. 3A and Fig. 2). The older rescue in patient fibroblasts (PMID 27194101, Fig. 7c-d) measured function but not the donor in those cells, and the donor rise in that paper is in wild-type mouse muscle | confirmed (the claim is the dossier's reading of these papers; the card names none of them) |

Unclear to an outsider, not wrong: "donor", "phosphoribitol incorporation", "developmental adhesion probe". Optional KIND A (only if ADV wants the sentences self-standing): S2 "In human HEK293 cells lacking the Golgi transporters SLC35A1 and SLC35A4, cellular CDP-ribitol was not lower while ribitol incorporation into α-dystroglycan was almost abolished (PMID 34015330, Fig. 2F and Fig. 3F)." Given ADV-545's finding that most repair faults were introduced by repairs, I recommend leaving the card.

### 3.2 Lamotrigine — DEPLOY AFTER THESE EXACT WORDING FIXES (S1 mild; ADV decision on the figures)

| # | Card sentence | What it rests on | Verdict |
|---|---|---|---|
| S1 | "At [the lowest tested bath concentration] the juvenile cortical field response falls with the number of detectable sites." | Huang et al. 2006 (PMID 16498613): rat prefrontal-cortex slices, multi-electrode array; the abstract says the drug "inhibited the amplitude and propagation of fEPSP … in a concentration dependent manner" over a range whose lowest value is the card's. The held receipt (partial full-text read through a third-party copy) gives, per the dossier's `cortical_field.tsv`, the summed field amplitude down 16.5% and the mean number of responsive sites 34 to 28.5 (Fig. 3A/B, n = 8); the dossier's own ratio of group summaries is 0.996. I could not open the body (Wiley 403; the third-party route was refused by the classifier) | **confirmed at abstract level; the numbers are unverified by this window.** "Falls with the number of detectable sites" reads as an explanation, whereas the dossier says "an anatomical spread effect, a synaptic effect and a change in signal detectability remain unresolved" |
| S2 | "Direct evidence on recruited inhibition is at [a concentration about eight times higher] in adult hippocampus." | Pothmann et al. 2014 (PMID 25031410): rodent hippocampal slices, mostly carbamazepine; the abstract says feedforward and feedback inhibition is unaffected by "carbamazepine and additional commonly used Na+ channel-acting anticonvulsants" without naming lamotrigine. The dossier's lamotrigine arm is Fig. 9B (feedback inhibitory peak current and charge, no significant change; n = 7 in the panel, n = 6 in the text; no equivalence bound) | unverified at body level; **the sentence says where the evidence is but not what it shows** (no change in feedback inhibition, small n); species and preparation are not named |

**Fixes (exact).**
- S1, KIND A: replace with "In rat prefrontal-cortex slices (PMID 16498613, Fig. 3A/B), the lowest lamotrigine concentration tested lowered the summed field amplitude and the mean number of responsive recording sites." Quoted passage: the abstract's "Lamotrigine … inhibited the amplitude and propagation of fEPSP and PrV in a concentration dependent manner" (the Fig. 3A/B counts are the dossier's reading and must be checked by whoever applies the fix).
- S2, KIND A: replace with "In adult rat CA1 slices, lamotrigine did not change feedback inhibitory currents (PMID 25031410, Fig. 9B; no equivalence bound)." This depends on Fig. 9B, which I could not open: the safe alternative is KIND B, delete S2 and move it to the dated note.
- Figures: both sentences print a concentration of the drug. Whether it stays follows the ADV-476/ADV-546 line (ADV decision, not made here).

### 3.3 N-acetylcysteine — DEPLOY AS IS (one forward sentence in the "found" slot)

| # | Card sentence | What it rests on | Verdict |
|---|---|---|---|
| S1a | "Across three untreated WWOX bulk datasets, SLC1A1, SLC7A11 and SLC1A2 all declined;" | `bulk.tsv`: mean knockout-minus-control log2 expression, all nine gene-by-dataset deltas negative, and negative under every single-library omission. Datasets by their GEO series records: GSE158682 mouse P17 cortex, neuronal deletion of Wwox, 3 knockout vs 4 control; GSE158681 mouse P17 hippocampus, 3 vs 2 (the "S" comparison); GSE156243 WWOX-knockout human cerebral organoids from one embryonic stem cell line, 4 vs 2. The replicate unit is the library (animal, or organoid library) | confirmed as the dossier's table; the card omits species (two mouse, one human), genotype class and replicate counts, and the human arm shares one parent line |
| S1b | "the decline in SLC1A2 reversed in a pooled hippocampal astrocyte-enriched subset." | GSE158684 (mouse P17 hippocampal nuclei, one pooled sample per genotype, 417 vs 479 astrocyte-assigned nuclei). Gene UMIs 7175 vs 9278; counts per million 4910 to 5392 (ratio 1.098; `slc1a2_exact.py`, counting-noise exact p = 2.5e-9 for that ratio; counting noise only, no animal-level variance can be estimated from one pool per genotype). A second, stricter nuclear selection in the dossier gives the same direction on 35 vs 43 nuclei | confirmed as direction and size (about +10%), one pool per genotype; "pooled" is on the card, "one pool per genotype, no replicate" is not |
| S2 | "The next decisive observation is neuronal GSH synthesis coupled to recovered function without sustained glutamate accumulation at matched exposure." | the dossier's reopening criterion ("What would change the decision") | not a finding: it restates the card's own forward block ("Would recovery of the glutathione pool coincide with altered extracellular glutamate?") |

No factual fix. Optional KIND A on S1a: "In P17 mouse cortex (GSE158682, 3 knockout vs 4 control) and hippocampus (GSE158681, 3 vs 2) after neuronal Wwox deletion, and in WWOX-knockout human cerebral organoids (GSE156243, 4 vs 2), the mean expression of SLC1A1, SLC7A11 and SLC1A2 was lower in all three datasets." KIND B for the length: delete S2 (duplicates the forward block; it moves the found paragraph from 42 words to 24).
Note for ADV: the card never says the programme parked acetylcysteine (the register label does), see section 4.

### 3.4 Ambroxol hydrochloride — DEPLOY AS IS (recommended KIND A optional)

| # | Card sentence | What it rests on | Verdict |
|---|---|---|---|
| S2 | "Wild-type and GBA1-variant cells separate synthetic-substrate activity, lysosomal protein maturation and autophagic turnover." | (i) Magalhaes 2018 (PMID 29362387), primary mouse cortical neurons, wild type: GCase activity higher by 39% and 47% at the two tested concentrations (Fig. 1A, n = 4) and basal LC3B-II higher; with bafilomycin the increment in LC3B-II was "not significantly increased" (Fig. 2A, n = 3), which the authors read as "autophagy flux is blocked by ambroxol". (ii) Pantoom 2022 (PMID 35408914), human fibroblasts with the N370S/84GG genotype: activity increased to the level of the comparator drug, but "ABX-treated enzyme shows a characteristic, particularly pronounced Endo-Hs β-Glu band … while less Endo-Hr form was expressed" (Fig. 2f, two independent experiments, qualitative) and a shorter half-life. (iii) human neural-crest-derived neurons (PMID 28216145): GCase activity +70.6% and protein +330.2% in the GBA1-mutation group, and the authors conclude that ambroxol-increased LC3-II "was not due to blockade of the autophagosome-lysosome fusion pathway" | confirmed that the readouts diverge; **the sentence reports no result and no species**, and the two autophagy sources reach opposite readings of "blockade" (mouse neurons: blocked; human neurons: not blocked) which the card cannot convey |

Unclear to an outsider: whether ambroxol raised or lowered anything. KIND A (recommended, short): "In primary mouse cortical neurons (PMID 29362387) ambroxol raised GCase activity and the bafilomycin increment in LC3B-II was not significant; in GBA1-variant human fibroblasts (PMID 35408914) activity rose while the Endo-H-sensitive (immature) enzyme form predominated." Quoted passages above. KIND B alternative: delete S2 and keep S1 (the disposition) plus the forward block.

### 3.5 Cenobamate — DEPLOY AS IS (one disposition omission flagged)

| # | Card sentence | What it rests on | Verdict |
|---|---|---|---|
| S2 | "Primary recovery kinetics require matching both persistent current and recovery between pulses before attributing an added effect to GABA." | Nakamura et al. 2019 (PMID 31063770), acutely isolated rat hippocampal CA3 neurons: the abstract says the drug "potently inhibited the non-inactivating persistent component", "accelerated the development of inactivation and retarded recovery from inactivation". The "require matching" is the dossier's design rule for a comparator (kinetics and disposition file), not a measured result | confirmed at abstract level as to the two sodium effects; a design requirement in the "found" slot; "primary" (primary literature) is not understood by an outsider |
| S3 | "Adolescent plasma is measured." | EMA assessment report of the placebo-controlled study in people with primary generalised tonic-clonic seizures, adolescents aged 12 to under 18: "All adolescent patients receiving cenobamate (n=17) had measurable cenobamate plasma concentrations"; medians at the two visits pre- and post-dose are tabulated (figures not copied) | confirmed (total plasma, a different seizure type and population from WWOX; none of this is on the card) |
| S4 | "Free developing brain exposure and an attributable WWOX response remain unresolved." | absence sentence; the dossier records the registry and the 152-child series whose genetic table could not be reached | no search record on the card (Three checks, clause 3); not testable from the card |

No factual fix. Flag for ADV: the card says "Retained for symptomatic circuit comparison" and nowhere says it is parked for trial priority; the register label and the dossier both say it is (section 4).

### 3.6 Acetazolamide — DEPLOY AS IS

| # | Card sentence | What it rests on | Verdict |
|---|---|---|---|
| S1 | "Prolonged discharges remain a mechanistic lead." | Hamidi and Avoli 2015 (PMID 25937211), adult rat piriform and entorhinal slices with 4-aminopyridine: the abstract says acetazolamide "reduced the duration and the interval of occurrence of ictal discharges" in both regions; plus a mouse genetic knockout study. No WWOX measurement | confirmed at abstract level for the adult rat slice; **no referent on the card**: a reader will take "remain a lead" as WWOX-derived |
| S2 | "Pediatric genetic epilepsy series have limited typical treatment duration," | two series of children with a different genetic epilepsy, given acetazolamide: CHD2 (PMC11450644, 13 children, Table 1B; "The follow-up period ranged from 6 months to 3.5 years (median 13 months)"; the dossier's own table recount gives a median treatment duration of six months) and SLC6A1 (PMC12716284, six children; "The median follow-up duration for ACZ treatment was 7.5 months (range: 6–132 months"). Neither is a WWOX series | confirmed as to the numbers; "limited" is a judgement the card does not quantify, and the two series are not named; for CHD2 the paper's own narrative median is above a year |
| S3 | "the WWOX phenotype and free central exposure have yet to be bridged." | absence sentence; the dossier gives a scenario of free plasma against the one rat bath concentration | no search record; not testable from the card |

No fix needed. Optional KIND A on S2: "In two series of children with CHD2 (n = 13) or SLC6A1 (n = 6) epilepsy, median acetazolamide treatment lasted about six and seven and a half months (PMC11450644 and PMC12716284, Table 1B)." The Decision box reads "Parked for trial prioritization." while lamotrigine's reads "Parked for WWOX pediatric trial prioritization." (each copies its register label; the difference is not an error).

## 4. PATTERN: do the six share a cause, and is it the ADV-536 or ADV-548 one?

1. **No generator fault of the ADV-536 kind.** No fused link label, no internal working-log text (`cards_as_rendered.txt`).
2. **The ADV-548 register-level cause recurs, on 5 of 6 cards: the "found" slot holds the dossier's own reanalysis, calculation or reading, clipped without species, unit, replicate or identifier** (ribitol S2/S3, lamotrigine S1/S2, acetylcysteine S1, ambroxol S2, acetazolamide S1/S2). None of the 14 finding sentences is wrong against its source; the fault is the missing referent, not the claim. Six of six cards print no PMID, DOI or dataset identifier in the visible first block.
3. **A new, generator-level cause: a "parked" disposition stated in the register label disappears from the card when the tag is "Targeted comparison".** The Decision box is built only for "Follow-up deferred" cards (0 of 146 targeted-comparison cards carry one), and the first-sentence disposition is optional text. `disposition_visibility.py` (`LOG_disposition_visibility.txt`): of 146 targeted-comparison cards, 27 show no disposition word (priority, parked, deferred, not advanced) anywhere in the visible text, and **7 of those 27 have a register label that says parked or deferred**: acetylcysteine and cenobamate in this window, sultiame (ADV-548) and sodium dichloroacetate (ADV-544) read earlier without this being named, and clemastine, dantrolene and ivabradine unread. The reader of those cards cannot tell that the programme decided "no priority now". (My label matching is by title prefix and may under-count.) This is the "invisible deferred-card decision" of ADV-536/538 on the other tag.
4. **A second generator-level reading fault, already counted by ADV-548:** forward blocks that end with a question mark (61 of 242 cards, ADV-548's count) include acetylcysteine here. Not an error of fact.
5. **Dose-line item for ADV (counts only):** the unit-bearing figure scan (`LOG_figure_scan.txt`) finds figures of concentration or amount type in the visible text of 42 of 242 cards (ADV-548: 42; this window: 42, unchanged); lamotrigine is the only one of the six. Whether they follow the ADV-476 or ADV-546 line is ADV's decision.
6. **The ranking rule is exhausted:** all never-read cards have 2 or fewer register targets, and those targets are the programme's own dossier pages (section 1). A ranking by cited primary sources needs identifiers in the register cell, which none of the six has.
7. **Source-access limits are themselves a finding:** for three of the six cards (lamotrigine, cenobamate, acetazolamide) the decisive primary bodies are not open to this window (publisher 403, classifier refusal on a copy host, publisher-disallowed XML), so those verdicts are "confirmed at abstract level" and the held receipts of the dossier are the only body-level reading.

Match with ADV-536: no misdescribed subject, no generator fault of its two kinds. Match with ADV-548: the same register-level cause; the number of source-level faults is lower here (0 of 14 vs 4 of 12 there), which fits ADV-545's lesson only in the other direction: cards that were never repaired and whose dossiers state the scope carry fewer factual faults than the repaired ones. The one repair-type risk here is ambroxol: ADV-540's generator rule removed its Decision box and left the disposition only as the first sentence.

## 5. Length (unit: words, characters in brackets)

Medians on the current build, 242 cards (`LOG_length_medians.txt`): card 120 words, first block 67, found paragraph 30 words (216.5 characters) over all cards and 40 words (283 characters) over the 162 cards that have one, detail block 34. The ADV-531 median of 262.5 characters is reproduced only for cards with a found paragraph, as in ADV-548.

| card | card words | first block | found words (chars) | detail | least-loss claim to move |
|---|---:|---:|---:|---:|---|
| ribitol | 109 | 57 | 32 (243) | 38 | none; already minimal |
| lamotrigine | 104 | 60 | 27 (161) | 31 | none; the shortest found paragraph of the six |
| acetylcysteine | 99 | 70 | 42 (313) | 17 | S2 (duplicates the forward block) |
| ambroxol | 96 | 45 | 21 (175) | 37 | none (S2 may need words, not fewer) |
| cenobamate | 90 | 65 | 39 (298) | 12 | S2, the design requirement (moves to the dossier note) |
| acetazolamide | 83 | 57 | 28 (195) | 14 | none |

Detail blocks of acetylcysteine, cenobamate and acetazolamide are short (12 to 17 words) because they carry only the three labelled links and no research-question paragraph.

## 6. Validation rule

- **Decision named:** which of six never-read live cards need a repair round or a hold, and whether a systematic pattern shows.
- **Minimum useful result (met):** no HOLD and no source-level correction on any of the six; lamotrigine's two sentences and ambroxol's one sentence would be better with the KIND A or KIND B text above; the pattern is two causes: the ADV-548 register-level cause (own reanalysis clipped without referent) and a new generator-level one (a parked decision in the register label never reaches Targeted-comparison cards: 7 of 27 silent cards by label).
- **GO action:** decide the disposition rule for Targeted-comparison cards (show the register label's decision when the card has no disposition sentence); optionally apply the KIND A or KIND B fixes (re-verify each repaired sentence against its source: ADV-545 showed repairs introduce faults); decide the 42 figure-bearing cards; open the lamotrigine bodies (Huang Fig. 3A/B, Pothmann Fig. 9B) through a route the classifier accepts before any fix to lamotrigine S1/S2 is applied; the literal never-mentioned fifteen (section 1) are the next unread set.
- **NO-GO consequence:** seven cards (two read here) keep a "retained" card with no visible decision, lamotrigine and ambroxol keep a sentence that says where evidence is without saying what it shows, and the next unread cards cannot be ranked by sources.
- **Inconclusive use:** the lamotrigine numbers (Huang 3A/B, Pothmann 9B), the Nakamura recovery kinetics and the Hamidi and Avoli figures stay at abstract or dossier-receipt level; they must not support any claim about these cards until a body is opened.
