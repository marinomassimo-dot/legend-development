# ADV-692 result (HE, 2026-12-19): `ci_runs.py queue` prints how long completed gate runs took, and places each open run among them

Not medical advice; harness only. Change: `framework/scripts/ci_runs.py` (`queue` only), six tests in `test_ci_runs.py` (36 in the suite), one clause on the existing README row. No schedule, nothing re-run or cancelled, nobody paged, no scan code touched (so no guard-digest reset and no extra cost beyond the normal landing).

## 1. Is the data reachable? Yes, and it needed no new call
The list `queue` already reads (`actions/runs?per_page=100`, public, no token) carries `created_at` and `updated_at` for every run. The orchestrator's `gh run list` returning nothing is `gh`, which this deployment does not use (the README row says so); the REST read works. **Check of the field:** for five completed runs I read the jobs endpoint too (one job each): `updated_at` fell within **0 to 1 second of the last job's end**, and the first job started 0.1 minute after `created_at`, so push-to-update is the run's wall clock and there is no hidden queue wait in these runs.

## 2. What it prints now
Beside each open run: "longer than N of M successful runs" (or "longer than all M ..., whose longest took ..."). Under the list: the min, p25, median, p75, p90 and max of the successful runs, push to last update; cancelled and failed runs listed apart with their durations (never in the bracket); completed runs without both timestamps counted, not guessed; and a **LIMITS** line on every printout: one list of at most 100 runs of every workflow, a bracket and not a calibrated threshold, durations depend on how many runs were open at once (the list does not say per run), runs still open are not in it (a run that never ends cannot lengthen it), a position is a rank among past successes and not a verdict.

## 3. The measurement (2026-12-19, 38 successful gate runs over about 5.3 hours, no cancelled, no failed)
min 44 min, p25 50, **median 54**, p75 61, **p90 67**, max 74. Sorted (minutes): 44 46 47 48 48 48 49 49 50 50 51 51 51 51 52 52 52 52 52 57 59 59 59 59 60 60 61 61 61 62 62 66 66 67 68 73 73 74.

**About the figure of ~70 minutes quoted three times today:** 70 minutes is **above 35 of the 38** runs that succeeded (3 of 38 took 70 minutes or more, none 75 or more). As a rank it is the 92nd percentile, not a threshold of "stuck": a run past 75 minutes is longer than every success in this list, and that is what the output now says in those words. The orchestrator's "35-to-95-minute bracket" was wider than what this list holds (44 to 74); its lower end is below every run here and its upper end above, which is what one run gives. Neither end is calibrated, and neither is this one: **38 runs at one load.**

## 4. The caution that comes with the number
At 10:47Z thirteen gate runs were open at once (all in progress, none queued), the oldest 1h07m, because each push starts its own run. The 38 completed successes ran at an earlier and lower load; whether a run under thirteen concurrent runs takes longer is **not measured here** and the list does not hold the concurrency per run. So today's open runs at 50 to 67 minutes are ranked against runs that did not share their load. This is why the output says "longer than N of M" and not "stuck", and why the LIMITS line names it.

## 5. Not done
No threshold, no alarm, no stored history (the list is the only data; a history file would be a store nobody asked for). Re-open if the concurrency per run is wanted: the jobs endpoint would give it at one call per run, which the rate limit does not allow in a routine read.
