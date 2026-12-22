# CC-20261222-IT-P282A-QUEUE-REPAIRS-01 — the P282A control attribution, a DATO corollary against its own correction, four stale queue headings, and two claim tags

**Class:** MINOR, text-only. No value, count, locator, relation or evidence depth changes. Every superseded sentence is kept verbatim and a dated pointer is added after it, the shape of `CC-20260921-SUPERSEDED-TEXT-POINTERS-01`.

**Origin.** ADV-820 (the repairs the Science seat established in ADV-816 and left unrun), ADV-819 (FT-067 and FT-072; FT-108 added by the Orchestrator because its status lines were one read away), and ADV-821 (two NARROW rows of the absence audit, Science). Each premise below was re-read against the repository by the Orchestrator before the edit; what could not be re-read on this machine is said in the entry that carries it.

## Edits

1. `full_text_queue_current.md`, **FT-151**: a pointer after the paragraph that credits PMID 30013442 (Su 2018) for the «18 homozygotes» and the odds ratio. The 18 are Cheng 2016, PMID 27655721 (GG 10) plus Lee 2017, PMID 28426730 (GG 8); the OR 1.36 (0.90–2.04) is Yang 2018, PMID 29662317. None of the three is in the entry's list. Lee (CC 594, CG 106, GG 8) and Yang (GG vs CC OR=1.36, 0.90-2.04, P=0.392) were read in the held copies in the root checkout's `files/fulltext/` by the Science seat (ADV-816) and again by the Orchestrator; Cheng and Su are not held. **GG 10 of Cheng 2016 stays unchecked.**
2. `discovery_ledger_current.md`, **DL-MECH-047**: a pointer after the «Uncomfortable corollary (DATO)». Its «same SDR domain» and «function completely lost» contradict the entry's own Correction 2026-10-03 above it. The corollary is kept verbatim; the pointer says what the `DATO` tag still covers (the overexpression assay) and what it does not. **The SDR boundary is not resolved:** the held Zhang text has no «SDR» string and the held figure files are numbered differently from «Figure 1D».
3. `full_text_queue_current.md`, **FT-067**: heading «NOT READ» over three complete reads (`FTR-20260811-26675548-01`, `FTR-20260814-26675548-01`, `-02`) and the entry's own «READ AND CLOSED 2026-08-14».
4. `full_text_queue_current.md`, **FT-072**: status «open» and «retrieve the supplement» after `FTR-20260909-20530675-03` (supplement read, figures read); and the journal and DOI (*Oncogene*, `10.1038/onc.2010.222`) corrected to *Cancer Research* 2010;70(13):5577-86, DOI 10.1158/0008-5472.CAN-09-4602 as the paper registry has it. The two hops (references 7 and 8) stay open.
5. `full_text_queue_current.md`, **FT-108**: heading «never read» over `FTR-20260921-19484134-01` and the complete read `FTR-20261019-19484134-01`; the entry's own «DISCHARGED 2026-09-21» and «Follow-up 2026-10-20» were already right.
6. `claim_registry_current.md`, **CLAIM 036** (two `replace-within`): «nobody has used [the conditional allele] in this direction» is narrowed — neuron- and glia-restricted deletions (Syn1-Cre, Nestin-Cre, GFAP-Cre, Olig2-Cre) exist in PMID 33914858 (Repudi 2021, *Brain*; confirmed in its held manifest); no blood glucose or chemistry is reported in the held text (searched by the Science seat; the text is absent on this machine). The quoted earlier boundary is not edited; a dated sentence follows it.
7. `claim_registry_current.md`, **CLAIM 032** (one `replace-within`): the Summary tag «cognition … not systematically assessed (`NOBODY_LOOKED`)» now follows the 2026-10-03 line of the same claim: cognition has one unblinded n = 5 endpoint (PAPER 138); EEG and network excitability stay `NOBODY_LOOKED`. The evidence is unchanged.

## A reading pitfall this batch met

The Orchestrator first wrote that Lee and Yang were absent on this machine, from `evidence_presence.py` run inside a worktree. A worktree carries no `files/`, so every artefact reads absent there, and the Yang verdict «NO ARTEFACT DECLARED — no manifest matches» says that no manifest names it, not that no bytes exist. ADV caught it before the edit landed; the bytes were opened in the root checkout. A path-artefact claim needs a filename search of the root `files/` as well.

## Not done, on purpose

- No tag or status in any other file is changed. The phrase «stable but inert» is also used elsewhere (other entries of the discovery ledger, `therapeutic_hypotheses_ledger_current.md`, `working_model_current.md`); the DL-MECH-047 pointer says so and does not edit them. That is an owed item, not a repair of this batch.
- The receipt ledger is not touched. The manifest of PMID 20530675 names the superseded receipt `FTR-20260909-20530675-01` as its receipt and the paper registry names it too; how the provenance check treats that is not examined here.
- The unverified candidates FT-068, FT-122, FT-175 and FT-176 of ADV-819 were not opened.

---

## BATCH DISPOSITION — `BATCH_20261222_004` (2026-12-22, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only

**Status:** PROPAGATED. Two record-scoped edits on `claim_registry_current.md` (three `replace-within` ops, `batch_commit.py propagate --apply`); dated pointers appended in `discovery_ledger_current.md` (one) and `full_text_queue_current.md` (four). Nothing above any pointer is edited.
