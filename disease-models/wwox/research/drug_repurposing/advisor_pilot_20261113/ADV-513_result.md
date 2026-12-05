# ADV-513 result: repair round on the fenfluramine, pridopidine and diranersen cards after ADV-510

Window: SCI, 2026-12-05, own worktree `worktree-sci-adv513`; no mandate bound; no delegate; no outside contact beyond public NCBI E-utilities (PMC XML for PMC13525583, PMC13815928, PMC13768944, PMC10287562, PMC13446085; one PubMed abstract, PMID 36944490). Measured cost (`session_model_census.py --json`, before the final commit): one transcript, claude-sonnet-5-5, 47 turns, effort high, peak context 120 772 tokens, cache read 3 543 386, cache creation 110 067, output 28 870. Research use only; nothing here is medical advice. No dose, regimen, concentration or exposure figure of any drug is written in this record or on the three cards.

## Decision, validation rule

- **Decision changed by this result:** whether the three cards go to the deploy after a short check of the changed sentences; the expected live section hash.
- **Minimum useful result:** the five must items plus the author-instruction item applied and re-read against their primary text, the three cards the only ones changed against the build of landed main, a dose scan of the build, and the per-item state. Reached.
- **GO action:** land (done by this window on `main` through `safe_push.py`), then deploy the Pages package from that commit; the live `compound-analyses` section should carry the hash below. Nothing here says the page is live.
- **NO-GO consequence:** the cards stay as on `main` before this round (section sha256 `86a708df48fc4f48b848df782e51b449c084729addc4164d5746e56bc3563e3e`, 486 824 bytes, 242 cards); the ADV-510 items stay open on the three cards.
- **Inconclusive use:** if the live hash differs from the one below, run `ADV-464/section_check.py` between the live page and the build of the commit named below before concluding anything.

## Build

- Base: `repurposing_view.py package --pages-out <empty dir>` on the worktree at landed `main` 3c708ebbe (which already carries the ADV-504, ADV-507, ADV-509 and part of the ADV-511 landings): section `compound-analyses` sha256 `86a708df48fc4f48b848df782e51b449c084729addc4164d5746e56bc3563e3e`, 486 824 bytes, **242 cards**. (ADV-510 named `3d91ae5a...`; `main` has moved on since, so that hash is no longer the base.)
- New: same command after the three card edits: sha256 **`f3fb4152939cd572555e701526cef54f0d0f95b4730de1234f23bd00c3d74489`**, 487 433 bytes, **242 cards**.
- `section_check.py base new`: added none, removed none, **changed: diranersen, fenfluramine, pridopidine** (only these three).
- `dose_scan.py <new> --reviewed ADV-476/reviewed_nondosing.txt`: **0 unreviewed dosing hits**, 5 reviewed non-dosing, 42 files. Diff scan of the added text for numbers with units: no drug amount; the percentages added are a comparison of animal-level contrasts (7%, 26%, 30%) and a CSF Tau direction in a dated note (about 50%).
- `repurposing_view.py check`: view is current (full, it) and (shareable, en).
- Links: no link on any card was edited (the policy question stays with ADV and the operator).

## Predictions versus outcome (`ADV-513/PREDICTIONS_before_edit.md`)

| Prediction | Outcome |
|---|---|
| settled 15 or 16 of 19, partly 2, not settled P8 and D5 (+ perhaps D3) | **19 of 19 settled; P8 and D5 not settled by construction.** I was too cautious: D3 was settled by opening the trial paper's Discussion, and the "partly" cases (D1, F5) settled once the dossier and the source were opened |
| at least one proposed fix changed after the re-check, about 50% | **Yes (explanation B).** Five proposed fixes were changed, one because it was wrong (D1), four because they were redundant, muddled or too strong (F1, F7, P1, P2); details below |
| 242 cards, only the three changed | confirmed |
| dose scan 0 unreviewed | confirmed |
| no drug-level figure added | confirmed |

## Per-item state (card text on `continuous_compounds/README.md`; sources re-opened for every changed sentence)

| Item | State | What was done and against what |
|---|---|---|
| F2 | settled | "(parked: not advanced as a priority for a WWOX disease-modification pediatric trial; follow-up deferred)"; matches the dossier disposition "Park the WWOX disease-modification hypothesis" |
| F4 | settled | "higher than in vehicle-treated mice on some single stimulation days"; von Rüden Results (NMRI mouse, animals): "as compared to vehicle-treated mice" |
| P2 | settled, fix adjusted | "although WWOX is not lower in **that knockdown progenitor** library" (ADV-510's "the knockdown library" could be read as the neuron library next to it). Checked on the deposited GSE126075 table: progenitor WWOX 2.90 control, 3.35 knockdown (human cultured cells, n = 1 per stage and condition) |
| P6 | settled | the context item now states the finding: YAC128 mouse cultures and slices show higher miniature-current frequency while evoked glutamate release in slices is similar to wild type; re-read in the PubMed abstract of PMID 36944490 (abstract depth) |
| D1 | settled, **fix replaced** | ADV-510's clause "sponsor and database pages read only at title and snippet depth" does not match ADV-499: ChEMBL (0 hits) and PubChem (not found) hold **no entry** under diranersen, and only a search returned sponsor and secondary pages whose titles and snippets use the name (pages not opened). The card now says exactly that, with date and the two databases; a dated addition in `diranersen/README.md` carries the query and corpus |
| P1 | settled, fix adjusted | "so in this one deposit the direction of the SIGMAR1 difference depends on stage, and the lower reads in cortex and organoids are not extended to any one stage" (ADV-510's wording left the referent unclear) |
| F1 | settled, fix adjusted | "bear on exposure but leave the active species and the WWOX-specific functional response unresolved" (the proposed text repeated "active species") |
| F3 | settled | "changes it by less than 30% either way": re-run of the ADV-499 script on the deposited workbook (animal means, 8 v 8): ratios 0.93 to 1.26 for any other single animal, 0.264 for the highest vehicle animal; the 30% is the card's own rounding of 26% |
| F5 | settled | "a reading in which early treatment prevents the later events"; "the metabolite (norfenfluramine)" (named in the rat paper, no amount) |
| F6 | settled | "6 of 8 treated against 7 of 8 vehicle"; Stocker section 3.2 (mouse, animals) |
| F7 | settled, fix adjusted | the main text refers exclusions to a supplement (Fig. S1, predefined criteria); the card says so rather than naming reasons the main text does not give |
| F8 | settled | "(a mouse model, not a WWOX model)" added; the closing repeated-limit sentence deleted |
| P3 | settled | "held in the L-ergothioneine plasma-and-development note (linked below)"; the link itself untouched |
| P4 | settled | "three tested nominal levels in culture" (both uses) |
| P5 | settled | "improved rotarod latency in mice on days 2 and 3 against controls"; Pinkston Results ("as compared with controls") |
| P7 | settled | internal-review sentence deleted from the card; it stays in the delta section 3 as an inference |
| D2 | settled | "(two sponsor pages returned HTTP 403 on 2026-12-05)" as in the dossier; the 403 is stated as a result |
| D3 | settled | "(reported as a fall from baseline)"; Mummery Discussion re-read (PMC10287562): about 50% mean reduction from baseline of CSF total and phospho-Tau at the last read; no figure on the card |
| D4 | settled | "Depletion of Tau in the human iPSC knockout panels" |
| P8 | **not settled** | length of the pridopidine "What is still uncertain" block: 2 036 characters before this round, **2 218 after** (the P1, P2, P4, P5 and P6 clarifications add more than the P7 deletion removes). A structural move, not a wording fix; it stays for ADV and this round made it longer |
| D5 | **not settled** | "see the lithium card in this section" has no link; the generator cannot link inside text and links were out of scope |

## Dated notes (additions only; history not edited)

`fenfluramine/reviewed_delta_20261205.md` (comparators, single-animal range, exclusions), `pridopidine/reviewed_delta_20261205.md` (order of the WWOX TPM values, B3 depth, deleted internal remark), `diranersen/README.md` (name check behind the card sentence, direction of the CSF row).

## Method notes

Predictions first; each changed sentence re-read against primary text (XML bodies of the five PMC records, one PubMed abstract, the GSE126075 TPM table and the Stocker workbook, the last two as already downloaded by the ADV-499 job, read only). Two of ADV-510's three "cannot parse / inverts" fixes were themselves ambiguous, which is the pattern the earlier rounds showed; the cold re-read of the changed fenfluramine sentence after editing found no new ambiguity. Not re-opened: Wang, Chang, Shao, DeVos, Moseley, Ng (unchanged rows; no sentence about them was edited).

## Classifier and safeguard events

None. No Write or Edit was refused; no 403 or challenge page was met by this window (the 403 named in D2 is the dossier's record).
