# ADV-760 — what grew, and what is reclaimable

Harness seat, 2026-12-20, measured 11:20–11:30 UTC. Measurement only: nothing was deleted, archived or
moved; `storage_policy.py sweep` ran without `--apply`. Sizes are `du` (hardlinks counted once) unless
stated; "added since" uses inode change time after 2026-12-19 18:00 UTC, which cannot be back-dated by
copy or unzip but sees only additions, never deletions.

## 1 · The answer in four lines

1. **The 19 GB fall is mostly one consumer the brief did not name: `~/.codex/visualizations`, 29.6 GB, of which
   17.9 GB arrived since yesterday evening.** The policy and the sweep never look there (`storage_policy.md`
   and `storage_policy.py` contain no `.codex` path).
2. **The sweep's 0.0 GB is a correct answer about a narrow question and a blind spot about the disk.** It
   answers "what is class D scratch past its TTL and unowned" — and that really is ~0 — but it is not a
   measure of what can be freed, and it covers none of the four places that grew.
3. **Reclaimable without touching a protected class: about 1.0 GB, not 19.** A further ~3.5 GB of worktrees
   are candidates only if their owner confirms they are not Codex-held. Everything large is protected, live,
   or the growth of a class that is archived, not deleted.
4. **Free space is still falling** (44.9 → 42.3 GB during this measurement; flat at 42.29 GB over the last
   minute), so the attention threshold (50 GB) is already crossed and the preventive one (30 GB) is about
   12 GB away.

## 2 · The three consumers ADV named, plus two it did not

| Consumer | Now | Added since 12-19 18:00 | Note |
|---|---|---|---|
| `files/` | 41.5 GB | 9.35 GB (ctime) | class mix in §3 |
| `.claude/worktrees` | 11.2 GB, 19 registered + 1 stray dir | 5.1 GB | ten fresh worktrees of ~0.5 GB each (22,900 files each) |
| `~/.claude/jobs` | 7.75 GB (job `tmp` is 7.73 of it) | 0.26 GB | out of scope for deletion |
| **`~/.codex`** (not named) | **38.9 GB** | **21.2 GB** | `visualizations` 29.6, `worktrees` 4.2, `sessions` 3.7, `thread_history_1.sqlite` 1.0 |
| **`/tmp`** (not named) | 12.3 GB | ~9.9 GB (hardlink-inflated, see §5) | `report` printed 18.4 GB earlier; `du` now 12.3 |

`~/.codex/visualizations` is 23.9 GB of `.gz` in 189 files. The single folder
`2026/12/15/<session>/wwox-b2/extension` is 15.9 GB of SRA `fastq.gz` (7 files of 1.6–2.2 GB, written
12-19 23:08 → 12-20 00:17) and `VX765-66` holds a 2.15 GB `koz.h5ad`. By day: 12-17 9.5 GB, 12-18 1.9,
12-19 7.8, 12-20 10.1 (39,444 files). That alone is 17.9 GB, which is the fall.

The additions sum to ~45 GB against a ~19 GB fall. That is not a contradiction: ctime counts rewritten
files (`catalog.sqlite` 5.9 GB is rewritten in place, so it shows as "new" without being net growth) and
cannot see deletions. I do not claim an exact decomposition of the 19 GB; I claim the one component that is
unambiguous new bytes and large enough to account for it.

## 3 · `files/` by storage class

| Folder | GB | Class | Archivable to the Mac | Regenerable | Verdict |
|---|---|---|---|---|---|
| `graph-curation/output` (`catalog.sqlite` 5.9, `nav/` 9.4 = 30,176 content-hash `.js` files, 0.5–1.7 GB/day since 12-13) | 15.4 | **F** live DB | no (live) | `nav/` is derived and keyed by hash, but nothing here proves it prunable | **neither, today** — it grows ~1 GB/day with no retention rule |
| `coordination` (incl. `RIBO_CONVERSION_20261219` 1.62, `S_MHD_WWOX_20261219` 0.20, `adv-codex-loop`) | 12.6 | **A** evidence / working record | yes | no (coordination notes, meeting files) | archive candidate when closed; not deletable |
| `deepening_downloads` | 3.0 | **B** public data | yes | yes, by fetch | archive or leave |
| `supplement` | 2.8 | **B** | yes | yes, by fetch | archive or leave |
| `fulltext` | 2.3 | **A** held full texts | yes (policy: Mac archive) | no — operator cannot be asked for PDFs | protected |
| `scientific_graph_cache` | 1.9 | **C** regenerable | not needed | yes | the only `files/` class that is deletable in principle, and it is the one the graph tool reads; I did not test that it rebuilds, so I propose nothing |
| `figures`, `figure_renders`, `page_renders` | 1.6 | **C** | not needed | yes (render tools) | same: regenerable, not tested |
| `rsr6_public_data_he_20261117`, `geo`, `retraction_watch` | 1.5 | **B** (GEO is protected) | yes | by fetch | GEO originals excluded by the brief |

Net: nothing in `files/` is reclaimable without either touching a protected class or running a regeneration
I did not test.

## 4 · Worktrees (report only)

Registered: 19 under `.claude/worktrees`; `git worktree list` shows 27 in total counting the root and others.
Live sessions come from `claude agents --json` (31 rows: 11 working, 17 blocked, 3 done) plus a `/proc` scan of
process cwds. "Ahead" is commits not on `main`.

**No agent, no process, 0 ahead, clean — candidates, with one caveat (all five were created from Codex
sessions; the Codex session logs name them 5–52 times), so SCI_CODEX protection may apply and only the owner
can say:**

| Worktree | GB | Last commit | Note |
|---|---|---|---|
| `astronac-strategy-20261216` | 0.59 | 12-16 | detached at main |
| `redox-balance-strategy-20261216` | 0.59 | 12-16 | detached at main |
| `redox4-strategy-20261216` | 0.59 | 12-16 | detached at main |
| `gc2-strategy-20261218` | 0.59 | 12-18 | detached at main |
| `it58_land_it47_20261218` | 0.60 | 12-18 | branch `task/it58-land-it47`, 0 ahead |
| **sum** | **2.96** | | |

Plus `sci_ap_20261125` (0.33 GB): present on disk but **not a registered worktree** and has no `.git`; I did not
open its contents, so I do not know whether it holds unique material.

**Not candidates:** `ext-research-1912` (4 commits not on main, Codex branch — protected); the three
`strategy-*-20261220` (made today 09:37–10:56, 1.7 GB, likely live Codex work); `it_57_20261209` (a PREVIOUS
agent still listed); every worktree with a live or `done` agent (predecessor seats are held for ADV to
retire); `adv_successor_a_20261120` (5 commits not on main, branch `task/adv-lean-context`).

The policy rule "clean, on main, idle 40 hours" would have freed these five already if it were being
applied; nothing in the sweep applies it, and the report does not count worktrees as sweepable.

## 5 · `/tmp`

| Folder | GB (du) | Newest file | Verdict |
|---|---|---|---|
| `legend-ext-1912` | 4.80 (8.96 apparent) | **12-20 11:24 — written minutes ago** | live; not reclaimable. 16,473 hardlinked files make the apparent sum (and the sweep's 9.6) roughly double the disk cost |
| `gc-novel.hZT44gKw` | 4.49 | 12-16 | GEO series matrices — GEO originals, out of scope. Outside the sweep's name filter |
| `gc2public-1812` | 1.66 | 12-18 | LINCS GEO — same; same blind spot |
| `legend-public-gate-nhvb70hn` | 0.97 | 12-19 18:21 | gate-run clone + `repo.tar`, unowned, regenerable. **Reclaimable ~1.0 GB** (the sweep itself would take it from 12-21 18:21) |
| `legend-rp070-1812` | 0.13 | 12-18 | same class; ~0.1 GB |

## 6 · Why the sweep says 0.0 GB — the harness question

**Both, and I can say which part is which.**

*Correct about a protected corpus.* The sweep selects class D only: `/tmp` names matching
`legend-*|tmp*|it\d+_*|headcopy`, job `tmp`, `files/legend-*` audit folders, with a 2-day TTL on the newest
entry and a skip for live owners. Run as it is, it finds ~0 GB. That is correct: the one large match
(`legend-ext-1912`) is being written to right now.

*A blind spot, in four places:*
1. **Name filter.** `gc-*`, `gc2public-*`, `GC12pub-*`, `wo-rna.*` are not matched: ≥6 GB in `/tmp`. (They hold
   GEO data, so I am not proposing to delete them — but the report is silent about them, not protective.)
2. **The TTL hides what would be eligible tomorrow.** With the TTL forced to near zero the same sweep would take
   **17.2 GB** (job scratch 6.5 + 0.7 + 0.2, `legend-ext-1912` 9.6, gate clone 1.0, other 0.1). The 17 GB is not a
   reclaimable total: 7.4 GB of it is job scratch (out of scope), and 9.6 GB is a live folder. This shows
   how a "0.0" and a "17" are the same disk read at two time-to-live settings.
3. **Not in its universe at all:** `~/.codex` (38.9 GB, the largest grower), `files/graph-curation/output` (class F,
   by design never swept, +7 GB in a day), and worktrees (reported, never in "sweepable").
4. **The headline number reads as reassurance.** "0.0 GB sweepable" next to a 19 GB fall invites the conclusion that
   nothing is wrong; what it measures is the narrow bin, not what grew.

## 7 · Reclaimable total

| Bucket | GB | Condition |
|---|---|---|
| `/tmp` unowned, regenerable, past use (gate clone, `legend-rp070-1812`) | ~1.1 | none beyond the sweep's TTL |
| Landed, idle, Codex-origin worktrees (5) | ~3.0 | owner confirms not SCI_CODEX-held |
| Stray `sci_ap_20261125` | 0.33 | someone opens it first |
| **Total** | **~1.1 firm, ~4.4 if the owner confirms** | |

Not reclaimable under the stated perimeter: jobs 7.75, GEO originals (`gc-novel`, `gc2public`, `geo`),
live or Codex worktrees (including `ext-research-1912` and the `codex/sci-*` stack), `legend-ext-1912`, the
class A/F material in `files/`. **~4 GB is the honest ceiling and it does not reverse a 19 GB fall.** What
would: the ~24 GB of `.codex/visualizations` fastq/h5ad (class B, public, regenerable by fetch, archivable
to the Mac) once the Codex session `01a27ab9` that wrote them is done — an archive decision for its owner and
the operator, not a deletion and not mine.

## 8 · What I did not do, and what I could not verify

- No deletion, archive, move or fetch. `sweep` without `--apply`.
- I did not determine whether the Codex session behind `visualizations` is still running; there is a Codex
  app-server process, but no process holding that folder as cwd.
- I did not test that `scientific_graph_cache` or `figures` rebuild, so they are listed as regenerable
  in principle, not as safe to remove.
- `graph-curation/nav` growth (0.5–1.7 GB/day since 12-13) has no retention rule I could find; whether old
  hashes are referenced was not tested.
- Deletions during the window are invisible to ctime, so "added" is a floor on writes, not a net figure.

## 9 · Suggested follow-ups (for ADV to assign; none taken)

1. Add `~/.codex` and worktree age to `storage_policy.py report`, and print "reclaimable under policy" next to
   "sweepable now" so a 0.0 stops reading as "nothing to do".
2. Give `graph-curation/output/nav` a retention rule (it is the one `files/` item growing daily).
3. Ask the Codex owner whether `.codex/visualizations` older than the current session can be archived to the Mac.
