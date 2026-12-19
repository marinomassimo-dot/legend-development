# ADV-715 — three live notes narrowed, one pointer added (BATCH_20261219_004)

Orchestrator, 2026-12-19. Duplicate check: ADV-711 and ADV-712 results and today's batches 001 to 003 did not touch the notes after working-model lines 103, 148, 251 or add a pointer to CLAIM 035; the candidate is `CC-20261219-IT-WM103-NOTES-NARROWED-01`. Perimeter kept: Part 2 not applied in any form, the Title and Summary assertions of CLAIM 035 untouched, no CLAIM 011 or BLOCK 2 draft, no dose or vector amount (arm labels and survival percentages only).

## 1 · The retraction and the scope words
| Note after | What it said | What it says now |
|---|---|---|
| line 251 | "the arm is intermediate on the other families measured" | **withdrawn, in the note itself.** Body weight (P10, P15), clasping (P18) and survival to P60 are intermediate; P20 glucose and myelination are the authors' statement with no panel showing it; gliosis was quantified for the low dose only against wild type and the high dose and **lies above wild type (GFAP significantly)**; no low-dose arm for the spike-wave rate, behaviour or fertility. "Holds for adult survival" became "the last low-dose death is at ~77 days" |
| line 148 | "with no adult survival; a threshold cannot be told from a steep gradient with two doses" | no low-dose animal alive beyond about day 77 (the authors write that low-dose animals did not survive to P90; about 40 to 50% alive at day 60); **in the Figure 3 series** two dose arms cannot separate a threshold from a steep gradient; the paper's Figure 2 adds two doses of a vector without the post-transcriptional element, followed to P40 only |
| line 103 | "two dose points cannot separate..." | the same Figure 3 scope and the Figure 2 sentence (the lower of those two reported as insufficient to rescue lethality); intermediate "(P10, P15)", "(P18)", "about 40 to 50% alive at day 60" |
All three also say that a part 2 rewording was drafted, is not applied, and **failed its re-check of 2026-12-19**; each carries a dated line naming this candidate. Nothing above the notes is edited.

## 2 · The pointer on CLAIM 035
A reading note directly under the Title ("read the Evidence boundary field of this record (notes B1 to B6, added 2026-11-20) before citing the Title, the Summary or the Clinical meaning") and a bracketed pointer at the start of the Summary. Title, Summary and Clinical meaning keep their assertions. **Left unmarked on purpose: the Clinical-meaning item has no marker of its own** (the reading note names it in its text); and the **26 follower lines in other files carry no pointer**: they follow the Title as it stands, and are warned only by a reader who goes to the record.

## 3 · Checks
Drift FRESH (development/main equals HEAD); snapshot `backup/20261219_1630`; the gate's person, allele and concentration word tests on the added text: none; LINT WARN as before; growth anchors PASS; receipts chain OK. Derived: pathograph inventory and export regenerated (only a source digest changed; `--verify` CURRENT); no card, map or ranking moved, so no view trio. The wording of the three notes is the verifier's replacements by passage and was **not separately re-checked**; the pointer has no empirical content.

## 4 · What stays
The two Part 2 candidates stay PROPOSED and unmodified. ADV238 stays closed.

## 5 · A premise corrected: one dismech sidecar is guarded and was regenerated
The first push of this batch was **refused by the landing suites**: `test_derive_dismech_sidecar.py` (`test_committed_sidecar_reproduces_byte_for_byte`) turned red, passing on the remote tip. The cause is the bracketed pointer at the start of the CLAIM 035 Summary: `dismech_sidecar_016_024_035.jsonl` quotes the Summary verbatim in one `raw_registry_span`, so the span differed by exactly the pointer (one record of 53; nothing else). ADV-712 and ADV-715 ask not to regenerate the phase-2 sidecars on HE's statement that they are non-canonical and nobody regenerates them. **That is true of the derivations, and not of this file: a landing test requires it to reproduce byte for byte, and a stale one turns CI red.** I regenerated it with its own tool (`derive_dismech_sidecar.py`; `--verify-bytes` "53 records serialise to the same bytes"; the suite 37 tests OK, 1 skipped), one line changed, and left the other sidecar derivations alone. Nothing was skipped with `--no-landing-suites`.
