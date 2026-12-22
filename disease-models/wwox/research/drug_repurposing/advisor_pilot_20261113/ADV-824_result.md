# ADV-824 — does anything notice a pointer to a withdrawn receipt; do the other "stable but inert" uses inherit the corrected premise?

HE (ACTOR_ID `plan`), 2026-12-22. No current file, manifest, registry or ledger edited. No check built for item (1).

## Item 1 — the class is one paper, and the manifest is not wrong by the decided rule

**Measured on the ledger as it stands (4,207 events).** Five events are withdrawn: one `receipt_invalidation` target
(`FTR-20260726-23446842-01`) and four `identity_correction` targets (`FTR-20260814-20530675-01`,
`FTR-20260909-20530675-01`, `FTR-20261127-25972184-01`, `FTR-20261128-16166580-01`).

| Where | Rows that name a withdrawn receipt as current |
|---|---|
| Deep-dive manifests (600, each has a `receipt`) | **1**: `PMID20530675.json` → `FTR-20260909-20530675-01` |
| Paper-registry rows of the form `Evidence depth: <depth> — FTR-…` (45 rows; other row formats are not covered) | **1**: the same paper, line 3559. One more cites `FTR-20260726-23446842-01` only to say it was quarantined, which is correct. |
| `-25972184-01`, `-16166580-01` | cited nowhere outside the ledger |

So it is one paper, not a class. Of the same 45 registry rows, 42 name the receipt the depth index returns and 2 name an older
active read of equal depth (PMIDs 34268881, 39416860), which is a different and harmless thing.

**Does any check notice?** One does, for a different reason. `manifest_receipt_provenance.py --pmid 20530675` classes
the manifest `SUPERSEDED_ARTIFACTS` ("reported, not a defect", decided 2026-10-20), because its declared receipt is later than
the earliest event that wrote it. No tool tests "manifest `receipt` is in the withdrawn set". `fulltext_receipts.py` and
`reading_state.py` use the withdrawn sets to compute depth, and `status` shows `-03` as the active one.

**Contesting the premise.** `-03` is not what the manifest should name. The decided field (2026-09-28) names the event that
*produced* the manifest, and `-03` has `outputs = []`; it cannot be a producer. `-03` is an `identity_correction` of
`-01`, which by protocol changes `study_id` and nothing else: depth, source fingerprint and the whole coverage map are
required to be identical. A verifier following the manifest to `-01` reaches the same complete read, carrying a
DOI field that is absent rather than wrong (the wrong Oncogene DOI is on the 08-14 receipt, which the manifest does not name).
The cost is small. The Orchestrator may want a dated pointer on paper-registry line 3559 saying `-03` carries the corrected
identity; I would not touch the manifest.

**Why no check:** one row in 600 manifests and one in 45 registry rows. A check would be a test for a row that already exists
and a template for none.

## Item 2 — two of twelve uses inherit the premise, plus uses without the phrase

The corrected premise (`DL-MECH-047` Correction 2026-10-03 and the 2026-12-22 pointer): P282A is **not** shown to be in the SDR
domain, and "function completely lost" is a statement about the overexpression assay, not about the allele in an organism.
What stands: in that assay P282A gave a stable protein, no HSC70 binding, no function. The pointer does not settle the SDR boundary.

The phrase occurs 12 times in 3 current files (dash-tolerant search).

| Use | Stands on |
|---|---|
| `working_model_current.md:49`, `:86` | **Own logic / own source.** :49 is a generic list; :86 is the ERLIQ degron residue required for a GSK3β function. Neither names P282A. |
| `discovery_ledger_current.md:739`, `:1407` | **Own logic.** A conditional ("if it were stable-but-inert"). |
| `therapeutic_hypotheses_ledger_current.md:321`, `:341`, `:351` | **Own logic.** An open assumption, a paper's missing function assay, a decision table. |
| `discovery_ledger_current.md:1257` | **Inherits.** "the *stable but inert* scenario that P282A has demonstrated empirically", linked to `DL-MECH-047`. |
| `therapeutic_hypotheses_ledger_current.md:438`, `:441` | **Inherits, both corrected clauses.** The heading calls it "a demonstrated phenotype"; the text says "P282A: same SDR domain … completely devoid of function" and concludes "for WWOX SDR missense variants, stability and function are separable". The "Honest limits" paragraph under it (:445) states the overexpression limit and the no-neurological-disease finding, but not the SDR boundary. |

Without the phrase, the same claim is carried by `dismissal_ledger_current.md` D-04 (:79, :103, :540: "stable and completely inert",
"in this gene the inert half is already documented") and `discovery_ledger_current.md:1356` ("completely abolishes the
tumour-suppressor function"). Those state the assay result as a property of the allele. Several `analysis/` files carry
it too (`proteostasis_rationale.md:96`, `mechanism_intervention_map.md:698`, and others); I did not read those, they are not current files.

One use disagrees with the rest and is closer to right: `therapeutic_hypotheses_ledger_current.md:342` says P282A "loses
function **without a stability defect**" and is a reminder about a substitution in the same domain, and says the SDR placement
is "the reader's arithmetic, not a claim of the paper" (the held text has no "SDR" string).

**Whether to repair, and what to say, is Science's and the Orchestrator's.** I counted where the phrase and the claim sit; I did not
re-read Zhang 2025. The sentence that would stay true everywhere is the pointer's own narrower one.

## Limits

- Item 1 counts only citations of an event id written in full; a row naming a receipt by another route is not seen.
- The registry count covers one row format (45 of the paper registry's rows).
- Item 2 is a text search. A use phrased another way ("stability and function separate") has only been looked for where P282A is named.
- No bytes were opened; both items are about records, so `files/` was not needed.

## Paste line for RP-081

ADV-824 2026-12-22: item 1 — withdrawn receipt named as current by 1 manifest of 600 and 1 of 45 registry rows, both PMID 20530675
(`-01`; the decided field names the producer, `-03` cannot be one); no check built. Item 2 — of 12 uses of "stable but inert"
in current files 2 inherit the corrected P282A premise (`discovery_ledger` :1257, `therapeutic_hypotheses_ledger` :438-441);
`dismissal_ledger` D-04 and `discovery_ledger` :1356 carry it without the phrase. Repair is Science's and the Orchestrator's.
