# Storage policy — what is kept, archived, regenerated or deleted

Operator order 2026-12-09: the VPS stays in use about nine more months; `files/` and the job
folders must be disciplined so the disk does not fill again. Thresholds (operator 2026-11-30):
below 50 GB free = attention, below 30 GB = preventive cleanup without asking, below 15 GB =
critical. Tool: `python3 framework/scripts/storage_policy.py report` / `sweep`.

**Why `files/` is not in git.** It holds copyrighted full texts and page crops
(all-rights-reserved, never republished) and large public datasets. "Move it to GitHub" is
therefore not an option for these; what ships is the derivation (a manifest, a regenerator),
never the derived bytes. The repository carries the *index* of what is outside it.

## Six classes

| Class | What | Where | Rule |
|---|---|---|---|
| A. Evidence that cannot be republished | full texts, supplements, page crops, purchased papers | `files/fulltext`, `files/supplement`, `files/figures`, `files/deepening_downloads` | Keep on the VPS while a claim, receipt or open question cites it. Archive on the operator's Mac once untouched for 60 days AND not cited by open work; leave a stub line in `files/ARCHIVE_INDEX.tsv` (id, original name, SHA-256, size, date archived, Mac folder). Never delete before the operator confirms the Mac copy. Paid or purchased texts: archive on the Mac first, always. |
| B. Public data that can be downloaded again | GEO/LINCS (`files/geo/GSE92742`, 22 GB), BrainSpan, reference tables | `files/geo`, `files/rsr6_*` | Keep a manifest beside it (accession, URL, file names, SHA-256, the script or command that fetches it, and the repository paths of the derived tables). Delete the raw bytes once the derived tables are committed and the fetch command is verified; re-download on demand. Operator approves each dataset once. |
| C. Regenerable output | derived caches, rendered pages, `*_cache_*`, built page folders | `files/` | Never archived. Keep only the latest build; rebuild by the named command. Old builds are deleted at the next build. The Atlas catalog is NOT in this class (next row). |
| F. Live database | `files/graph-curation/output/catalog.sqlite` and its folder (reviews, curation state, history; read by the curator and the Atlas MCP) | `files/graph-curation/output` | Never deleted and never swept. Not regenerable: it holds curation decisions. If space is needed, copy to the Mac; the VPS copy stays. Only its owner changes it. |
| D. Scratch | `/tmp/legend-*`, `/tmp/tmp*`, battery and test clones, `~/.claude/jobs/<id>/tmp`, `files/legend-*.XXXXXX` audit folders | see left | Two days after the owner finishes, check the [recovery references](#protect-recovery-material-before-cleanup) before removal. A job marked done may still supply a suspended session. |
| E. Transcripts and logs | `~/.claude/projects` (about 9 GB) | VPS | Archive to the Mac when older than 30 days; the repository keeps summaries, not transcripts. Operator-run (`rsync` from the Mac). |

Worktrees: remove at landing (LEGEND_CORE 21e item 3); a worktree clean, on main and idle for
40 hours goes at the next check. Never a live window's, never SCI_CODEX's, never one with commits
not on main.

## Protect recovery material before cleanup

Before removing scratch, compare the proposed directories with the suspension
and resume notes, task records, local handoffs and saved job state. Check both
the owning session and any other session that depends on a file inside. An
absent process or a completed job alone gives no assurance of safe removal.
Keep blocked, paused, active and unverified jobs. Preserve the whole directory
if a record points inside it. The general sweep skips Git checkouts.

`storage_policy.py sweep` previews the holds. With `--apply` it repeats the
inventory before deleting. `owned_scratch.py` and `verify_run.py` check recovery
references before releasing their own boxes. An unreadable inventory stops
removal. Check unrecorded dependencies with the owner before manual cleanup.

For private or indirect dependencies, keep one absolute path per line in the
ignored `files/cleanup-holds.txt` on the host. Include paths from suspended
sessions even when the producing job has finished. Keep the hold until the
owner verifies a durable copy, the contents and all resume paths. Store private
material outside the repository. Record the verified replacement in the local
handoff and verify that the old reference still works if a saved prompt uses it.
Do not start a session, enable a schedule or run a recovered script to test it.

The suspension record for the Advisor campaign is an example of a dependency
on a finished job. The saved hourly and direction-round prompts both depend on
the same checklist. Its working path needs protection even after the job ends.

**A superseded seat's worktree goes when its successor starts, not 40 hours later** (ADV, 2026-12-22).
The host that launches a successor removes the predecessor's worktree in the same turn, once it is
clean and its HEAD is an ancestor of `development/main`; if it is dirty or unmerged, the host says so
and leaves it. Reason, measured on ADV-826: **a worktree costs about 0.62 GB and nothing removed one
when a seat ended** — eight launches between 2026-12-20T13:36 and 2026-12-22T07:44 accounted for
+5.18 GB of the 11.64 GB of free space lost, and worktrees were the *whole* 3-hour slope
(free −1.96 GB, worktrees +1.90 GB). The two rules above could not catch this: "remove at landing"
does not fire when the seat is replaced rather than finished, and at four successor launches in one
night the 40-hour idle test is slower than the cadence it has to keep up with. Removing the three
worktrees of seats superseded that night recovered 3.1 GB and took the disk from 30.4 GB, inside the
preventive band, back to 33.5 GB. Neither the build chain nor the landing count is implicated:
The old `files/graph-curation/output/nav` grew 1.1–2.4 GB/day even with no commits on main.
The private curator now embeds the startup index in the atomically replaced, owner-only
`files/atlante-legend.html`. Treat that file as private catalogue data. The public export
keeps its separate hashed index. Do not copy the private page into a public build.

Only the curator, under its output lock, retires navigation files. `portal.py` records the
first publication omitting each lazy shard in `nav-retired.json`. A returning shard loses
its old expiry. The seven-day window starts on retirement, even for an old file reused
for weeks. On migration all surviving unreferenced lazy shards receive a full window.
Old external startup indexes age from the next index, with a full window for the last
active one. Previously missing files are not reconstructed. A tab left open beyond the
window may need a refresh. The regular storage sweep must leave this directory alone.

For a rollback to the old mtime-based collector, wait for the private publisher to exit
and hold its same exclusive `output/lock`. First refresh the mtimes of all remaining
managed navigation scripts, preserve the retirement ledger outside the output directory,
then restore the prior verified module atomically. Never run two publishers. Reinstalling
after a rollback requires fresh migration, since an older reader cannot track reuse.

Two instrument notes from the same measurement, both of which have produced wrong figures here:
`storage_samples.tsv` is at `files/storage_samples.tsv` and **not** under `files/coordination`; and
the report's "sweepable, held back by the 2-day TTL" line is computed at a **one-hour** horizon
(`storage_policy.py:409`) while its label says two days (`:412`) — at 1 day the same set is 1.2 GB and
at 2 days it is 0, so that figure is a horizon artefact and never a recoverable amount.

## Who does what

- **Creators of scratch** (any actor, any window): write to `$CLAUDE_JOB_DIR/tmp`, or make a box in
  `/tmp` with `python3 framework/scripts/owned_scratch.py --make legend-<task>-` (it chooses the name
  and stamps the box with your `PID:START`; clone INTO it, e.g. `$D/clone`, and `--release "$D"` at task
  end). A directory you name yourself, or a clone made by hand with `git clone ... /tmp/x`, has no owner:
  no reaper can tell it from a live one, so it is only ever listed (`verify_run.py unrecognised`), never
  removed by name or age except by a human or by the sweep below 30 GB, and a stamp cannot be added to it
  afterwards. Never leave a clone for someone else to find.
  A battery or release check uses the verification-run tool (`verify_run.py run`), which makes a stamped
  box, removes its own clone and, since 2026-12-18 (ADV-653), concludes the run of a dead owner.
- **Growth, not a snapshot (ADV-771, 2026-12-20).** Every `report` appends one size sample per place to
  `files/storage_samples.tsv` (git-ignored, append-only, about 3 KB a run) and prints the net change per hour
  against the latest earlier run that is 0.5 to 36 hours old; `report --no-record` reads without writing. Sizes
  are allocated bytes with each hard link counted once, so they match `df`; growth is the change in size
  between two samples, never the bytes of files written (a 5.9 GB database rewritten in place is not growth).
  The places are `files/<top folder>`, `worktrees`, `jobs`, `transcripts`, `codex/<top folder>` and `tmp`, plus
  `free` and `unaccounted` (disk used minus every place). The report also names what the sweep cannot see: `/tmp`
  entries outside its name filter (for example `gc-*`, `wo-rna.*`) and class D scratch idle over an hour but held by
  the 2-day TTL. These two are reported as limits and the sweep's selection is unchanged: widening what it may
  delete is a decision for the owner of those folders, not a side effect of measuring.
- **ADV, at every hourly check:** `storage_policy.py report` (this records the sample); at attention level run
  `sweep` (plan) then `sweep --apply`; at preventive level also list class B/C/A candidates for
  the operator; at critical level suspend only non-essential large-data jobs.
- **Operator, on the Mac:** pulls class A and E archives. Command pattern (the host is the
  operator's, not written here): `rsync -a --progress <vps>:~/legend-development/files/<folder>/ ~/legend_archive/<folder>/`;
  after the Mac copy is verified (SHA-256 equal to the index), the operator tells ADV and ADV removes
  the VPS copy and writes the index line. ADV never deletes a class A file on its own.
- **Not touched by the sweep:** `files/` evidence, datasets, worktrees, transcripts, other actors'
  folders, anything in use.

## Decisions taken and still open

1. DONE 2026-12-09, operator order: `files/geo/GSE92742` raw `.gctx` (23 GB) deleted; derived cache,
   info tables and `README_REFETCH.md` (source, SHA-512, re-fetch steps) kept.
2. DONE 2026-12-09: `files/legend-*.XXXXXX` audit folders removed (42, 331 MB; one in use kept).
3. OPEN: `files/graph-curation/output` (8 GB) is NOT plain regenerable output: `catalog.sqlite`
   (3.8 GB) is the live curator database (reviews, curation counts, updated hourly by the curator).
   Rule until its owner says otherwise: do not delete; the Atlas MCP and the curator read it. If space
   is needed, archive a copy to the Mac, never remove it from the VPS.
5. DONE 2026-12-19: `files/files`, a symlink to `files/` itself (created 2026-11-13), unlinked (the link, never
   its target; nothing in `ledger/`, `framework/`, `governance/` or a script named a path through it, 52,138
   regular files before and after). A recursive `glob` followed it and met one PDF under dozens of
   `files/files/files/...` paths. Any census that follows directory links multiplies held material:
   walk with `os.walk(..., followlinks=False)` (as `storage_policy.py` does) or resolve and de-duplicate.
   Still there and not mine: 2,896 file links under `files/coordination/*/source/ranges/` and a few under
   `files/geo`, made deliberately by other actors; they are why `find -follow` counts more than `find`.
4. OPEN: class A archive threshold (60 days untouched) and the Mac folder; transcripts older than 30
   days to the Mac (class E).

Dated lesson, 2026-12-09: 20 GB free with 28 GB of finished battery clones in /tmp, about 20 GB of
job scratch and 22 GB of one re-downloadable dataset; nobody owned reclaiming them. The classifier
blocks `rm -rf "$var"` when the variable could be empty; the safe form is `"${var:?}"`, and the
sweep tool resolves and checks every path before it removes anything.
