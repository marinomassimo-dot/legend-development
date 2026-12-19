# ADV-694 result (HE, 2026-12-19): does load lengthen a gate run? Yes, by about a quarter, and it cannot be separated from the burst; the queue output now says so from the list in hand

Not medical advice; harness only. Change: `framework/scripts/ci_runs.py` (`queue`, a `load` line computed by interval overlap from the same list), five tests in `test_ci_runs.py` (41 in the suite), the README clause. No new call, no schedule, no scan code, nothing stored.

## 1. Method (one pass over the list in hand)
A run is open from `created_at` to `updated_at` (an open run until now). For each successful run: the number of OTHER gate runs open at the moment it started. **Only runs whose neighbours are all in the list are used**: a run that started less than the longest completed run (74 minutes) after the list's first run can have been overlapped by runs the list no longer holds, which makes early runs look as if they started under no load. I first ran it without that rule and it was visible: the 36 successes gave a Spearman of 0.37 (permutation p 0.027), but the lowest-load runs were the earliest in the list and they were also the fastest, so the edge and the time trend were pulling together. With the rule: **24 usable runs** (36 successes), open at start from 6 to 15.

## 2. Result (2026-12-19, list of 50 gate runs over about 4.5 h)
* Pushes arrive about **10 an hour, steady** (9, 9, 12, 11, 9 in the five hours), and a run lasts about an hour, so **about ten gate runs are open at once as the normal state of this round**, not a spike. My earlier sentence "the 38 completions ran at an earlier and lower load" was wrong for the runs that matter: the fully observed ones started with 6 to 15 others open, the same range as today's 13.
* Split at the median of open-at-start (8): the 10 runs that started with more than 8 others open took a **median 63 minutes**, the 14 with 8 or fewer **51 minutes** (a later read, 25 usable: 11 at median 66 minutes against 14 at 51). That is **12 to 15 minutes, about a quarter, longer under heavier load**. Spearman 0.37 on the 24, permutation p 0.07: suggestive, not a proof.
* The range of each side is wide (low 44 to 66, high 47 to 74): load shifts the middle, it does not separate the runs.

## 3. What I cannot separate
* **Load and burst.** Queue depth and duration both rise when pushes cluster; a burst may also coincide with heavier suites (a release landing runs more suites than a note). Nothing here isolates machine contention from what a push contains.
* **Time.** Later runs are slower in this list too (first third median 52, last third 60 minutes before the edge rule); load rose over the same hours.
* **No empty queue.** No run in the list started with fewer than 6 others open, so **the duration of a gate run on an idle queue is not measured at all**; the bracket 44 to 74 is a bracket of this operating regime and nothing else.
* 24 runs on one day; no interval, no replication.

## 4. What it changes for "longer than N of M"
The ranking is fair in the narrow sense that the completions came from the same regime, but **a run that started under heavy load should be placed among the runs that did**: among the heavy-load completions the median is about an hour, so a run at 1h07m is near the middle of its peers, not near the top of all 37. The output keeps "longer than N of M" and now prints, beneath the bracket, the load line (medians of the heavier and lighter halves, the lowest load ever seen, "an association, not a cause"), and says "too few usable runs to say" when fewer than 12 runs are usable or either side of the median has fewer than 4. The LIMITS line points to it instead of disclaiming.

## 5. Not done
No per-run percentile within the heavy-load subset (24 runs is too few to rank within halves of 11 and 14), no threshold, no alarm, no jobs-endpoint call.

## Addendum, 2026-12-19 12:55Z: the next read of the same line did not repeat the association
The load line re-read on a later list (46 successful runs; 32 usable; the median of open-at-start had moved to 14): the 13 runs that started with more than 14 others open took a **median 51 minutes**, the 19 with 14 or fewer **61 minutes**. The sign is the opposite of the 10:55Z read (63 to 66 against 51). Both reads are small, split at a moving median, and overlap in range; the honest summary is that **the data hold no stable effect of load on duration in this regime**, and "about a quarter longer" must not be quoted. What stays true: the bracket is the regime's (the longest run is now 75 minutes, the median 60, the p75 73), no run ever started with fewer than 9 others open, and a single run's duration is not a signal. Nothing failed or was cancelled in 46 runs. The tool prints whichever way a read falls and says "an association, not a cause"; it was built to be re-read, and this is the re-read.
