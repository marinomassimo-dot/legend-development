# ADV-607 result: four unconsumed disease-level reads, and three discovery questions (SCI, 2026-12-09)

Hypothesis level; reference genotype class only; no individual-level datum; nothing here is medical advice.
Actor: SCI window, ACTOR_ID `orchestrator` by stated assumption; no mandate held or bound. Discovery funnel: nothing
below is judged against the Foundation lab-contact bar (RP-062), which gates contact only.
Assignment: `assignments/ADV-607.md` (read in full). Method: SCI. No delegate, no download, no outside contact, no
spend, nothing run: this file is reading and design only. No drug dose, concentration, potency or exposure figure is
written anywhere in it (potency values that sit in the cited results are deliberately not repeated).
Cost: see the foot line (measured with `session_model_census.py`).

## 0. Answer first

| # | Result read | What it does to a held thing | Verdict |
|---|---|---|---|
| 136 | IT52-Q01 by-molecule ChEMBL (eIF2B activators) | reproduces, to the row count, what the map row already holds for ISRIB and fosigotifator (2026-11-20/21); adds one molecule (evetifator) and two empty name searches; adds one *reason* | **leaves INV-02 and the map row's disposition unchanged; strengthens one clause; one defect found** |
| 147 | CLAIM 017/020 evidence edges | bounds the milder end of CLAIM 017 to six patients in two families | **changes the weight of a held premise the repository leans on in two places not named by the candidate** (PAPER 007 anchor; "hypomorphic" in the working model) |
| 154 | IT50-Q08 Gabrd preprint and GPR17 | consumed already (evidence row C10, map row); two held sentences still behind | **strengthens, in part consumed; one lever-list sentence stale** |
| 155 | IT44-Q05 PDK protein per cell class | consumed in the map (three rows); INV-07 append still pending; one unconsumed use (class map for cerebellum) | **narrows two premises; leaves the human statements untouched** |

Census correction: ADV-598's "reached no record" is true of #136 only. #147 is cited by one commit candidate not yet
applied (`CC-20261207-ORCHESTRATOR-IT54-CLAIM017-01`); #154 by `evidence_it29_C.tsv` row C10 and the map row IT50-Q08;
#155 by the map rows IT44-Q05, IT49-Q04, IT49-Q09 and by its own `consumer_delta.md`. Found by grepping the folder
names and file names across `*.md`, `*.tsv`, `*.json` in this worktree (2026-12-09).

Three discovery questions (section 2): **A** myelin fall in the hypomorph forebrain: activity state or genotype;
**B** milder end: graded residual function or loss of one interface; **C** the cerebellar OXPHOS programme of the
hypomorph: neuron-intrinsic or composition. **Run C first** (section 3), then A on the same per-animal table.

## 1. The four reads, consumed

Identifiers resolved before any "not held" sentence (check 1 of the standing method): Sharma 2015 PMID 26523646 /
PMC7116867 (carried from the result; text and legends were read there, not by me); Hussain 2023 PMID 36828035 /
PMC10835625 = PAPER 007; Mallaret 2014 PMID 24369382 / PMC3914474 = PAPER 042; Piard 2019 PMID 30356099 = PAPER 117;
Banne 2021 PMID 33916893 = PAPER 040; Gabrd preprint DOI 10.21203/rs.3.rs-10024120/v1 (no PMID, Europe PMC
PPR1259441); GPR17 preprint DOI 10.1101/2025.07.08.659146 (no PMID). The DNL343 discovery paper (PMID 38511649,
document CHEMBL5543116) is carried from the #136 result and was **not re-resolved by me**. What I read myself: the
four result files in full; the files they cite as consumers (map rows, PAPER 007 header, CLAIM 017/020 header and
boundary lines, the working-model condition line, the candidate, the Mallaret dossier, the P47T package README, ADV-233
and ADV-239 results, ADV-303 result, levers notes line 15 and 25, portfolio rows). Not opened by me: the four papers
themselves, the PRIDE deposit, the Gabrd preprint page, ChEMBL.

### #136 `RESULT_IT52Q01_IT_20261206.md` (by-molecule ChEMBL; cited by nothing)

* Result sentence: "The activators are catalogued **under the reporter target ATF4, not under EIF2B**." and "ChEMBL
  holds **no mechanism row** for any of the three".
* Held consumer, `open_questions_map.tsv` IT52-Q01 (status still OPEN), line of 2026-11-21: "ChEMBL route CLOSED for
  both compounds by two routes (cache selection and live API by molecule): the cached target file is a selection of
  1,518 targets with no eIF2B target ... live ChEMBL by molecule gives ISRIB (CHEMBL4303573) 9 rows ... and
  fosigotifator (CHEMBL5315045) 0 rows, none on an eIF2B target".
* Reading: the 2026-12-06 query **reproduces both counts exactly** (ISRIB 9 rows with one ATF-4 reporter row;
  fosigotifator 0 rows) on a different day and by a different route (REST name search against `activity_search.py`).
  That is a second reading of one database, not independent evidence. New in #136: (a) evetifator (CHEMBL5569312,
  phase 2, 48 rows) carries the **same single ATF-4 reporter assay from the same document** as ISRIB, so the
  "second compound" adds no independent measurement; (b) no mechanism row for any of the three; (c) name search
  "2BAct" and "sephin1": 0 hits each (ChEMBL name index, 2026-12-06; not a literature negative); (d) the reason the
  target-led query fails: ChEMBL files the assay under the reporter target ATF-4, so an EIF2B-symbol query returns
  nothing. The map row says only that the cache selection lacked an eIF2B target; #136 shows the live database
  would also return nothing.
* Changes: **no row, rank or compound.** INV-02's probe arm keeps "literature plus one cell reporter"; the clause
  "found by molecule, not by target" gains its measured reason. The map row's `status` (OPEN) and its own text
  (route CLOSED) disagree; the row should be closed with #136 cited (proposal, not applied).
* Defect carried, from the result's own Limits: the assay label says "activation of ATF4" while an activator is
  expected to lower the reporter; the map row quotes the value as a potency without that caveat. Direction unreconciled;
  read the paper before the number is used anywhere.
* Class-level lesson (new combination, see section 2C): a target-led repurposing ranking cannot see a class that is
  catalogued under a reporter. The same blind spot is probably true of any pathway-modulator class; nothing measured
  here beyond the ISR class.

### #147 `RESULT_CLAIM017_020_IT_20261207.md` (E2 to E5 trace to six SCAR12 patients in two families)

* Result sentence: "**The milder end is small.** Within the seven papers tested, E2 to E5 trace to the same six
  SCAR12 patients in two families." and "The claim did not cite the paper that reports its milder end (`PAPER 042`)."
* Held consumers: `CLAIM 017` Summary: "milder phenotypes such as SCAR12 are associated with slower development,
  later seizure onset and survival into later childhood/adulthood"; its line "Impact on Working Model: supports
  human-spectrum framing without changing BLOCCO 1"; the working-model condition line 27: "WOREE spectrum (severe,
  biallelic null-dominant) through SCAR12 (milder, hypomorphic) as one genotype-phenotype continuum"; `CLAIM 008`.
* Strengthens: the candidate `CC-20261207-ORCHESTRATOR-IT54-CLAIM017-01` (W1 sentence, links, label repairs). It is
  **not applied** (waits for the translation branch); until it is, the claim's Source line still omits Mallaret 2014.
* Changes beyond the candidate, two places the candidate does not name (leads, not edits):
  1. **PAPER 007's clinical anchor is one family.** Its title says the P47T mouse is "phenocopying human SCAR12";
     the P47T arm of SCAR12 is "4 siblings" (second-reader table, `PAPER 040` Table 1 row). The result's own caution
     that the milder end is "a statement about these seven papers, not a literature search" carries over: every
     use of the P47T mouse as the model of the milder end (RP-036, ADV-303, the P47T GSEA package) rests, clinically,
     on four siblings of one family.
  2. **"Hypomorphic" is evidenced for one of the two alleles.** The Mallaret dossier states that for the P47T allele
     the protein was present in one patient's fibroblast culture (judged by visual inspection; WW1 peptide-binding
     lost or strongly reduced in a bacterial fusion pull-down) and that "No protein was measured in Family 2 at all"
     for G372R, which "could not be modelled". So working-model line 27 reads as one spectrum with a graded
     mechanism, but only one allele has any mechanistic datum. This is the seed of question B.
* Held but not carried by the result: a section 0 `Defects` item (label "(Piard)" on PAPER 025) is real and needs the
  candidate; I did not re-check it.

### #154 `RESULT_IT50Q08_IT_20261207.md` (Gabrd preprint, GPR17 preprint)

* Already consumed: `evidence_it29_C.tsv` row C10 (source_depth now `partial_fulltext`, `transfer_breakers` carries
  the convulsant-dependence and the Smart-seq2 mismatch) and map row IT50-Q08 (split: Gabrd answered, GPR17 open). Two
  of the four proposals are therefore applied.
* Result sentence: "The convulsant of the clemastine experiment is named nowhere on the page, in the legends or in
  the figures, so the confound stays a labelled conditional inference."
* Held consumer sentences still behind: `levers_notes.md` line 25, "GPR17: not opened (no PMID reached)" is now
  "abstract only, preprint, no PMID; knockout OPCs: minor role in OPC differentiation in development, marginal effect on
  remyelination" (history file, stays as written; this is a lead for the next levers revision). Line 15 ("the OPC
  maturation delay on null neurons is a candidate consequence of the neuron ... not shown causal; correcting it is
  tested, not assumed") is **unchanged**, as the result itself concludes.
* Strengthens, without changing a sentence: `levers_notes.md` line 15's own label, "most compound evidence for this
  lever is adult injury or wild type ... transfer to development is not established", by one further clemastine
  datum that cannot separate a myelin action from an antimuscarinic one if the convulsant was muscarinic.
* Relevance to RP-016 not yet drawn: the preprint's own statement that protection is convulsant-dependent (increased
  susceptibility to one convulsant, tolerance to two others) is the same preparation-and-endpoint qualification RP-016's
  `why_now` asks for. It adds nothing to RP-016's design; it is a cited illustration that a global constitutive loss
  changes the seizure phenotype in opposite directions by convulsant.
* Open, not mine: GPR17 stays abstract-only; the 403/challenge page is the result; no retry here.
* Staged receipt (`research/receipt_staging/it51/`) is still unrecorded (ledger on the unlanded branch).

### #155 `RESULT_IT44Q05_IT_20261207.md` (PDK protein per class, mouse)

* Result sentences: "PDK4 is low everywhere and never the largest." and "no single neuronal 'dominant isoform'; it
  differs by neuron type and preparation, so do not choose a probe from it."
* Consumed (map): IT44-Q05 CONCLUDED for mouse; IT49-Q04 narrowed for mouse only; IT49-Q09 unchanged. Pending: the
  INV-07 `next_test` append (`investigations.tsv` has 0 hits for `pdk_protein_it50`; the file waits for the translation
  branch) and receipt `FTR-20261207-26523646-01` in `receipt_staging/it50/`.
* Changes held premises (from the result's own table, "Against the RNA reading of `pdh_pdk_sci44_20261110`"): "mouse
  astrocytes are PDK4-dominant (P7 sorted RNA, another study: PDK4 share 0.69)" does **not** hold as protein in this
  P8 preparation (PDK4 share 0.02; PDK2 0.52); the AZD7545 "core-bound rows (PDK1 + PDK3) cover 0.12 of mouse
  astrocyte RNA" becomes 0.46 in acute and cultured astrocyte protein. Cross-study (P7 RNA vs P8 protein): the result
  does not say which preparation is wrong, and neither do I.
* Held statements untouched: all human PDK statements (no human material).
* New use, not in the result: WWOX protein is quantified in all four classes within 5-fold (no neuron enrichment); the
  same deposit and `extract_it44q05.py` accept any gene list ("Lead, not queued"). That is the instrument for
  question C (protein-defined class markers instead of RNA markers).

## 2. Three discovery questions outside the antiseizure-compound strand

All predictions below are fixed in this file **before any step is run** (none was run). For A and C I have seen
aggregate values from held results (ADV-303, ADV-233, ADV-239, the P47T package README) and the cerebellar
leave-one-library-out mature scores of ADV-303; I have not opened any per-animal forebrain value of the stage sets, nor
any per-animal OXPHOS value, and I say so where it matters.

### A. Is the forebrain mature-oligodendrocyte fall in the P47T hypomorph a genotype effect or the state of two animals?

* Relation: **new combination in the repository.** Parts held and never joined: (i) ADV-303: mature-marker median
  negative in HPC, CTX and PFC (-0.194, -0.460, -0.621) and positive in cerebellum (+0.500, thin: +0.304 after dropping
  WT M3); (ii) ADV-233/ADV-239: forebrain TNF, IL6 and HYPOXIA enrichments are "carried by two of five mutants (M6, F8),
  the two that also show the activity-gene surge"; the cerebellar lipid calls survive all seven single removals;
  (iii) `levers_notes.md` line 25: "less activity raised markers in neonates"; (iv) #154: lower excitability with
  more hippocampal myelin, none in the corpus callosum. For the cerebellum a leave-one-library-out table is held
  (`VERIFIER_REPORT_AS_DELIVERED_ADV303_IT28.txt`, mature set: +0.354 without M6, +0.633 without F8, +0.304 without
  WT M3, +0.485 without F10), so M6 contributes there; for the three forebrain regions I found **no** leave-one or
  leave-two-out of the ADV-303 stage sets and no M6/F8 line in the ADV-303 result file (grep, 2026-12-09; the verifier
  report prints only the cerebellar table in what I read). Literature novelty of "activity-dependent myelination" itself
  is a **known relation**; its application to this hypomorph is the combination.
* Two explanations separated: **E1** the forebrain fall is an activity or seizure-burden consequence carried by the two
  high-activity mutants (the deposit has no per-animal seizure record); **E2** it is a genotype-wide shift of the
  oligodendrocyte lineage present in all five mutants regardless of activity score.
* Prediction (fixed now): E1 predicts that without M6 and F8 the forebrain mature-set median shrinks to under half of
  its full value in at least two of three regions, and that among the five mutants the per-animal mature score falls as
  the per-animal activity score (Nptx2, Bdnf as in IT12's identity check) rises (rank correlation at or below -0.7 within
  region; n = 5, coarse). E2 predicts the median keeps at least 70 percent of its full value in at least two regions and
  that the correlation has absolute value below 0.5. Anything between is "not resolvable", as ADV-233 did.
* Strong counterexample to E1: mature-marker transcripts (Mbp, Plp1, Mog type) are long-lived; an acute state of two
  animals at euthanasia (a seizure shortly before) cannot lower them in hours. E1 survives only as **chronic** burden,
  which the deposit does not record. A positive E1 result would therefore point to chronic activity, not to the day.
* Decision it would change: whether the ADV-303 sign reversal (forebrain down, cerebellum up) may be cited as a
  regional property of the hypomorph at all; and whether a pilot under RP-016 must carry per-animal seizure burden next
  to the myelin readout (RP-016 already says the same animals must carry both; this would say why).
* Cheapest step, no laboratory, no download: re-run `per_animal_scores_adv233.py` and the leave-two-out logic of ADV-233
  on the ADV-303 stage sets (held counts, GSE215425, sets frozen in ADV-303 before the run); one table, about an hour.
* Rejecting observation: median kept at or above 70 percent after removing M6 and F8 in at least two forebrain regions
  **and** no correlation with the activity score rejects E1; a median that shrinks below half rejects E2 in the forebrain.
  The cerebellar half of ADV-303 is rejected if any single-mutant removal leaves the mature median below +0.3 (the
  held table already shows +0.304 and +0.354 for two removals, so this margin is thin).

### B. Is the milder end a graded loss of WWOX function, or loss of one interface?

* Relation: **new combination in the repository**, with a **novelty to check** against the literature (structure-based
  predictors of severity for WWOX missense alleles; Mallaret 2014 could not model G372R, an AlphaFold-era model was not
  looked for here, so I do not say "no one has").
* Two explanations separated: **G (graded)** both mild alleles retain partial amounts of the activities the null loses,
  so severity tracks residual function; **S (specific)** the mild alleles remove one interaction (P47T: WW1 peptide
  binding, protein present in the one culture examined) and the second mild allele (G372R, outside WW1) removes a
  different one; severity tracks *which* interface is lost, not how much.
* Prediction (fixed now): if S, the severe-end missense alleles of the held cohort tables (`PAPER 018`, `PAPER 040`,
  `PAPER 117`) sit at buried or highly conserved positions of the same domain as G372R, while G372R sits at a less
  conserved or more exposed position, so allele position separates mild from severe **within the domain**. If G, no
  positional feature separates them and the rank by predicted destabilisation tracks severity. Under G the P47T
  hypomorph's cerebellar changes (robust per animal, ADV-239) should be a smaller copy of a null-brain contrast in the
  same direction for most shared genes; under S a minority.
* Strong counterexample: severity varies **within** an allele. `CLAIM 017` Addition: "the largest severity variance in
  this table is *within* a genotype rather than between syndromes" (homozygous missense and nonsense patients alive at
  5 to 12 years; an adult at 40 with a missense genotype and a severe phenotype). If within-allele variance is as large
  as between-allele variance, no allele-level predictor, G or S, can explain the spectrum, and modifiers dominate.
  Also the held P47T and null contrasts differ in age (150-280 days against P17) and activity state; the P47T README
  reports the glycolytic genes up in P47T and lower at P17, which is an age or activity effect until separated.
* Decision it would change: whether the milder end is a **dose** problem (supports gene addition or any expression
  raising strategy as the unifying lever) or an **interface** problem (supports per-partner pharmacology, and makes the
  P47T mouse a model of one interface, not of the mild end). Also whether the "genotype-aware counseling" sentence in
  `CLAIM 017` (Clinical meaning) has any mechanistic footing.
* Cheapest step: (1) tabulate the missense alleles of the three held cohort papers with phenotype class and residue
  (held text; I have **not** opened those tables in this window, so the premise that SDR-domain severe alleles exist in
  the tables is to be read first, not assumed); (2) read position and conservation from a public structure model; no
  tool is installed or run here and nothing is paid; (3) tabulate what is held on P47T-only versus null-shared genes at
  adult ages if any adult null or conditional contrast is held (not checked).
* Rejecting observation: for S, severe and mild SDR-domain alleles indistinguishable by position and conservation
  **and** a within-allele severity spread larger than the between-allele spread in the table. For G, a clean positional
  split within one domain.

### C. Is the cerebellar OXPHOS programme of the hypomorph neuron-intrinsic, or composition?

* Relation: **already known but unused** (plus a new combination). The paper's Figure 9c and the repository's
  `bars_it12.tsv` print `OXIDATIVE_PHOSPHORYLATION` as the **top cerebellar hallmark (NES 2.84; re-run 2.85, BH q
  0.007, leading edge 130 genes)**; no portfolio row carries it (RP-036 carries cholesterol, fatty acid and mTORC1
  only) and `composition_correlations_it12.tsv` has no row for it. New in this window: the PDK class map (#155) and the
  deposit that gives protein per class, so class markers can be defined at protein level; and that cerebellar granule
  neurons are the one neuron preparation with PDK2 largest (share 0.43; cortical cultures PDK3 or PDK1), with WWOX
  protein within 5-fold across classes (so abundance of WWOX does not mark a vulnerable class). The human milder
  end presents as **cerebellar ataxia** with epilepsy (Mallaret 2014's title), which makes the cerebellum the one
  structure where the mouse and the six patients meet.
* Two explanations separated: **C1** a neuron-intrinsic mitochondrial-metabolic programme in cerebellar neurons (a
  cell-state change, a possible compensation); **C2** a composition effect (class fractions change in the 4 against 3
  libraries, for instance the mature oligodendrocyte fraction that ADV-303 already puts up by +0.500).
* Prediction (fixed now), on the seven cerebellar libraries: C1 predicts the per-animal OXPHOS set score tracks a
  **neuron-class** marker score (rank correlation at or above 0.7) and does not track the mature-oligodendrocyte set,
  and the group difference survives after the neuron score is partialled out (residual difference still positive in
  all three mutants). C2 predicts the OXPHOS score tracks the oligodendrocyte or another glial set (at or above 0.7),
  and the residual difference after partialling out that set is absent in at least two of three mutants. Add the
  PDK/PDH read from the same table: Pdk2 (largest PDK protein in granule neurons), Pdha1, Pdp1 per animal, as an
  observation without a predicted sign (IT12 carried Pdk1 only; no other PDK gene has a stored row in `genes_it12.tsv`).
* Strong counterexample to C1: the same hypomorph shows progressive cerebellar degeneration (PAPER 007 title); loss of
  neurons would lower, not raise, neuron-weighted OXPHOS transcripts. If degeneration is Purkinje-restricted the
  granule majority is unaffected, but then the programme is a Purkinje-small-share signal and C1 loses its simple form.
  Counterexample to C2: oligodendrocyte-lineage cells are not an OXPHOS-rich class by the usual transcript
  atlases; the claim that an oligodendrocyte fraction explains a 130-gene OXPHOS leading edge needs the protein table
  to be true (#155's deposit can state the class share of the leading edge's proteins).
* Decision it would change: whether a **cerebellar metabolic row** enters the portfolio (alongside RP-036, which is
  parked as composition-not-rejected) or the OXPHOS bar is closed as composition in one step; and, if neuron-intrinsic,
  whether INV-07's PDK axis needs a cerebellum-specific isoform premise (PDK2) instead of the forebrain-derived one.
* Cheapest step, no laboratory: (1) per-animal OXPHOS set score on the 7 cerebellar libraries (script pattern held:
  `per_animal_scores_adv233.py`, TMM-normalised counts); (2) rank correlation with neuron and glial sets, with class
  markers taken from `pdk_ibaq_shares.tsv`-style protein shares of the PXD001250 deposit rather than from RNA; (3)
  class share of the 130 leading-edge proteins from `extract_it44q05.py` (accepts any gene list); (4) Pdk2, Pdha1, Pdp1
  per animal. Held data only; about half a day; no download beyond what the held scripts already read.
* Rejecting observation: C1 rejected if the OXPHOS score tracks glia at or above 0.7 and the residual group difference
  vanishes after partialling out; C2 rejected if it tracks neuron class at or above 0.7 with a surviving residual, or
  if the leading-edge proteins are not enriched in the class that carries the composition change. With n = 3 mutants
  and 4 WT, a rank correlation above 0.7 is reachable by chance; the partial-out step and the protein-class share are
  the discriminating parts, and the result is to be read as "not resolvable" if they disagree, as ADV-233 did.

## 3. Which first, and why (not run)

**Run C first.** (1) It is the only one of the three whose object is already a *result nobody has used*: the top
cerebellar bar of the model that is the repository's only experimental counterpart of the milder end, in the one
structure the human phenotype names (ataxia). (2) It reuses what this window's reading just produced: the per-class
protein instrument of #155 and the animal-level discipline of ADV-233/239, whose finding that the cerebellar calls
survive every single removal is the reason this signal is worth class-resolving. (3) Either outcome is informative: a
composition answer closes a top bar in one step; a neuron-intrinsic answer opens a row outside the antiseizure strand
with a PDK2 premise that #155 makes testable. (4) The same per-animal table also carries A's cerebellar half, so A's
cerebellum arm comes free; A's forebrain arm should follow because it tests whether the ADV-303 sign reversal is a
property of the mutant at all. B is last: it needs a step I have not been able to confirm exists (the allele tables
read first) and its strongest counterexample (within-allele variance) may cap what it can say; but it is the question
with the largest consequence for how the mild end is read, and I would not drop it for that reason.

## 4. Proposals (none applied; no shared consumer edited)

| # | Recipient | Proposal |
|---|---|---|
| 1 | `open_questions_map.tsv` IT52-Q01 | status OPEN to CONCLUDED (route closed, reasons stated), cite #136 and add evetifator as one more row of the same assay; keep the direction caveat |
| 2 | `CC-20261207-ORCHESTRATOR-IT54-CLAIM017-01` | at application time also bound PAPER 007's "phenocopying SCAR12" and working-model line 27 "hypomorphic" to the one-family / one-allele evidence (section 1, #147) |
| 3 | `levers_notes.md` next revision | replace "GPR17: not opened" by the abstract-depth sentence of #154 |
| 4 | INV-07 `next_test` | append from `pdk_protein_it50_20261207/consumer_delta.md` row 4 once the translation branch has landed (already pending there) |
| 5 | ADV | assign question C (then A) to one window; B after the allele tables are read |

## 5. Limits and what this file is not

* Reading and design only; nothing computed. Numbers from held results are carried by file and row, not recomputed.
* #136, #147, #155 carry the checks and limits of their own results (one reader each at most); my "consumption"
  statements rest on the consumer sentences quoted, found by name and content grep; a consumer that cites a result
  by a different name would be missed.
* The 2026-12-08 duplicate check for IT44-Q05, chembl_bymolecule and claim 017 was repeated for the three questions: no
  held result tests per-animal stage sets without M6 and F8 (A); no portfolio or map row names the cerebellar OXPHOS
  bar (C; search: `OXIDATIVE_PHOSPHORYLATION` over the repository's `*.tsv`/`*.md`: only the P47T package, the NRF2
  premises table and the leave-out tables of ADV-233/239); for B, no held allele-by-position table was searched for beyond the registry lines
  quoted (negative = not searched, not "absent").
* No safeguard or classifier refusal occurred in this window.

---
Cost (measured, `session_model_census.py --json` on this window's transcript, read before the last edits): model `claude-sonnet-5-5`, effort `high` on all 43 turns; output 44,912 tokens; cache read 3,836,766; peak context 146,599; birth context 32,968. No delegate was dispatched. Outcome of intake labels: not applicable (no external report).
