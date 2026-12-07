# English translation of the Italian lines of the state files: chunk format and commands (IT, 2026-12-06)

Operator order of 2026-12-06: the whole repository is in English. The four scientific current files (and the discovery ledger, the therapeutic ledger and the full-text queue) change only through `BATCH_COMMIT`, which the Orchestrator (IT) runs. A translating window only produces translated, validated chunks. It never edits a registry, never runs `record_scoped_edit.py apply`, never commits. Hypothesis level; nothing here is medical advice.

## Roles

| Who | Does | Never does |
|---|---|---|
| Translating window or delegate (sonnet, effort medium) | writes `<prefix>NN.new.json` from `<prefix>NN.old.json` and runs `it_validate.py` until `rejected 0` | edits a registry, runs `record_scoped_edit.py`, touches a chunk it was not assigned, edits the tools |
| IT (Orchestrator) | extracts the chunks, dry-runs and applies the ops, runs the blind sample, the batch bookkeeping and the checks | translates in bulk itself |

Run every command from the worktree root: `/home/desktop/legend-development/.claude/worktrees/it47-g01-it52q01-20261206` (tools are read by absolute path; do not copy or modify them).

## 1. Extract (IT only)

```
python3 <tools>/it_extract.py <registry file relative to the root> <outdir> --prefix <p> [--max-words 4200]
```

It finds the Italian lines (at least two strong Italian function words, or a line the external audit `/tmp/legend-english-content-audit-final-20261206.jsonl` flagged and that holds one), maps each to the `record_scoped_edit.py` address of its innermost block (`id` for a record, `heading` for a section, `preamble`), and writes `<outdir>/<prefix>NN.old.json`. It prints lines flagged, audit rows, overlap, words and chunks. Extra lines flagged beyond the audit are normal; an already-English line comes back unchanged and is a no-op.

## 2. Chunk input: `<prefix>NN.old.json`

A JSON list; each item is one whole line of the registry:

```
{"idx": "c01-007", "line": 123, "addr": {"id": "CLAIM 032"}, "old": "<the line, verbatim>", "words": 87}
```

`idx` is the key you must return. `line` is a label only (it moves when the file changes). `addr` is what the edit tool will use; do not change it. The input is the complete original line; translate from it, not from a summary.

## 3. Chunk output: `<prefix>NN.new.json`

A JSON list, one entry per input item, same `idx`, same order, no extra ids:

```
[{"idx": "c01-007", "new": "<the translated line, one line, no newline>"}, ...]
```

A line already in English is returned unchanged.

## 4. Translation rules (what the validator enforces)

1. Translate only Italian; English text already on the line stays byte-identical (mixed lines too).
2. Same meaning: no summary, no expansion, no added or removed caution; keep hedges, negation scope, quantifiers, comparisons.
3. Byte-identical: IDs and numbers (CLAIM, PAPER, PMID, DOI, DL, n =, p values, percentages, years), URLs, wikilinks (double-bracket links), backticked spans, paths, gene, drug and author names, emoji and symbols, markdown structure (`**`, `|`, parentheses, the leading `**Field:**` key), guillemets around a quoted source sentence. Only a decimal comma may become a point.
4. Controlled ALL-CAPS labels stay as written (DATO, INFERENZA, IPOTESI, PREMESSA, DO_NOT_INFER, REVIVAL_TRIGGER, NOBODY_LOOKED and any token with an underscore or four or more capitals). `legend_lint.py` and other tools parse them.
5. One line in, one line out.
6. Terminology follows the already-English parts of the repository (grep before choosing); one rendering per term.
7. You change language, not science: do not read sources to improve a sentence.

## 5. Validate

```
python3 <tools>/it_validate.py <prefix>NN.old.json <prefix>NN.new.json <prefix>NN.ops.json --report <prefix>NN.report.txt
```

Exit 0 and `rejected 0` means every changed line kept its protected tokens, its key, a sane length and has at most one Italian function word left. A REJECT line names the item and the cause (`TOKENS lost ... added ...`, `KEY`, `RESIDUAL_ITALIAN`, `LENGTH_RATIO`, `NEWLINE_IN_LINE`, `MISSING`, `EXTRA`). Fix the translation and re-run. Never weaken a check. If a rejection is a false alarm, return that line unchanged and list it in the report with the reason; IT decides. The validator writes `.ops.json` (record-scoped `replace-within` ops) only for the lines that passed; IT dry-runs it.

## 6. Hand-back (last message of the window)

Per chunk: items, passed, unchanged, rejected-and-left, the idx of lines translated with doubt, the terminology table used (Italian term, English rendering, count), and the exact last line of the validator. No translated text in the message (it is in the files).

## 7. What IT does after (for your information)

Dry-run `record_scoped_edit.py apply --file <registry> --ops <ops>`; a blind sample (a reader that sees only the English lines and the cited records flags statements the sources do not support; IT then reads each flag against the Italian to separate translation drift from an old issue); apply in a BATCH_COMMIT with candidate file, `state_history.md` and `state_manifest_current.md` lines, `test_batch_queue.py`, `growth_anchors.py check`, `legend_lint.py`, `fulltext_receipts.py verify`. No `--pages-out` package unless needed; one heavy build or suite at a time.
