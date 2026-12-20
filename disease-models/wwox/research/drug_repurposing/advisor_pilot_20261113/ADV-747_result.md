# ADV-747 result: what the 80 failed publishes were (2026-12-20)

Read-only on CI: plain unauthenticated GETs of the public run list and the per-run job and check-run endpoints; no dispatch, cancel, re-run or workflow edit. The rates are ADV-746's and are not re-measured. The one change to them is in section 5.

## 1. What I read, and what I could not
* **All 80 failed runs, none sampled:** for each, the jobs endpoint gave every job and step with its conclusion and timestamps. For the **56 runs whose failing step is `deploy-pages`** I also read the check-run annotations of the failing job (the action's own error text). For the other 24 the failing **step name** is the evidence; no message text was read.
* **Raw log text was not read.** The job-log endpoint answers 403 Forbidden without credentials, also for a public repository, and I used no stored credential. So "which assertion inside smoke step 3 failed" and "why a build step failed" are not answered by anything I read; each is marked inferred below.
* **Retention:** the 80 runs span 2026-11-02 to 2026-12-19 (48 days), inside GitHub's default 90-day log retention, and the jobs endpoint returned job data for all 80, so none is beyond retention. The repository's own retention setting was not read.
* **Duplicate check:** `HE_CI_RED_READ_20261128.md` (9 failed at the build step, 9 at deploy-pages in its window) and `CHECKPOINT_HE_20261125_K.md` (an operator-owned two-job split proposal; Pages runs #91, #92, #95, #99, #106 failed) are earlier partial reads of the same family. I reused their dates, not their conclusions.

## 2. Grouped by cause (80 = 56 + 9 + 3 + 11 + 1; full table: `ADV-747_failed_runs.tsv`)
| group | runs | where it failed | what the evidence says |
|---|---|---|---|
| A. Pages artifact not found by the deploy step | **48** | `deploy-pages`, 0-1 s | annotation: no artifact named `github-pages` found for this run; the upload step before it had succeeded |
| B. Deploy-side Pages error | 8 | `deploy-pages` | 7 "Deployment failed, try again later" (6 to 8 s, one 310 s) and 1 "Timeout reached, aborting" (607 s) |
| C. Build step failed before any deployment | 12 | 9 in the deploy job's build step (all on 11-27), 3 in the verify job's build step (12-14 twice, 12-16) | step name only; cause unread |
| D. Smoke step 3 failed after a successful deployment | 11 | smoke, step "live index.html equals the package file, answers 200 and carries the robots meta tag", ended in 0 to 4 s | step name and duration only |
| E. First-ever run: `configure-pages` | 1 | run #1, 11-02 | Pages enablement on the first run; the next run succeeded |

No run is a "cancelled counted as failed": every one of the 80 has a job with a failing step. 

## 3. Defect or noise
* **A is a defect of the workflow's design, not noise, and it is gone.** In the workflow before commit a32caad68 (2026-12-06) the same job built the publication, uploaded it as the Pages artifact and deployed it; that commit moved the upload into the verify job, ahead of the deploy job. By ancestry of each run's commit: 26 of 55 runs from the 11-22 workflow (47%) and 21 of 255 from the 11-26 workflow (8%) failed this way; 1 of 28 in the 12-05 workflow; **0 of 787 runs since a32caad68**. A rate that high, then none after a structural change, does not look like random service noise. The mechanism (the artifact not yet visible to the deploy step in the same job) is inferred from that pattern and the error text; I did not read a log that says so.
* **B is infrastructure noise:** the action's own message tells the caller to try again later; 8 runs over 48 days, 3 of them after the split, and no cluster.
* **C is a real build defect on the day it happened, cause unread.** The nine of 11-27 are one day's build failure (all in the era before the build moved to the verify job); the three in 12-14/16 are in the build step before deployment. The site's content or generator broke the build; a workflow repair would not have helped.
* **D is the open question.** The deployment had already succeeded, so the site was live with that commit (see section 5). Step 3 ran 0 to 4 s, shorter than the 20 s sleep its first loop takes whenever the live `index.html` does not match on the first try, so the failure was not that loop; it was a later line of the same step: most likely the single, unretried fetch of the live `indice.json` and its assertion that the revision equals the run's commit (added on 12-05; the two failures before that date are unexplained). Whether the cause is a stale or unavailable copy at the first read, or a real mismatch, is not decidable without the log. 9 of the 11 fall on 12-13 or later, 4 on 12-19, and the same days had many successful smokes, so it is intermittent, about 1.9% of the runs of that period (9 of about 485 runs from 12-13 on, counted from the daily outcome table of ADV-746).
* **E** is a one-off setup run.

## 4. The 24.0 h episode and the next worst
* **24.0 h (#345 and #346, 12-03/04): group A, the dominant cause.** Both runs failed at `deploy-pages` with the no-artifact error. The length is not the cause's: only two runs existed in 24 h, because a failed publish is never retried and the next one is the next push that matches the workflow's paths. It ended when #347 got through.
* **11.6 h (run #1, 11-02): group E**, separate from the common ones.
* **10.9 h (#106, #107, 11-24/25): group A.** **9.0 h (#337): group A. 8.5 h (#118-#121): group A.** Of the six worst episodes, five are group A.

## 5. A correction to ADV-746 and what it licenses
ADV-746 counted every failure as "commit unpublished". The 11 group-D runs had **already deployed**, so for them the reader had the new site while the run showed red. Counting only the 69 failures that left a commit unpublished: **median 0.92 h, p90 6.95 h, longest 24.0 h (unchanged), 33 over 1 h and 8 over 6 h**. The ADV-746 verdict stands: the cost to readers is failure, not cancellation.
* **Licensed:** the failure cost that the operator's repair could remove is group A, and it is already removed by the 12-06 split (0 of 787 since). A repair argued on "failures" in general would be arguing on a cost that stopped 14 days ago.
* **What still costs a reader:** B and C (about 20 runs in 48 days) and the absence of any retry after a failed deploy, which turns one transient into hours of old text whenever pushes are sparse. A bounded retry of the deploy or a re-run is the lever for B; for C the lever is the build, not the workflow.
* **Not licensed:** that D is harmless noise. A red run on a live site may hide a real assertion about the live revision; that needs the log, which the operator or anyone with `gh run view <run_id> --log` for the run ids in the table can read (see section 6).

## 6. To check this without `gh`
All GETs, public, no credentials. Rate limit is 60 per hour per address; sleep until `x-ratelimit-reset` when it returns 403.
* Run list: `https://api.github.com/repos/marinomassimo-dot/legend-development/actions/workflows/publish-shareable-view.yml/runs?per_page=100&page=N` (13 pages, 1,209 runs).
* Jobs and steps of one run: `.../actions/runs/<run_id>/jobs?per_page=100` (use the `run_id` column of the table). The failing step is the step with `conclusion: failure`.
* Error text of a failing job: `.../check-runs/<job_id>/annotations?per_page=100` (`job_id` from the jobs reply).
* Not available without credentials: `.../actions/jobs/<job_id>/logs` (403). For the log of any run in the table, with `gh`: `gh run view <run_id> --log-failed`.
* The 24 h pair is run numbers 345 and 346; era assignment in the table is by git ancestry of the run's commit to a92058522, 4e002424e, 20cf1607c, a32caad68.

## 7. Labelled inferred, not measured
* The mechanism of group A (artifact not visible to a same-job deploy step); the effect of the 12-06 commit is measured, its cause is not.
* What inside smoke step 3 failed in group D; the cause of group C.
* "0 of 787" is the count of runs since that commit; a rare group-A event could still occur (the 12-05 era had 1 of 28).
* Group B rates after the split are from 3 events.
