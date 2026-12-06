# ADV-579 slice D — English translation of unclaimed prose files (SCI window, 2026-12-06)

Not medical advice. Translation only: no scientific content decision, no value recomputed.

## Outcome

| Files | State |
|---|---|
| `fulltext_dossiers/PMID29724996.md`, `fulltext_dossiers/PMID30470736.md` | translated |
| `orchestration_reviews/2026-09-09_`: `registry_count_explained`, `migration_record`, `handover`, `transfer_inventory`, `reconciliation_54`, `residual_cases` | translated |
| `analysis/md_q230p_protocol.md` | translated |
| `ganaxolone_20261123/prediction.md` | translated, dated header line naming the translation and the commit (`5a60aece9`) where the Italian original stays |
| `view/peri_intubation_public_evidence_20261126.md` | **OPEN, not translated**: lines 14, 19 and 25 carry drug infusion-duration and half-life figures; the no-dose / no-exposure-figure rule forbids copying them into new text. Needs a decision from ADV (translate with those figures, or translate with them withheld) |
| `adv302_consumer_first_sci_20261128/BLIND_PACKET_R4_25703206_ADV302_SCI_20261128.md`, `CONSUMER_TEXT_STEP2_R4.md` | **OPEN, SKIPPED**: a safeguard stopped my turn while I was translating these two (the content withheld; the files were not modified). Recorded, not retried and not worked around. A different actor may translate them |

The inventory TSV (outside git) carries owner `SCI-ADV579` and the state for all thirteen rows.

## Method and checks

- Rules of the adv131 protocol: identifiers, PMIDs, hashes, numbers, paths, heading anchors, code blocks and quoted source text byte-identical; sentence for sentence; no summary, no improvement.
- Mechanical fidelity check against the Italian original at `HEAD` (script outside git): per file the multiset of digit-bearing tokens, of backtick spans and of link targets, the fenced code blocks (byte-identical) and the heading and line counts. Every difference was a punctuation or hyphenation artefact of tokenisation, or the deliberate translation of a placeholder (`git@host:percorso` to `git@host:path`) and the added header line; one decimal conversion I had made by mistake in two files was reverted.
- Blind back-check: 24 of 117 prose paragraphs (21 percent, every fifth long paragraph per file) given in English only to one delegate (legend-delegate, sonnet, medium, SOURCE_FIRST; about 32k tokens, 31 s, read back from its transcript). It listed the atomic statements of each paragraph; I compared them with the Italian afterwards. Result: 24 FAITHFUL, 0 MINOR, 0 CHANGED. The doubts it raised ("these two" without antecedent, first-person "I", "it was not a wrong assessment", decimal commas) are all present in the Italian original.
- Checks run: `fulltext_receipts.py verify` OK (4197 receipts); `test_section_references.py` 13 OK; `test_deepdive_method_contract.py` OK; `test_structured_data_integrity.py` 5 OK; `governance_fingerprint.py compose --all` composes; `legend_lint.py` VERDICT WARN (the standing UNLINKED_SUPPORT warnings, none from these files).
- `repurposing_view.py check` not run: no receipt, card or view source was added or changed.

## Decisions left to ADV (not taken here)

1. **Decimal commas and thousands dots** (for example `3,5×`, `0,04928`, `107.951.245`) stay as in the Italian, because the order says numbers byte-identical. An English reader can misread `10,706 Å`. Whether to convert them is a convention decision.
2. **Italian repository vocabulary kept as a label**: tags such as `DATO`, `INFERENZA`, `IPOTESI`, `ESPANSIONE`, the heading anchors of wikilinks that point into Italian-keyed ledger headings, and code blocks (including Italian comments inside shell and Python blocks and the Italian strings the code prints), all byte-identical by the protocol. They are translated only when their owners are.
3. `2026-09-09_reconciliation_54.md` says that re-running `data/2026-09-09_reconcile54.py` regenerates its table. The table cells (`si`, `no - in coda a BATCH_COMMIT`, `nessun candidato`, `31 esclusi`) are now English in the file while the generator still emits Italian; the generator and `data/2026-09-09_reconcile54.json` are DATA_OR_I18N and not touched. A re-run would restore the Italian cells.
4. The two other `2026-09-09_*` orchestration reviews (`actor_retrospective`, 1066 lines; `audit_31_excluded`, 420 lines) are not in the inventory TSV and not in this slice; a function-word count (16 and 12 matching lines) shows them already English, so nothing is owed there.
