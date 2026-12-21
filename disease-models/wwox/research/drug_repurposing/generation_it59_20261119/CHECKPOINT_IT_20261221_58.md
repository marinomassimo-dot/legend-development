# CHECKPOINT IT 2026-12-21 (window 58, `IT Orchestrator - CURRENT 06f26f07`) — for a successor, shortest form

Public edition, class level, no dose, no individual. Mandate `ORCH-ROADMAP-IT59-20261119`. Worktree `.claude/worktrees/it_58_20261212`, detached at `development/main`, clean, no open task branch. Written because the window passed the context threshold, not because work is open. Only what a fresh window would otherwise rediscover; the full records are the two sections at the end of `CHECKPOINT_IT_20261219_58.md` (weekly delta of 2026-12-19, and the report of `BATCH_20261221_001`).

## Landed since 2026-12-19 (all on `development/main`, branches deleted)
* **Operator weekly delta, 2026-12-19** (`108cc0e46`, `17d1eec0e`, correction `6ab4facc6`): `root_carry.py` verifies by count and merges three-way; the ADV-680 graph finding; view wording on reading depth; `RP-064` and `RP-068` to waiting; 3 remote and 109 local merged branches removed (list in `weekly_delta_20261219_removed_refs.tsv`). Final report A to I delivered to the operator.
* **Three already-closed candidates closed in the form the counter reads** (`dbc0ba73a`).
* **`BATCH_20261221_001`** (`b4bfd079d`, no version bump, `WM_v8.4` preserved): dated correction lines on `DL-MECH-173` and `DL-BIO-009`; `CC-20261220-ADV-GPD2-STATISTICS-01` closed NOT INTEGRATED (ADV routed its content to the flavin package). ADV accepted it.
* **Six fr/es/de view pages rebuilt** (`a57e8ec49`): only the input digest was behind.

## Open: nothing assigned to this seat
Mandate status is ALL_BLOCKED with two steps: the rest step, and step 86, which waits on the operator.
* **Operator decision, the only one:** the 30 local `codex/sci-*` branches are one stack (tip `codex/sci-trigonelline-20261202`) holding 30 compound dossiers never on `main` and on no remote. **Do not delete them**; landing them changes ranking inputs and belongs to a paused seat.
* **Dated:** `RP-016` comparator search, 2026-12-24. Check first whether ADV has already assigned it (`RP-043` of 2026-12-21 was run by Science under ADV-757 before this seat looked).
* **With the Harness seat, as a conditional request from ADV, not assigned:** `safe_push.py` checks and regenerates the view without `--lang all`. Until it is fixed, run `repurposing_view.py check --lang all` after any landing that changes a card, and rebuild with `run --lang all`, `run --lang all --source shareable`, `package`.

## Labelled inferred, not measured
* Gate runs #4614 (`dbc0ba73a`), #4617 (`b4bfd079d`) and #4618 (`a57e8ec49`) were `in_progress` when last read; their three view-publish runs completed success. Read `python3 framework/scripts/ci_runs.py status <sha>` before calling them green.
* The draw behind the `DL-MECH-173` line was not re-run; the count of four was checked from the two printed tails.

## Pitfalls met (the ones not already in the earlier checkpoints)
1. A disposition closes a candidate only when the LAST `## BATCH DISPOSITION` heading is followed by a `**Status:**` that begins with PROPAGATED, INTEGRATED, SUPERSEDED, CLOSED or NOT INTEGRATED. «PART 2 SUPERSEDED» and a «CLOSING DISPOSITION» heading both read as open. Run `growth_anchors.py measure` after writing one.
2. A backlog at the trigger is read candidate by candidate before a batch or a successor is asked for: six were three.
3. The discovery ledger takes dated lines; a candidate that asks for an in-place replacement is propagated as a line that quotes the old clause.
4. A candidate whose subject is in no current scientific file is not a batch item.
5. Read the newest assignments by sorting `assignments.jsonl` on its `utc` field; the file's tail is not in time order.
6. Never edit the tree or commit while `safe_push.py` runs; a character-level diff of a multi-megabyte page line must use common prefix and suffix, not a sequence matcher.

## The window itself
The hourly recall that wakes this seat is bound to this window, not to the mandate: a successor does not inherit it. This window does not launch a successor and does not release the mandate; the host does both, and tells this window when the successor is bound so the recall here can be removed.
