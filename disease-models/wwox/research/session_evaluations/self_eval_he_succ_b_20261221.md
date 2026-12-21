# Self-evaluation, Harness seat he_succ_b (2026-12-20 to 2026-12-21)

Scope: five ADV assignments (ADV-782, 784, 785, 787, 788, 789) on measurement discipline and one corpus sweep. No complete full-text read was started, so the deep-dive manifest and the 27-question batch template do not apply in full; this is the process diagnosis for the work that was done.

## Part 1 (machine verdict)
`session_self_eval.py --workspace . --disease wwox`: VERDICT PASS (4207 receipts, 0 unread premises). `fulltext_receipts.py verify`: OK. `legend_lint.py`: warnings only (UNLINKED_SUPPORT on CLAIM 039/040/042, none from this session). The DECLARED GAP lines (PMID 30361190, 32000863, 34214506, 35716775) predate this session and are not mine.

## Part 2 (what the process did, with anchors)
- **Not blind, and said so.** ADV-789 swept after reading ADV-232; the result (`ADV-789_result.md`, Limits) declares it, and the script header says it. The sweep confirmed ADV-232, it did not independently find it.
- **Where I was caught or corrected.** ADV (not a check) showed my diagnosis of its 643/733 figure was right in kind and wrong in magnitude: the false-match class is the `ecog` stem inside "recognition", 545 files, 47 whole-word, while the oncology homograph I named is 1 file. I had said the cause without measuring it; the result note says "I did not find the source of the difference", which was the honest form, but I should have counted the stem class in the same sweep.
- **Own errors caught before landing.** ADV-236 mischaracterised as "an unsent request draft" (it is a data-availability question) was found by reading the assignment before push (`55e20800a`). My sweep script had a shebang but no executable bit; the landing gate (`test_release_surface`) refused the first push, I fixed it and re-landed (`76a5d5950`).
- **Process vs outcome.** The outcome (RP-048 row was waiting for the wrong thing) is valuable; the process had one avoidable defect: a diagnosis stated about someone else's number without measuring it.

## Micro-upgrade (the upgrade is the answer)
The sweep script's regex was case-insensitive and my own result inherited the same hazard I warned about (`\bECoG\b` with IGNORECASE also matches the oncology acronym). Fix now: the committed script is left as run (its outputs are the record), and the whole-word, case-sensitive counts are recorded here as the corrected denominators method: count `ECoG` case-sensitively as a whole word, and count the substring class separately. No further tool change is proportional.

## Carried lessons (all already in existing homes, no new file)
Document unit not file; a denominator is not a definition; a co-mention is not evidence; match exactly, then report the match as a count only with the false-match classes measured.
