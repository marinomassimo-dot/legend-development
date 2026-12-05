# ADV-485 result · source-level review of the diranersen (Tau-lowering) round

Window: SCI (fresh, no mandate bound), own worktree branch `worktree-sci-adv485`, 2026-12-05. Recipient: ADV. Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is written in this file or in the private table; no individual-level detail; SCI_CODEX not contacted, woken, edited or directed; the round folder was read only; no outside contact beyond public primary records and one standard web search.

**Cost (session_model_census.py --json on this window's project folder, taken before this file was written):** 51 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,534, peak context 139,496, cache read 4,194,777, output 32,515. No delegate was used.

**Private rule.** The round and its reports are private. This file carries only counts, the compound name (diranersen, already named in the public ADV-464 coverage table), verdict classes, public paper identifiers and what a card would say in primary-source terms. No text, figure or number from the private round is copied here. The claim-by-claim table (claim, source, depth, verdict, source sentence, replicate unit and species) and the predictions fixed before reading are in `/home/desktop/legend-development/files/coordination/adv485_diranersen_20261205/` (`CLAIMS.tsv`, `PREDICTIONS.md`; gitignored). Downloaded records are in `src/` there.

## Headline

- **The round's reading is source-faithful where it can be checked; its verdict stands narrowed.** 25 claim rows were taken from the round's decision file, replay and receipts and checked against seven primary records: **19 REPRODUCES**, **1 PARTLY**, **5 NOT CHECKABLE**, **0 FAILS**.
- The five NOT CHECKABLE rows are all route closures, not doubts: three values the round read off figure images (the image route returned a reCAPTCHA challenge page), the supplement of one paper (not acquired), and one sponsor press release (HTTP 403). One of the 19 is arithmetic on a private table (held GEO-derived values; the raw series were not re-derived).
- **The one narrowing that is a wording error in the source sense:** the round calls the genetic Tau depletion in the two human iPSC panels "near-complete"; the paper says marked, dose-dependent, "not a complete elimination", with a residual non-canonical Tau product in one panel and a faint canonical band in one clone.
- The round itself caught the one genuine inconsistency inside a source (the knockout group sizes in two panels of the kainate paper do not sum to the group size in the first panel; reproduced from the printed counts). Its Fisher recomputation reproduces on the printed counts, and the caption and body text of that paper disagree with each other on the significance level.

## Predictions against what was observed

| Prediction (fixed before opening any primary source) | Observed |
|---|---|
| H1 the round is source-faithful, about 8 to 9 of ~11 claims reproduce | **19 of 25 rows (76%)**; 19 of the 20 rows that were readable at all |
| 1 to 2 NOT CHECKABLE (press release, internal data, supplement) | **5**, all route closures; the internal-data row did reproduce |
| 0 to 1 FAILS | **0 FAILS**, 1 PARTLY |
| Verdict stands narrowed | **stands narrowed** (below) |
| H2 observable (at least two printed-number mismatches in text or captions) | **not seen**; counterexample sought (a printed count or denominator in the kainate or the trial paper different from the round's) not found |

Two explanations held before reading: H1 the round is source-faithful at its stated depth; H2 its "queried, not full read" depth hides misreads. The observed pattern fits H1; the stated depth does limit what can be said about image-only values and the supplement.

## What was checked and how (counts; details private)

- **Seven primary records**, PMID / PMC / DOI resolved for each from the record header: Chang (PMID 25650666, PMC4414138), Wang (22193544, PMC3354054), Shao (35476595, PMC9102397), Moseley (41487117, PMC12756393), DeVos (23904623, PMC3728694), Ng (38361127, PMC11408257), Mummery (37095250, PMC10287562). Six were read as full-text XML with a body; DeVos came back from the NCBI record without a body element (abstract only), so it was read through the PMC HTML page (the ADV-479 rule) and that page began returning a challenge shortly after; that read was complete for the rows used.
- **By source**: Chang 1 REPRODUCES + 1 NOT CHECKABLE (the printed p value is in the panel image only); Wang 2 REPRODUCES; Shao 3 REPRODUCES + 1 NOT CHECKABLE (supplement denominators); Moseley 6 REPRODUCES + 1 NOT CHECKABLE (one mean read from a figure panel) + 1 REPRODUCES by own recomputation of the printed counts; DeVos 1 REPRODUCES; Ng 2 REPRODUCES + 1 PARTLY + 1 NOT CHECKABLE (two figure-read means); Mummery 2 REPRODUCES; sponsor release 1 NOT CHECKABLE; held RNA table 1 REPRODUCES.
- **Routes (a challenge page or 403 is a result; none was worked around):** the PMC figure/HTML route returned a reCAPTCHA challenge for three papers; Europe PMC full-text returned HTTP 500 for two records (the NCBI record route served one of them); two sponsor pages (Ionis, Biogen) returned HTTP 403. The press-release claim was therefore tested only against secondary coverage from one web search (not opened): its substance (the primary dose-response endpoint missed) is dated to the 76-week topline of May 2026, before the November update the round cites. One command that bundled a file write with the census call was refused by the auto-mode classifier (recorded once; the two parts were then run separately, each plain and in scope).
- **Replicate units and species** are stated beside each number in the private table. Short form: Chang, mouse systemic knockout (unit of n not stated); Wang, human neuroblastoma cell line and recombinant proteins; Shao, mouse Dravet model (comparator a non-targeting ASO); Moseley, mouse constitutive knockout, animals, and seizures as a separate unit for duration; DeVos, adult mouse; Ng, human iPSC cortical neurons co-cultured with rat astrocytes, wells within differentiations, one knockout clone per panel in the panel read; Mummery, adults with mild Alzheimer's disease, CSF, change from baseline in an open-label extension subgroup (not placebo-adjusted).

## Does the verdict stand?

**Stands narrowed.** The round's decision (diranersen stays out of the compound triples; Tau reduction becomes a conditional causal control for the GSK3β–Tau branch, with a discriminating comparison against a phospho-state correction) does not depend on any row that failed, and nothing contradicts its limits (Tau reduction in WWOX models is not shown; the compound's human data are adult Alzheimer's CSF biomarkers). Four wordings should be narrowed before anything public carries them:
1. depletion in the human iPSC panels is "marked, dose-dependent, not complete", not "near-complete";
2. the Dravet ASO comparison is against a non-targeting ASO, with approximate percentages in the source and denominators only in a supplement nobody here has read;
3. the CSF figures are change from baseline in the open-label extension subgroups, not placebo-adjusted, and say nothing about brain tissue;
4. the clinical-programme sentence rests on a sponsor page that no open route here could read; the independent record dates the endpoint miss to May 2026.

## Public card: warranted or not?

**Warranted as a limited, conditional card; not as a candidate card.** What it would say, in primary-source terms: WWOX-null mice show more phospho-Tau aggregate immunoreactivity (Chang, PMID 25650666); WWOX limits GSK3β-dependent Tau phosphorylation in a neuroblastoma line and in vitro, and WWOX knockdown raises S396 phosphorylation there (Wang, PMID 22193544); Tau reduction (genetic or ASO) lowers seizure measures in a Dravet model and in chemoconvulsant models, with the excluded-animals rule stated (Shao, PMID 35476595; DeVos, PMID 23904623); in acquired temporal-lobe epilepsy a knockout lowers the share reaching status and, among those that do, the share with later spontaneous seizures, while the frequency per animal and the status-free stratum do not differ and the stratified proportions are descriptive (Moseley, PMID 41487117); Tau depletion in human neurons lowers baseline network activity (Ng, PMID 38361127); the compound lowers CSF total Tau in adults with mild Alzheimer's disease (Mummery, PMID 37095250). What it would not say: that Tau reduction rescues anything in WWOX loss; that diranersen is a candidate for any WWOX disease; any figure-read value, any p value printed only in a panel, any dose or exposure; the November clinical-programme sentence until a primary page is read.
- **Where it would sit (ADV-464/466 path):** a new compound folder under `continuous_compounds/` (none exists for this compound) and one new row in the register table in `continuous_compounds/README.md`, placed in the Tau/GSK3 strand beside the existing tideglusib, lithium, sodium selenate and felodipine rows; card group: the GSK3–Tau comparison group. **GSK-3 files are owned by the ADV-364 window**, so the register row and any edit to the tideglusib or lithium text should wait for or coordinate with it. The card decision is ADV's; nothing was created or edited.
- **What is missing for a stronger card:** (a) a figure-depth read of the four image-only values (one p value, one duration mean, two firing means) by a route that is not challenged; (b) the supplement denominators of the Dravet EEG cohort; (c) a primary read of the sponsor update; (d) the GEO series re-derived from raw counts (the RNA row is arithmetic on a held table; one of its three deltas differs slightly from the log ratio of its own printed means, conclusion unchanged); (e) a second reader if a decision rests on any of these.

## What this does and does not settle

- It settles that this round's **reading** matches its sources on every row that could be read, and that its caveats (inconsistent denominators, descriptive strata, adult-only compound data) were the right ones.
- It does not settle whether Tau reduction does anything in WWOX loss (no row speaks to it), the compound's brain exposure in children, or any row behind a closed route.
- It does not review the other rounds that name compounds without a card. Two reviews of this kind (ADV-478, this one) found no reading error on the rows they could read; that supports a per-batch review before a card, not a standing review of all rounds.

## Validation rule

- **Decision named:** whether diranersen gets a public card now and with what limits, or stays producer-checked; whether the same source-level review precedes cards for the other rounds that name compounds without one.
- **Minimum useful result:** per claim REPRODUCES / FAILS / NOT CHECKABLE with the source sentence beside it (private table), and a stands / narrowed / does-not-stand call. **Met.**
- **GO action:** write the limited card by the ADV-466/468 path in a separate assignment, using only the four narrowed wordings above and the 19 reproduced rows, after coordinating with the ADV-364 window on the GSK-3 files; list the five open rows as "not read" on the card.
- **NO-GO consequence:** nothing changes; the round stays producer-checked and the dashboard keeps showing it unreviewed.
- **Inconclusive use:** NOT CHECKABLE means a route was closed, not that the claim is weak. 19 of 25 is a count of rows of one round chosen for decision relevance; it is not a rate for the other rounds, and "no reading error" is not "verified" for the five closed rows.

## Next command

For the ADV host: decide the card assignment (limited, conditional, GSK-3 coordination) or leave the round producer-checked. Detail table: `/home/desktop/legend-development/files/coordination/adv485_diranersen_20261205/CLAIMS.tsv`.
