# ADV-526 result · reviewed round claims of bexicaserin, soticlestat, carisbamate and felbamate entered in the four cards

Date 2026-12-05. Window: SCI (fresh, no mandate bound, ACTOR_ID orchestrator by stated assumption), own worktree branch `worktree-sci-adv526`. Recipient: ADV. Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in any file of this increment. No delegate, no outside contact beyond public pages and the PubMed tool (generic client string, no personal data), SCI_CODEX not contacted, ADV-407 not read, private round tables not copied or quoted beyond the ADV-522 public result.

**Cost (`session_model_census.py --json --dir` on this window's project folder, taken before this file was written):** 98 turns, model claude-sonnet-5-5 throughout, effort high, birth context 32,468, peak context 225,546, cache read 13,751,863, output 71,884. No delegate.

| Header | |
|---|---|
| Outcome | checked: every ADV-522 row classed REPRODUCES and the partly-checkable rows, by content against the card-feeding folders and against the primary records (bodied PMC texts for Massey, Cope, Williams, Hawkins, Wei, Hussain and Breton; registry API; three sponsor releases; abstracts for the four abstract-only sources); confirmed: none of the entered rows was on a card; changed: one dated note per compound and the register paragraph of each; recomputed: Hawkins seizure-free counts, Breton availability arithmetic, GSE158684 nuclei classes |
| Build | `repurposing_shareable_package.py --pages-out` on the merged tip of landed `main` 3b51e11a4 before and after the edit, 42 files, exit 0 |
| Live | **Nothing is live.** The deploy by the Actions-authorized role is next. |

## Duplicate check by content (2026-12-05; corpus tracked `disease-models/`, `framework/`, `governance/`; no top-level `analysis/` in this checkout; ADV-519 to ADV-525 review files excluded)

Searched each source by PMID, DOI, PMC id, first author, trial numbers, GEO id and the printed values. **No row was present on any of the four cards or in their dossiers and notes.** Present only outside the four folders, so cross-referenced and not re-entered as new: the granule-cell tonic NMDA-receptor result of Wei (ADV-354 result, receipt FTR-20261201-30594698-02: row S3 enters only the residual PV-interneuron and evoked-response results beside a pointer); the WWOX P47T spontaneous-seizure paper (held widely, absent from the carisbamate folder: entered with its count); the Breton resting potentials (held for other compounds, absent from felbamate). The two trial numbers appear in the 2026-11-27 bexicaserin registry check, which says "no submitted results": still literally true on 2026-12-05, so the sponsor release is a dated addition, not a correction.

## Predictions (file `ADV-526/PREDICTIONS_before_edit.md`, fixed before any edit)

| Prediction | Outcome |
|---|---|
| P1 0 to 2 entered rows already present in a card-feeding file | **Confirmed**: 0 on the cards; 3 held elsewhere and cross-referenced (above) |
| P2 re-read overturns 0 to 1 entered wording | **Refuted, 2 narrowings**: (a) ADV-522's label for the Cck-positive direction (below); (b) Wei's 220% of control is the value at -70 mV and 193% the one at +40 mV, so the two are not quoted as one number. The unit reading "43 percentage points" was avoided by not copying the headline percentages (rule 7) |
| P3 each card addition about 1,500 characters, unclipped | **Confirmed**: register text added 1,385 (bexicaserin), 1,165, 1,067 and 1,052 characters; for three cards the front excerpt (first two sentences of the register paragraph) is unchanged by the generator and the additions print whole in the detail block; felbamate has no split, so its additions print whole in the front block |
| P4 242 cards, exactly four change | **Confirmed**: added none, removed none, changed the four |
| P5 no dosing hit, a "percent of vehicle" or "per day" phrase the likeliest trigger | **Confirmed after one rewording**: the first check flagged the word "exposure" in "no matched-exposure contrast" (carisbamate); reworded to "matched-plasma" |
| P6 frozen pretests and dossiers byte-identical | **Confirmed**: the diff against landed main touches only the register file (four paragraphs), four new notes and this folder |

## What entered and what did not

| Compound | Entered (depth) | Not entered (reason) |
|---|---|---|
| bexicaserin | sponsor release of 2026-12-01 (broad-DEE trial, no genotype result, no results in registry), eligibility facts, poster dated 7 December and announced 24 November (releases, registry); restored-receptor mortality **higher** than the global null (Massey, full text); thalamic circuit-dependent sign (Cope full text, AES abstract at abstract depth); prolactin decoupling (Williams, full text); one-pool nuclei as a classifier-dependent lead (own recompute) | ILAE IEC 2025 abstract (not re-read: route not found again by one public search); Cope figure counts (classifier refusal in ADV-522, not retried); the ranking-direction sentence; the 4 December sponsor release (after ADV-522, unreviewed); headline efficacy percentages (rule 7) |
| soticlestat | second depletion magnitude (Hawkins Table 2: brain 24S-HC 49.6 ± 7.8% of vehicle, 48 treated juvenile Scn1a+/- mice) beside the card's 26 to 37% lower, labelled by model class and **not the same number**; the Dravet-model seizure-free counts against the printed 33% (own exact test 0.027, and 0.12 for the printed figure); sterol addition (Wei) with the residual results; abstract-level acquired-epilepsy statement | the round's own post-status-epilepticus depletion value and every Salamone number (abstract-only: publisher 403 captcha, no PMC copy) |
| carisbamate | WWOX P47T spontaneous-seizure endpoint with n = 3 (Hussain, full text); the two adult rat studies as opposite outcomes at abstract depth | "same order of plasma level", masking, EEG, event type (abstract-only; the plasma-matching sentence is explicitly not entered) |
| felbamate | resting-potential confound with Breton Table 1 values and cell and animal counts, labelled sensitivity arithmetic; two abstract-level statements | early spikes spared, sodium shift and its n, early-versus-later ratio, shifted availability rows (no body text reachable) |

## One narrowing of ADV-522 (not a change of any verdict)

Row B5 (bexicaserin P17 hippocampal nuclei, one pool per genotype). Input fingerprints match. Excitatory-assigned nuclei: lower in knockout under my simple presence rule (about 167 against 99 reads per million; the round 171 against 95; ADV-522 168 against 94). Inhibitory total: lower in knockout under three of four presence rules, higher under one (Slc32a1). **Cck-positive inhibitory nuclei: higher in knockout under the two rules that remove co-expressors of the excitatory markers or require two reads (about 114 against 255, 178 against 197), lower under three other presence rules (about 194 against 164; 297 against 210; 131 against 114).** ADV-522 reproduced the "higher" direction under its own rule; it is not stable across simple rules. The card carries the excitatory direction as a lead and says the inhibitory and Cck-positive directions depend on the classifier. Replicate unit: nuclei in one pool per genotype; they are not replicates.

## Measured

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`) | Bytes |
|---|---:|---|---:|
| Base: landed `main` 3b51e11a4 (one commit after dc2ecda90) | 242 | `033bcb86751753b8e96a4d003cbf001cf9c1a6960386c32e3bb14cfa2fc73f94` | 461,479 |
| New: that tree plus this edit | 242 | `613b355ae0bed5d47aed10ddeadaa409cc77c3750e2599ff7b114f0bef084ecd` | 467,918 |

Added: none. Removed: none. Changed: `bexicaserin`, `soticlestat`, `carisbamate`, `felbamate` (card text 711 to 2,381; 780 to 2,281; 875 to 2,331; 792 to 1,807 characters; the generator prints the register paragraph in the front excerpt and again whole in the detail block). Logs: `ADV-526/LOG_section_check_base_vs_new.txt`, `ADV-526/LOG_no_dosing_check.txt` (register text added to each card and the four notes: no mass, molar or per-weight unit; no dosing word in the added card text; PASS), `ADV-526/LOG_dose_scan_base_build.txt` and `LOG_dose_scan_new_build.txt` (ADV-476 `dose_scan.py`: 5 unreviewed hits in both builds, identical, all outside the four cards). Local checks: `repurposing_view.py check` current (full and shareable), `test_repurposing_compound_analyses.py` OK, `legend_lint.py` exit 0, `scripts/public_release_gate.py` exit 0. If a later landing changes the section, recompute with `ADV-464/section_check.py`; the card-level claim stays: against the build of the landed main only the four cards differ.

## Safeguards and challenges

No Write was refused by the auto-mode classifier in this window. Inherited and not retried: the figure-image fetch refused in ADV-522 (Cope Fig. 5 counts stay open); the publisher 403 captcha (Salamone) and the PMC browser-check pages (carisbamate and felbamate sources) are results and those routes stay stopped; the Europe PMC full-text route for the Wei paper returned a server error and the NCBI PMC efetch of the same record was read instead.

## Open (for ADV)

Whether the four additions change a comparison or next step (each note's "what these facts do not change" says they do not by themselves); a bodied-text route for the three PMC-listed abstract-only sources (not a request for PDFs); the ILAE IEC 2025 abstract if its book is located; the unreviewed 4 December sponsor release (baseline data of the broad-DEE population); the deploy of the Pages package by the Actions-authorized role.

## Validation rule

- **Decision named:** whether the four cards carry the reviewed round claims with limits before the next deploy; the expected live section hash is replaced by `613b355a…ed` if landed `main` is exactly the tree named above.
- **Minimum useful result:** per compound a dated note and one register paragraph, four cards changed and nothing else, unclipped, no dosing. **Met.**
- **GO action:** deploy by the Actions-authorized role; ADV decides separately whether any item changes a comparison or next step.
- **NO-GO consequence:** the cards stay as before; the claims remain in this note and the ADV-522 table.
- **Inconclusive use:** abstract-depth rows (soticlestat acquired-epilepsy, both carisbamate rat studies, both felbamate pharmacology sources, the AES abstract) are statements at that depth only; the nuclei row is a lead, not an estimate.
