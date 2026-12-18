# ADV-638 — the landing's REVIEW-on-added-lines report tells a digest-only re-raise from a new finding

**Actor:** HE (`plan`) · **Date:** 2026-12-18 · **Model:** claude-sonnet-5-5, default effort · **Public, disease-level, de-identified; no REVIEW text is quoted here.**

## What was measured first
IT (ADV-637) found that 26 of the 27 REVIEW lines on a landing were chaff: the gate flags the whole line of a generated page, so one changed input hash re-raised every code on it. Gate run on the current tree: 295 REVIEW lines, 93 on `view/` pages. The messages do not quote the matched span (only a few detectors do), so "did the finding's own text change" cannot be read from the gate output.

## Choice
Smallest reversible change, in `framework/scripts/safe_push.py` only (`review_on_added`, new `hash_only_change`, `review_tail`); the gate, what it blocks and its output are untouched.
- The diff is now read with its content. A hunk that removes and adds the same number of lines pairs them by position. A named line whose replaced counterpart differs **only in hexadecimal digests of 16 or more digits** (input hash, SHA-256, commit id; not part of a longer word) is *re-raised*: a digest is not a word, a figure or a name, so no detector's own text can differ between the two lines.
- Nothing else is moved: a line changed in any word or figure beside the digest, a line with no paired removal (new, or a hunk of unequal sizes), a short token, a finding about a whole file stay in the first list, as before.
- The report prints both numbers on its first line, and the second list under its own heading, once per code and file:
  `REVIEW ON ADDED LINES: <n> (of <total> REVIEW lines on the tree; <m> more re-raised by a digest-only change of the same line, listed below)` then, when `m` is not zero, `REVIEW RE-RAISED BY A DIGEST-ONLY CHANGE OF THE SAME LINE: <m> (...)` and its entries. With `m = 0` the output is byte-for-byte what it was.
- The PUBLISHED line carries `review_on_added=<n>` as before and, when there are any, `review_reraised=<m>`.

## Evidence
- Four tests in `SafePushReviewReraisedByDigest` (`framework/scripts/test_safe_push.py`): digest-only counted apart and listed; word, figure, no-digest, short token and unpaired hunk never moved; both lists with a new line; the digest rule exact. Run against the previous `safe_push.py`: 2 failures and 1 error (the 4th passes by design: it tests that nothing is moved). The whole `test_safe_push.py` suite: 83 tests OK.
- Real diffs against today's gate output: the view regeneration `2685a1ae1` (hash-only change of line 542): 0 on added lines, 26 re-raised, listed; `518df0048` (the batch with the five held candidates): 1 on added lines, 26 re-raised, listed.

## Limits
- It removes the chaff of one kind only, a digest-only change. IT's other landing also changed an assertion note and a receipts count on the same lines; those stay in the first list on purpose (a changed word or figure may change a finding).
- It does not tell which of the codes on a changed line is about the changed text: that needs the matched span from the gate, a gate change, which is not made here.
- Line numbers are the gate's; the pairing is by position inside a hunk and holds only for equal-size hunks.
