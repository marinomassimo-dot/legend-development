# ADV-791 result (HE, 2026-12-21): `safe_push.py` now checks and rebuilds the view in every language

**Decision: (a)**, flag on the check and on both page builds, landed with its test. Answer first, then the measurements.

## Why (a), measured on this host (main tip, view current, nothing changed)
| step | default | `--lang all` | difference |
|---|---|---|---|
| `check` | 5.2 s | 19.9 s | +14.7 s |
| `run` | 1.9 s | 7.1 s | +5.2 s (only when the view is stale) |
| `run --source shareable` | 2.9 s | 10.8 s | +7.9 s (only when stale) |
| `i18n --what check` | 5.6 s | 5.3 s | none (the flag is not read there; left unchanged) |
| `package --check` | 24.8 s | n/a | unchanged |
The "about +20 s per push" is **not paid under the default `--serialize` run**: the view check runs in parallel with the gate and the suites, and on the landing of this morning's recall the parallel line read `wall 122 s (views 70 s, gate 122 s, suites 39 s)`. A view check that grows from about 70 s to about 85 s stays inside the gate's 122 s. It would be paid in full only under `--serial-checks`. The price of (a) on a stale landing is +13 s for the two builds.

## Why not (b) or (c)
* **(c)** says the gate does not cover six of ten pages. It does not need to say it: the cost is hidden by the parallel wall, so there is no trade to defend. The IT45 lesson ("run `--lang all`") failed once; a lesson with no mechanical home recurs.
* **(b)** moves the rebuild to a person, which the lock already does for the English pages since 2026-12-17 (SAFEPUSH-VIEWFIX); making the other six a manual case recreates the original refusal-by-hand cost for a digest nobody reads.
* **A fourth framing considered and not taken:** make the default check of `repurposing_view.py` itself cover all languages. That changes a tool other seats call; the gate-side flag is the smaller change and leaves the tool's own default (English plus the maintained pages) as documented.

## What changed (framework/scripts/safe_push.py, framework/scripts/test_safe_push.py)
* `stale_derived_views`: first check is `check --lang all`.
* `VIEW_STEPS` and the `VIEW_FIX` string: `run --lang all` and `run --source shareable --lang all`. `package` and `i18n --what collect` unchanged.
* Docstring item 11: one dated sentence with the measurements.
* Tests: the four stubs now match the new argument lists; **one new test** (`SafePushViewCurrency.test_a_view_stale_only_in_the_other_languages_refuses_and_the_default_check_would_have_passed`): a stub stale only for `check --lang all` refuses, names a fr page and `run --lang all`, and the remote tip is unmoved. **Mutation check:** with the English-only check argument restored, the new test fails; restored, it passes. The suite runs 88 tests, OK.

## Limits
Timings are single runs on a quiet host (a rebuild in `package` took 110 s in my run against about 25 s for its check, which I did not isolate and did not change). The wall-clock claim rests on one landing's parallel line plus these single runs, not a series. A repository whose view tool lacks `--lang all` would now fail the check: the tool in this repository has it (`--lang {en,fr,es,de,all}`). Not measured: a landing that really rebuilds the six pages under the lock; the next stale landing will show `view regeneration step Ns`.

## Paste line for RP-081
ADV-791 DONE (HE, 2026-12-21): option (a) landed; check +14.7 s hidden inside the parallel wall (views 70 s, gate 122 s), rebuild +13 s only when stale; new test fails when the English-only check is restored; first real stale landing will show the rebuild step time.
