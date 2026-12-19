# ADV-746 result: what the publish workflow's cancelled runs cost a reader (2026-12-19)

Read-only on CI: plain GETs of the public run list of `publish-shareable-view.yml`, no dispatch, cancel or re-run, no workflow file touched. `ci_runs.py` was checked first: its `queue` subcommand lists only open runs plus the last 100 runs of every workflow, so on the publish workflow it returned 0 runs and no durations; `status`, `wait` and `times` take one commit. Nothing in it computes this, so the measurement below is a separate paging of the workflow's own run list (13 pages, 1,209 runs, all push events on main, from 2026-11-02 10:02Z to 2026-12-19 22:58Z; that is the whole available history, not a sample).

## Counts
| conclusion | runs | share |
|---|---|---|
| success | 1,089 | 90.1% |
| failure | 80 | 6.6% |
| cancelled | 37 | 3.1% |
| startup_failure | 2 | 0.2% |
| still queued at the read (#1209) | 1 | 0.1% |

**Cancelled: 37 of 1,209 = 3.1%.** They fall on seven days, not only tonight: 11-25 (1), 12-04 (2), 12-05 (11), 12-06 (1), 12-07 (2), 12-13 (5), 12-19 (15). So the premise "no cancellations outside tonight's burst" does not hold; the mechanism has fired on six earlier days, and 12-05 was a burst of the same kind.

## The number that matters, measured two ways
Reader-visible lag is the time from a commit's run starting to the first successful run whose commit contains it (git ancestry, because a success only carries its own ancestors; every one of the 119 non-success commits was carried by a later success, none is still unpublished).
* **Cancelled runs (37):** median 0.52 h, p90 0.95 h, **longest 2.11 h** (#114, 11-25), three over 1 h. The 12-05 burst: up to 1.24 h. Tonight: 0.12 to 0.58 h for the six family-carrying commits (389dd654 0.12, c23a3f5f 0.54, eb2ed645 0.58, c40a7194 0.40, e9fe24e4 0.28, 21b73730 0.24).
* **Failed runs (80) cost far more than cancelled ones:** median 0.74 h, p90 5.74 h, **longest 24.0 h** (#345, 12-03 19:10Z until success #347 at 12-04 19:11Z; 34 of the 80 left a commit unpublished for over 1 h). Failures cluster on 11-24 to 11-28 (45 of 80) and 12-05; I did not read why they failed, so no cause is claimed.
* **Longest interval between two successful publishes: 62.3 h** (#57 11-15 17:17Z to #58 11-18 07:35Z), but run numbers 57 and 58 are consecutive: no run existed between them, so no path-filtered commit landed and nothing was invisible. The longest interval that contained a non-success run is 31.5 h (#344 12-03 11:43Z to #347 12-04 19:11Z), of which 24.0 h is the failure above. 17 of 65 non-success episodes lasted over 1 h, 6 over 6 h.

## Commits inside the long episodes, and the Figure 2 / Figure 3B family
* **24.0 h episode (12-03/04):** 404 commits landed; none touched a `tx007` note, the claim registry, the working model, or either Shah-paper manifest by path.
* **10.9 h episode (11-24/25):** 172 commits; three touched `claim_registry_current.md`/`working_model_current.md` (BATCH_20261124_001, 002, 003); none changed a CLAIM 011 / Figure 3B / survival-plateau line (0 matching changed lines).
* The other long episodes (11.6 h at run #1, 9.0 h, 8.5 h, 8.3 h): path and subject screen found nothing in the family. The 11-24 subject-line hits were false positives (ADV-21x numbers, a dye figure).
* **Tonight's family commits** (ADV-741, 742, 743, 745 and the checkpoints) were each unpublished for at most 0.58 h, by ancestry. Note: by ancestry, success #1206 (0c7b4a59) already contains c40a7194; ADV saw the pointer live only after #1208. Whether #1206's deploy step ran or was overtaken is not observed here.

## Verdict
The mechanism costs something measurable but small: cancelled runs delayed a commit's visibility by a median half hour and at most 2.1 h, on seven days; no commit of the Figure 2 / Figure 3B family sat invisible beyond 0.6 h. The larger and unreported cost is failed publishes (up to 24 h), which this question did not ask about and which I did not diagnose.

## Labelled inferred, not measured
* "Success" is the run's conclusion; I did not read whether its deploy step published, so a success that was overtaken by a later deployment is counted as carrying its commits.
* Family screen is by path (two manifests, `tx007` notes, registries) plus changed-line text in the two episodes where a registry file moved; a commit that carried the withdrawn reading in another file would be missed. Lower bound.
* Failure causes, and whether the 11-24 to 11-28 cluster was one defect, are not examined.
* Times are run created to next success updated, so they include the run's own build time (about 3 to 30 minutes), not the push time.
