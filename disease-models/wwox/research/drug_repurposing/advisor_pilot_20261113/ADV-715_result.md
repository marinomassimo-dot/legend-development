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
A reading note directly under the Title ("read the Evidence boundary field of this record (notes B1 to B6, added 2026-11-20) before citing the Title, the Summary or the Clinical meaning"). **A bracketed pointer inside the Summary was applied and reversed before landing (section 5).** Title, Summary and Clinical meaning keep their assertions. **Left unmarked: the Summary and the Clinical-meaning item have no marker of their own** (the reading note names them in its text); and the **26 follower lines in other files carry no pointer**: they follow the Title as it stands, and are warned only by a reader who goes to the record.

## 3 · Checks
Drift FRESH (development/main equals HEAD); snapshot `backup/20261219_1630`; the gate's person, allele and concentration word tests on the added text: none; LINT WARN as before; growth anchors PASS; receipts chain OK. Derived: pathograph inventory and export regenerated (only a source digest changed; `--verify` CURRENT); no card, map or ranking moved, so no view trio. The wording of the three notes is the verifier's replacements by passage and was **not separately re-checked**; the pointer has no empirical content.

## 4 · What stays
The two Part 2 candidates stay PROPOSED and unmodified. ADV238 stays closed.

## 5 · The Summary pointer was reversed: the sidecar is sealed, and ADV's premise was right
The first push was **refused by the landing suites**: `test_derive_dismech_sidecar.py` (`test_committed_sidecar_reproduces_byte_for_byte`) turned red because the bracketed pointer at the start of the CLAIM 035 Summary changed one `raw_registry_span` of `dismech_sidecar_016_024_035.jsonl` (one record of 53). **I read that as a stale derived file and regenerated it with its own tool (`--verify-bytes` identical). That was my error:** a second suite, `test_dismech_independent_protocol.py`, then refused the second push (`output: sha256 mismatch`; the baseline is sealed and a re-seal is refused against the pinned Git tree by design). The two suites cannot both pass once the Summary differs from what the sealed baseline quotes. So **ADV's and HE's instruction not to regenerate the phase-2 sidecars was right, and the reason is not only that they are non-canonical: this one is sealed.** My note of the first revision ("that premise is true of the derivations and not of this file") was wrong and is withdrawn.

What I did: restored the sidecar to the committed bytes; reversed the Summary pointer (`replace-within`, same tool); re-derived the pathograph files (`--verify` CURRENT); both suites OK locally (37 tests, 1 skipped; and the protocol suite). **I did not re-seal the baseline and did not skip the landing suites.** The reading note under the Title stays (it is outside the sealed span) and names the Summary and the Clinical meaning in its text.

**Consequence for ADV:** a pointer inside the CLAIM 035 Summary needs a deliberate re-seal of the Phase-2 baseline. That is not mine to do and I propose nothing beyond naming it; the Title-side reading note is what can be done without it. Whether a re-seal is worth it for one bracketed pointer is ADV's call.
