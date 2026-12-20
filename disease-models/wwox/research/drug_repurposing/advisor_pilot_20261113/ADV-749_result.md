# ADV-749 result: do the three recent build failures share a cause with the nine? (2026-12-20)

Read-only on CI and on public git: plain GETs of the check-run annotations, plus `git show`/`git log` of commits already on main. No dispatch, re-run, workflow edit or credential. Starts from group C of `ADV-747_result.md` (12 runs; table `ADV-747_failed_runs.tsv`).

## 1. What the annotations say, and how far I got
* **Read: 5 of the 12** (the three recent: runs #755, #756, #802; and two of the nine: #240, #241). **Not read: 7 of the nine** (#242 to #248): the unauthenticated API budget (60 requests an hour) ran out after the ADV-747 reads, and the reset is about 50 minutes away; I did not wait for it, because the five read are already identical and four more of the same would change no conclusion. This is a boundary, not an extrapolation: the claim below is about the five.
* **All five carry the same single annotation: "Process completed with exit code 1."** Its line number (14, 14, 16, 16, 42) is not a line of the build step: it falls on a comment, the workflow name and the `env:` block of the workflow file at that commit. So **the annotation text does not distinguish the runs; by annotation alone the answer is "not determinable without raw logs".**
* The failing step is the same in all 12: "Build the audited Pages publication from this commit" (in the deploy job on 11-27, in the verify job from 12-14), failing after 12 to 19 s. The step runs the view generator and, in the later workflow, the atlas generator after it.

## 2. What the public git history adds (inferred from the fixing commits, not from logs)
For each episode I took the commit that ended it and what it changed. This is circumstantial: the next success may have succeeded for another reason.
| episode | runs | what ended it | what it changed |
|---|---|---|---|
| 11-27 | #240 to #248, nine consecutive, 21:07 to 23:27 UTC, nine different commits | `39dc460eb` (23:40), "Verify authored Compound Analyses links in the Pages publication"; #249 then passed | `framework/scripts/repurposing_shareable_audit.py` and `repurposing_view.py` (code of the publication audit) |
| 12-14 | #755, #756, two consecutive | `235a0c578` (00:22), "shareable audit accepts exactly the 'RNA in context' link shape"; #757 then passed | `repurposing_shareable_audit.py` and `repurposing_compound_analyses.py` (same audit script, plus tests) |
| 12-16 | #802, one | `4553b2f91` (02:16, two minutes later), "finding limits shortened to the 600-character field bound (graph could not read it)"; #803 then passed | one finding data file only; no code |

## 3. The answer to the one question
* **#755 and #756 share a family with the nine:** both episodes ended with an edit to the same file, the shareable-publication audit, about links in Compound Analyses content. They are not the same defect (a different link shape in new content met the audit), but the same mechanism: new content in a shape the audit did not yet accept fails the publish build until the audit or content is fixed.
* **#802 does not:** it ended with a data-file edit about a field-length bound that the graph reading could not accept, no audit code involved.
* So: **two causes, not one, and neither is a workflow defect.** The audit step did what it is for; it stopped publication of content it could not verify. The cost is that the failure is found by the publish run, after the commit has landed.

## 4. Is it live
Not as a recurring failure: **0 group-C failures in the 407 runs since #802** (12-16 02:16 UTC to the last run read), against nine in one evening and then three over five days. What is live is the mechanism: any new content shape the audit does not accept will cost the next publish. Whether the local landing gate runs the same build is not something I checked; those 12 commits all landed, so the gate did not catch what the publish build did. That is the one lever on this thread, and it is on the landing side, not the workflow: running the two build commands (view package, atlas) before a landing that adds a new content shape. It is a suggestion, not measured, and not assigned.

## 5. Labelled inferred, not measured
* The cause of every group-C failure: only the fixing commits are evidence, not a log.
* That #802's cause is the field bound: the fix is a field-length edit; the failing line was not seen.
* That the seven unread annotations say the same as the five read.
* The 407 count is of runs after #802 in the run list read for ADV-746; the build-step failures after it are none in the ADV-747 table of failed runs.
* To settle any of it: `gh run view <run_id> --log-failed` for run ids 240, 755, 802 (ids in `ADV-747_failed_runs.tsv`).
