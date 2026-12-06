# ADV-577 result — English translation, slice B (SCI window, 2026-12-06)

Non-canonical working note. Nothing here is medical advice. No scientific delta, no mandate bound.

## What was done

Three Italian prose files were translated in place into English, sentence for sentence, under the adv131 protocol (meaning unchanged; identifiers, SHAs, PMIDs, DOIs, URLs, paths, checksums and numbers byte-identical; no summarising, no improving). The Italian originals stay in git history.

| File | Italian original at | Paragraphs | Mechanical parity (numbers, URLs, SHAs, headings, table rows, bullets, fences, paragraphs) |
|---|---|---|---|
| `radar_inputs_he52_20261114/operator_scout_report_20261115.md` | `d69042b2d` | 54 | exact (60 numbers) |
| `scout_log_r20_20261020.md` | `612983bb3` | 100 | exact (1165 numbers, 49 URLs, 59 SHAs) |
| `roadmap_v4_r14_20261020.md` | `612983bb3` | 240 | exact (845 numbers, 55 URLs); 3 backticked field names of the P4 sheet were translated, all other code spans identical |

Each file's provenance header now carries a dated translation note (sha256 of the Italian original, the commit, the number-separator convention and the list of state codes kept as written). The headers' sentences "was not translated" and "the body is Italian" were rewritten to match.

## Judgement calls (for ADV to confirm or reverse)

1. Numbers keep the Italian separators (comma decimal, point thousands) because the assignment says numbers are byte-identical; the header note says so.
2. State codes that other files cite (`ADOTTATO NEL_PIANO`, `DA_APPROFONDIRE`, `APPROFONDITO`, `SCARTATO_CON_MOTIVO`, `IMPLEMENTAZIONE_VERIFICATA`, `RECUPERO_PROFONDO`, `BENEFICIO_PRECOCE`, `NON_TROVATO_NELLA_RICERCA`, `MAI_TENTATO`, `EVENTO_COMPASSIONALE_RIPORTATO`, `PROPOSTO`) are kept and glossed in the header.
3. The fenced `text` block of the roadmap's server mandate is Italian prose, not code: it was translated inside its fence (fence markers and identifiers unchanged). The protocol says code blocks stay byte-identical; revert that block from `612983bb3` if you read the rule literally.

## Blind back-check

One delegate (sonnet, medium, source-first, English paragraphs only, one at a time) back-translated and listed the facts of 46 paragraphs: 8 of 54 (14.8%) of the operator report, 10 of 100 (10.0%) of the scout log, 28 of 240 (11.7%) of the roadmap, every 7th paragraph from the 4th, skipping paragraphs shorter than 70 characters. Compared afterwards with the Italian: every number in the Italian paragraphs was recovered by the reader; no number, name, negation or limit differed. The reader's UNCLEAR notes (35 blocks) are ambiguities that already exist in the terse Italian source (undefined "radar", "lead", "HF", unnamed subjects); three were checked against the Italian: "ratifies the novelties or does not resolve a controversy" (RDM-122) and "requires at least 50 results" (RDM-136) are literal renderings of `ratifica le novità o non risolve` and `richiede almeno 50 risultati`; the colon at the end of RDM-073 is a sample cut (the list is the next paragraph). No repair was needed. The reader's output holds Italian back-translations and is therefore kept outside the repository.

## Checks run

`legend_lint.py .` verdict WARN (pre-existing warnings, no block); `test_section_references.py` OK; `test_tool_routing.py` OK. No receipts or cards were added, so `repurposing_view.py check` was not needed.

## Follow-up that this slice did not touch (owned by other files)

These lines now describe the translated files wrongly ("Italian body, quoted verbatim", "do not edit the first two"):
- `disease-models/wwox/research/drug_repurposing/README.md` lines 18–19;
- `disease-models/wwox/research/drug_repurposing/harness_mandate_20261022.md` lines 44–45;
- `disease-models/wwox/research/drug_repurposing/roadmap_current.md` line 216 ("stays verbatim");

## Inventory

`ENGLISH_INVENTORY_ADV_20261206.tsv` (outside git): the three rows carry owner `SCI-ADV577` and state `LANDED <sha>` after the push.
