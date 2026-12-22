# ADV-828 — what is the 37.3 GB "unaccounted"?

HE (ACTOR_ID `plan`), 2026-12-22. Measured, nothing deleted. A tool line and its test changed; the protocol file was not edited.

## Result

**By construction it is the residual: `measure()` sets `unaccounted = max(disk used − sum of the counted places, 0)`**
(`storage_policy.py:285`; the docstring at `:36` says so). The question underneath is what is in it, and **27.6 of the 37.3 GB
can be named; 9.7 GB I cannot see as this user.** It is not growing (36.7 → 37.3 over 41 h, apart from the rebuild spikes), so no
campaign figure rests on a growing hole, but a stable 37 GB residual is a quarter of a disk of this size.

## What is in it

Measured with the tool's own `footprint()` (allocated bytes, hard links once), after the counted places, on 2026-12-22 (`used 173.39`, `counted 136.12`, `unaccounted 37.27` GB):

| GB | Where |
|---|---|
| 5.30 | `/var` (4.6 of it `/var/lib/snapd`, from `du` in MiB converted) |
| 3.19 + 0.07 | `/usr`, `/opt` |
| 4.30 | `/swapfile` (4 GiB; 1.2 GiB used) |
| 4.28 | `~/.vscode-server` |
| 2.30 / 1.95 / 1.32 / 0.94 / 0.55 / 0.40 | `~/.local`, `~/.vscode`, `~/.cache`, `~/.config`, `~/.npm`, `~/snap` |
| 0.31 / 0.16 / 0.07 | `~/it_tmp_n`, `~/v7prof`, `~/legend_browser_tmp` |
| 1.06 / 0.69 / 0.39 / 0.07 | the repo's own `tmp/`, `disease-models/`, `.git`, `backup/`: inside the checkout, not in any counted place |
| 0.24 | `~/.claude` other than `jobs` and `projects` |
| **27.59** | **named** |
| **9.68** | **not seen** |

**The 9.7 GB** is in places this user cannot read: `/var/lib/snapd/cache`, `/var/cache/private`, `/var/log/private`, `/root`,
and probably `/boot`, plus any file deleted while another user's process holds it (my own processes hold 0.07 GB of those). I checked
for an ext4 overhead explanation and rejected it: `statfs` already excludes the filesystem's own metadata from the total. I could
not read the partition size (`dumpe2fs` needs root), so that rejection rests on my reading of `statfs`. **One command closes it, run by someone with root:**
`sudo du -x -d2 / | sort -rn | head -25`.

Nothing in the named part is a hole in the campaign's figures: every line is outside the places the policy classifies, and none is
LEGEND data. The largest that could grow is `~/.vscode-server` (4.3 GB) and `/var/lib/snapd` (4.6 GB).

## The two smaller instrument defects

1. **The "held back by the 2-day TTL" line: fixed in the tool.** The line (`storage_policy.py`, formerly `:412`) now reads "idle over 1 h,
   NOT sweepable at the 2-day TTL; N GB of it idle over 1 day (`sweep --ttl-days 1`). Not a recoverable amount…", with the one-day figure
   computed by the same `candidates()` call a `--ttl-days 1` sweep uses. New test
   `test_the_held_back_line_gives_the_one_day_figure_and_says_it_is_not_recoverable` builds a job-scratch folder idle 3 h (300 MB) and one idle 30 h (100 MB)
   and asserts the one-hour figure is larger than the one-day figure and the wording. `test_storage_policy.py`: 15 OK. I did not run the sweep on the real machine.
2. **The 22.5-hour sample gap (2026-12-21T02:53 → 12-22T01:25): declined.** I do not know what ran the samples; they are recorded when someone
   runs `report`, so a gap means nobody ran it, not that a job failed. The slope tool already reads "the run at least half an hour old", so a gap
   widens the chord and is stated as such in the report's own growth line. No fix needed beyond saying so.

## Proposed, not landed (protocol)

One sentence in `framework/protocols/storage_policy.md`, after the "unaccounted" line (`:65`): *"`unaccounted` is the residual by construction: on
2026-12-22 about 28 of its 37 GB was the system (`/var`, `/usr`), a 4 GiB swapfile, `~/.vscode-server`, `~/.local`, `~/.vscode`, `~/.cache`,
and the checkout's own `tmp/`, `.git` and tracked tree; 9.7 GB is in root-only directories."* I did not add `unaccounted` sub-places to `places()`; that
changes every sample column and the six classes' accounting, and the 28 GB does not grow.

## Paste line for RP-081

ADV-828 2026-12-22: "unaccounted" 37.3 GB is the residual by construction (`storage_policy.py:285`); 27.6 GB named (system 8.6, swapfile 4.3, `~/.vscode-server`
4.3, other dot-directories 7.8, the checkout's own tmp/.git/tracked tree 2.2), stable; 9.7 GB is in root-only directories (`sudo du -x -d2 /`).
The "held back by the 2-day TTL" line now states the 1-day figure and "not a recoverable amount"; the 22.5-hour sample gap is not a defect. One protocol sentence proposed.
