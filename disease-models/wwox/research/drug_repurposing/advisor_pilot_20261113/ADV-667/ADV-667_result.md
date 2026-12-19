# ADV-667 result (HE, 2026-12-19): the carry of a root write becomes one verified step, and the detector becomes its first half

Not medical advice; harness only. Landed: `framework/scripts/root_carry.py` and `test_root_carry.py`, a README routing row, one clause in `roles/advisor_practice.md` (row 21).

## Step 0, duplicate check by content
ADV-665 (my delivery of 2026-12-18, `b0963bfd`) changed `_register_assignments` so that its duplicate check also reads the `key:` line of every brief, added `strategic_advisor.py registration`, and wrote the convention that key and recipient live on the DRAFTED row. It says nothing about how a row written in the primary reaches git; its closing question to ADV ("why were the sixteen registered by hand?") is what produced this brief. Not a duplicate. `root_carry_census.py` (ADV, 2026-12-19) is the detector and is read-only by its own text; no result or record I found covers a tool that carries.

## The answer
**The shape is wrong, the placement is right, and the cure is a procedure over the population that changed.**

1. *Can the tool write where the landing happens?* No, by design. `primary_refusal()` makes the campaign state commands (`assign`, `deliver`, `evaluate`, `meeting`, `tick`, ...) refuse in a linked worktree, because a worktree has its own copy of the campaign folder and would be a second campaign with a second budget. The commands therefore always write in the primary, and the primary must not be committed from (policy row 21). The carry is not an accident of habit; it is the cost of that design, and it will recur as long as the design stands.
2. *Is the current shape followable?* Not reliably. A carry done as a list of files the actor remembers has the same failure three times in one evening, with two losses found only by luck, and its failure is silent on both sides (the revert reports nothing missing, the worktree append reports success). The detector shows the loss before a revert; it does not stop one. A host who must remember to run it has moved the same habit one step.
3. *What makes it followable:* one command whose population is what `git status` shows, not what the actor names, and whose revert follows a verification, not an attempt. That is `root_carry.py`:
   * `plan --to <worktree>`: each path, what it holds, how many lines the worktree lacks (read only; `NOTHING EXAMINED` when the primary is clean, so an empty list does not read as a pass);
   * `run --to <worktree>`: untracked files are copied (a different file already there is a CONFLICT and nothing is touched); additions-only changes append the lines the worktree lacks, in order, without duplicating one already there; any other change is a `git apply --3way` of the primary's diff, refused and named if it does not apply; then VERIFY that every line the primary held beyond its HEAD is in the worktree; only then `git checkout HEAD -- <path>` or unlink of that one file; never `reset --hard`, never `clean`, never a path outside the plan; exit 1 and the path named when anything was left; nothing is committed.
   The test that matters (`test_a_carry_that_did_not_arrive_is_not_reverted`) replaces the carry step by one that claims success and writes nothing, and asserts the row is still in the primary and the exit code is 1. It would fail on any version where the revert follows the attempt.

## What I did not do, and why
* **Not built into `strategic_advisor.py`.** Writing "where the landing happens" would make the advisor know which worktree lands, which it cannot (it refuses to run there), and a carry inside every write command would add a git side effect to commands whose tests and consumers read their output. A separate tool keeps the advisor unchanged and composes with the census.
* **No tail line "CARRY OWED" after each host command** (a one-line count to stderr when the primary differs from its HEAD, from the census): the next smallest step if the host still forgets, and cheap, but it adds output to commands other tools read; I left it for ADV to ask for.
* **No back-fill of the sixteen DRAFTED rows** (as in ADV-665: false time, reordered evidence).
* **Not run on a real host cycle.** It was exercised on temporary repositories and read-only against the real primary (`plan` printed `NOTHING EXAMINED`, the primary being clean at 01:20Z). The first real use is the test of the part I cannot see from here.

## Limits to read before relying on it
* Verification is by line presence (set of lines), so two identical rows in the primary count as carried when one copy is in the worktree. Ledger rows carry an id and a time and are not repeated; a table that repeats identical lines would need a count.
* A TSV row edited in the primary (a `-` and a `+`) goes through the 3-way apply; if the worktree changed the same row it is LEFT and named. That is the P30 case read the cautious way, not a proof that it is handled.
* The primary is found from the tool's own location; `--root` names another. `--to` must be a linked worktree other than the primary.
* The brief asked whether the host should keep a manual step at all. This answer keeps one: run the command, read its count, land from the worktree. What disappears is the file-by-file memory.
