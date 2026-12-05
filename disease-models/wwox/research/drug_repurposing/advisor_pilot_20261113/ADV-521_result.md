# ADV-521 result: repair round on the fenfluramine, pridopidine and diranersen cards after ADV-516's third blind reading

Window: SCI, 2026-12-05, own worktree `worktree-sci-adv521`; no mandate bound; `mandate_watch` untouched; no delegate; SCI_CODEX not contacted. Measured cost (`session_model_census.py --json --dir <own project folder>`, before the final commit): one transcript, claude-sonnet-5-5, 68 turns, effort high, peak context 180 188 tokens, cache read 7 196 527, cache creation 169 482, output 43 227. Research use only; nothing here is medical advice. No dose, regimen, concentration or exposure figure of any drug is written in this record, on the three cards or in the dated notes. No classifier or safeguard event; no Write or Edit refused; no 403 or challenge page met by this window (the sponsor-page 403 on the diranersen card is the dossier's record; I did not contact those pages).

ADV-516's files were read as the reader's findings: Part A at commit `027cff037` (read through `git show`), Parts B to D in the job file named by the assignment (read only). The assignment file ADV-521.md was not yet on `main` when this window started (`b843828ff`); it was read from the ADV checkout (read only) and landed later (`25dafc1ca`, identical text).

## Decision, validation rule

- **Decision changed by this result:** whether the three cards go to the deploy after a final check of the changed sentences; the expected live section hash.
- **Minimum useful result:** the three accuracy items (F7, D3, D4) re-checked at source and corrected; every other REPAIR item re-checked and settled, partly settled or left open with a reason; the three cards the only ones changed against the build of landed `main`; hash, card count and no-dosing check. Reached.
- **GO action:** deploy the Pages package from the commit that carries this result; the live `compound-analyses` section should then carry sha256 `458b951b7e03b5660ea969390fe96067a18b92a96309b6d13fb4e62b1be8c0ec` (457 528 bytes, 242 cards) if nothing else changes that section before the deploy (ADV-520's phrase swap, when it lands, will change it again: rebuild then). Nothing here says the page is live.
- **NO-GO consequence:** the live section keeps the hash of landed `main` (`9b52191f3ad6f026d2aea05584628252bdfa16ea2bc4cd0a96a9618f0091180d`, 454 693 bytes); D4 stays a false-in-letter absence sentence and F7 and D3 stay one-sided on a public page.
- **Inconclusive use:** if the live hash differs from both, run `ADV-464/section_check.py` between the live page and the build named here before concluding anything.

## Build (measured)

| Item | Value |
|---|---|
| Base | `repurposing_view.py package --pages-out` on `git archive` of landed `development/main` `226ca6402` (separate directory): section `9b52191f3ad6f026d2aea05584628252bdfa16ea2bc4cd0a96a9618f0091180d`, 454 693 bytes, **242 cards** |
| New | same command on this branch (landed main merged in; no conflict, no overlap with ADV-520, which had not landed): section **`458b951b7e03b5660ea969390fe96067a18b92a96309b6d13fb4e62b1be8c0ec`**, 457 528 bytes, **242 cards** |
| `section_check.py` base vs new | added `[]`, removed `[]`, changed `['diranersen', 'fenfluramine', 'pridopidine']` only |
| `dose_scan.py <new> --reviewed ADV-476/reviewed_nondosing.txt` | unreviewed dosing hits **0**, reviewed non-dosing 5, files scanned 42 |
| Diff scan of the added card words (155, 171 and 239 words) | no number with a drug-amount unit; the only numbers added are library and animal counts, dates and PMIDs |
| `repurposing_view.py check` | view is current (full, it) and (shareable, en) |
| Block lengths (characters) before and after | fenfluramine "What the analysis found" 2 700 to 3 291; pridopidine "What is still uncertain" 2 218 to 2 801; diranersen "What is still uncertain" 1 453 to 2 345: accuracy repairs lengthen the blocks (P8 and F8 are the open cost) |
| Links | none edited (label and target of every link unchanged) |

## The three must items, re-checked at the primary source

| Item | Primary record read today | Result |
|---|---|---|
| F7 | PubMed abstract of PMID 39119787 (Pérez-Pérez 2024, DOI 10.1111/epi.18037; mouse, abstract depth): "Pretreatment with NE-100 reduced the effects of E1R and fenfluramine in the kindling model"; in the kainate model NE-100 "rather enhanced and prolonged fenfluramine's antiseizure effects"; E1R "failed to influence electrographic seizure activity"; fenfluramine's kindling effects were "only limited ... without a clear dose dependency" | REPRODUCED; the card now carries both halves |
| D3 | PubMed abstract of PMID 41487117 (Moseley 2025, DOI 10.3389/fnsys.2025.1693339; mouse): lack of tau "did not prevent evoked seizures or the development of TLE" but reduced convulsive seizures during status epilepticus and the severity of spontaneous seizures | REPRODUCED; the card now says spontaneous seizures still developed |
| D4 | PMC10287562 Discussion (Mummery 2023, PMID 37095250, DOI 10.1038/s41591-023-02326-3; a phase 1b trial): "A randomized, double-blind, placebo-controlled phase 2 study of BIIB080 (MAPT Rx) is currently underway ... (Clinicaltrials.gov registration number NCT05399888)". **Registry record read through the public ClinicalTrials.gov API on 2026-12-05** (title, status, phase, dates only): phase 2, overall status ACTIVE_NOT_RECRUITING, status verified 2026-06, last update posted 2026-06-30 | REPRODUCED as an error; fixed from both records. **New finding not in the reader's file:** the registry brief title reads "A Study to Learn About the Safety of Diranersen (BIIB080) Injections ...", so a primary record pairs the name diranersen with BIIB080, and the paper pairs BIIB080 with MAPTRx. The card's limit sentence (ChEMBL 0 hits, PubChem not found, 2026-12-05) is kept; the sentence on how the two names are linked now names the registry title as well as the search-result snippets |

## Per-item state of the 32 items (F 10, P 11, D 11; the reader's header counted 31 and listed 32)

States: **S** settled, **Pt** partly, **N** not settled. "Fix changed" means my fix differs from the reader's after the source check.

| Item | State | What was done, against what |
|---|---|---|
| F1 | S, fix changed | "two sigma assays whose potency order reverses (all in the full dossier)": the decision note's reversal is between a functional recombinant sigma-1 assay and a binding assay, so "sigma-1 binding assays" would have been wrong |
| F2 | Pt | "follow-up is not scheduled"; "leaves open which comparison comes next and in what order". The tag "Follow-up deferred" is the generator label (90 of 242 cards): ADV's decision, not edited |
| F3 | S | outcome named ("per-animal discharge frequency") and "two-sided": ADV-499's script uses the absolute difference (3 240 of 12 870 labellings, p 0.2517), and the reader's own enumeration agrees |
| F4 | S | delta A8: Methods definition is the one stated for the analysis; counts depend on which was used |
| F5 | S | "later epileptiform activity"; semicolon instead of "so" |
| F6 | S | "two nominal administered levels (no exposure was measured)"; delta A10 and von Rüden |
| F7 | S, fix extended | both halves; E1R "alone did not influence electrographic seizure activity"; kindling "fully kindled mice" and fenfluramine's limited effect there (abstract) |
| F8 | Pt | disposition now first; four run-in labels (pilot, kindling acquisition, abstract depth only, rat electroshock); no "why it matters" sentence added (no source sentence would carry it without a new claim); the block is longer, not shorter |
| F9 | S | label "chronic intrahippocampal-kainate model" (the abstract's words). "established-seizure" is not in the abstract; the early-treatment paper (PMID 43106051, Introduction) does say its predecessor studied "acute effects ... in established chronic epilepsy" (PMC13815928, read 2026-12-05), so the delta's attribution was to that paper, as "established chronic epilepsy", not "established-seizure" |
| F10 | S | "(this concerns disease modification, not seizure control)", from the decision note |
| P1 | S, fix changed | comparator and counts from `native_bulk.tsv`: P17 mouse cortex GSE158682 4 control and 3 loss-of-function libraries, week-15 organoids GSE156243 2 control and 4; "WWOX loss-of-function" (the dossier's WT/LoF) instead of "knockout"; PET participants from dossier line 29 (published open-label study, no individual data) |
| P2 | S, fix changed | "disposition" with the probe role and "not advanced"; the collapsed block's own "defer" wording is left for ADV-520's page-wide swap |
| P3 | S | Smith-Dijak abstract: "restore the TTX-induced changes in YAC128 cultures" with pridopidine; YAC128 named as a Huntington model, not WWOX |
| P4 | Pt | ER, ALS, TrkB.T1, "neuronal work" and next-step "matrix" expanded; "native matrix transfer" and "matrix peaks" in the first sentence and the collapsed block remain unexpanded |
| P5 | S, fix changed | "the raw direction of the SIGMAR1 difference differs by stage without being attributable to WWOX" (the reader's parenthesis repeated two clauses already in the sentence); WWOX 2.90 to 3.35 progenitor, 2.54 to 0.52 neuron (delta dated addition of ADV-513) |
| P6 | S | "Context, not a pridopidine experiment"; Pinkston legend: "significantly longer latency to fall" on the accelerating rotarod (PMC13446085); "improved latency" removed |
| P7 | S | "(a note on another compound; linked below)" |
| P8 | **N** | structural move, out of the wording scope of this round; the block grew 2 218 to 2 801 characters because of P1-class accuracy repairs. Stays for ADV |
| P9 | Pt | "opposite" now in both places; the collapsed paragraph still restates the face |
| P10 | S | "was reported to rescue" |
| P11 | S | the discriminating clause ("to tell increased transfer from a larger ER source or slower clearance") taken from the collapsed block's own sentence |
| D1 | S | "None of the Tau-reduction results was tested in a WWOX model." |
| D2 | S, fix changed | the reader's fix named only the extension subgroups; Mummery Results show the fall in the randomized part against a pooled placebo group (Methods) and the 24-week values on day 1 of the extension in two subgroups (day 1 LTE part 2); the card now says both |
| D3 | S | see the table above |
| D4 | S | see the table above; registry status named with its date |
| D5 | Pt | not a link (assignment: do not edit any link): the mention now says what the lithium card covers (the Tau phosphorylation sites on which WWOX and GSK3B can both act, as that card states) |
| D6 | **N** | the tag "Assessment available" is the generator label of the class "unranked"; ADV's decision |
| D7 | S | seven PMIDs added inline; each resolved today by PubMed metadata (Chang 25650666, Wang 22193544, Shao 35476595, DeVos 23904623, Moseley 41487117, Ng 38361127, Mummery 37095250) and each matches the claim it sits beside at abstract level |
| D8 | S | "a validated knockdown (not assumed to be the compound itself)"; "(the intervention is set by the lithium and tideglusib cards)" |
| D9 | S | "(allele copy number)" |
| D10 | Pt | "refused automated access, HTTP 403" done; the strand label "Developmental signalling" is the register's strand column, not a card sentence: not edited |
| D11 | S, fix changed | one balancing sentence without percentages: adverse events (all mild or moderate) in a larger share of treated than placebo participants; larger mean ventricular-volume change in treated groups with no ventricular enlargement or related clinical findings on review (Mummery Results, Discussion; "without clinical correlates" alone would have been a paraphrase) |

Totals: **24 settled, 6 partly (F2, F8, P4, P9, D5, D10), 2 not settled (P8, D6)**. Numbers failing against primary records: 0 (the reader's finding; my own re-checks of the numbers I touched found none, and the replicate counts I added are from the dossier table and the primary abstracts). Not re-opened by me: DeVos full text, the Stocker supplement figure, the Sheeni tables; the reader's recomputations of the Stocker workbook and the GSE126075 table were relied on only where the ADV-499 script and the ADV-513 dated lines already agreed.

## Predictions versus outcome (`ADV-521/PREDICTIONS_before_edit.md`)

| Prediction | Outcome |
|---|---|
| F7, D3, D4 reproduce at source | **Confirmed**, all three; D4 also gave an unexpected registry title |
| at least 4 of 32 fixes need a changed wording; B (a fix adds an unsupported claim) or A (only trimming) | **At least 4 changed** (F1, F7, P1, P5, D2, D11); neither pure A nor B: no reader fix carried a number I could not find in a source (against B), but two reader fixes under-described the source (D2 omitted the randomized part; F1 mislabelled the sigma assays), which is the failure the standing method's clause 4 targets |
| "established-seizure" absent from the abstract | **Confirmed**; the phrase "established chronic epilepsy" is in the Stocker Introduction, so the label was a paraphrase |
| about 22 settled, 6 partly, 4 not settled | **24, 6, 2**: P8 and D6 are the only open ones; D5 and F2 are partial because a link and a generator label are not mine |
| 242 cards, only the three changed; dose scan 0; hash differs | **Confirmed** |
| no conflict with ADV-520 | **Confirmed at this commit** (ADV-520 had not landed); the F2 and P2 lines will meet its phrase swap when it lands: rebuild then |
| no drug amount added | **Confirmed** (diff scan) |

## Dated notes (additions only; history not edited)

`fenfluramine/reviewed_delta_20261205.md`, `pridopidine/reviewed_delta_20261205.md` (one dated paragraph each) and `diranersen/README.md` (one dated section with the registry query, fields and date).

## Method notes

Predictions first; each changed sentence re-read against its primary text through PubMed metadata, PMC XML (PMC10287562, PMC13815928, PMC6532531, PMC13446085) and the registry API, public read-only requests only, no identity sent; the held dossier tables (`native_bulk.tsv`, `decision.md`, the dated deltas) for counts and comparators. Cold re-read of the three rendered cards after the build found no new ambiguity in the changed sentences; the changed sentences are longer, which is the price recorded under P8 and F8. The process point for ADV: the three musts were found at the source comparison, not in a blind read of the card text, again; the reader's fixes needed a source check in 6 of 32 cases.
