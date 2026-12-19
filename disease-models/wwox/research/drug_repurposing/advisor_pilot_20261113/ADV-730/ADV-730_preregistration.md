# ADV-730 pre-registration: the RP-074 replay (HE, 2026-12-19)

Written and committed **before** the 25 lines were reconstructed or read. Already known to me at this point: the results of ADV-712, ADV-713, ADV-717 and ADV-728, and the counts 16 files, 25 lines, 7 quoted.

## Decision rule (ADV-717 and portfolio row RP-074, not changed here)
Replay the 7 quoted-phrase withdrawal lines of cards and needs and count how many had a follower in the publishing chain that someone later found. **Zero or one besides the known case: the check has fired on a single event and stays a habit row.** If it fired on several, the only shape worth considering is every quoted phrase of the withdrawal sentence tested as a substring, publishing-chain files only (needs, cards, join), **advisory only**.

## Definitions fixed now
1. **State measured:** the tree of commit `ba643ad1d` (the ADV-717 landing commit, where the counts were taken).
2. **Population:** tracked files under `cards/` and `needs/`. A withdrawal word is first the stem `withdr`. If that does not give 16 files, 25 lines and 7 quoted, widen in this order until it does: `retract`, `supersede`, "earlier wording" or "earlier reading", then `cards_early/` as a directory. If no reading reproduces the three counts, replay every quoted line of the widest reading and say that the counts did not reproduce.
3. **Quoted phrase:** a span inside single, escaped double or curly quotes within a string value on the same physical line. JSON structural quotes do not count.
4. **Unit of the count:** one correction of one statement, however many lines or files record it. Line counts are reported beside it.
5. **Follower:** a statement in a publishing-chain source (`needs/`, `cards/`, `cards_early/`, `join/`, `view/i18n/`; built pages are counted through their sources) that (a) survived the commit that wrote the withdrawal, (b) still asserts the withdrawn content, and (c) is neither a quotation inside a correction nor a faithful copy of a record that has not withdrawn it. **It counts under the rule when someone found it after that commit and before `14edab038`** (a later edit, result file or commit message). A follower first found by this replay is listed separately; if adding those would change the verdict, that is stated.
6. **How followers are looked for,** per correction: every quoted phrase as a case-insensitive substring at the withdrawal commit; the eight ADV-728 paraphrase classes, with the terms for each correction written down before its search is run; the later history of the chain files; result files and commit messages that name the correction.
7. **ADV-728 (the dose wording):** enters the count only if it is one of the replayed lines. Otherwise it is reported separately, with whether any of its late followers sat in the publishing chain.

## Prediction
Zero or one besides the known case, so the habit row stands.
