# ADV-754 result: the unlanded codex/sci-* stack is held in a second place (2026-12-20)

## 1. What was done
One standalone git bundle of all 30 `refs/heads/codex/sci-*` branches, written **outside the repository**:
`/home/desktop/legend-codex-sci-stack-2026-12-20.bundle` (250,997,360 bytes; SHA-256 `ad4497939a8625d848317f9c78cffdb947d096250920ff2f84a8adaeff13636a`, the same line in `…bundle.sha256` beside it).
It sits next to the only other bundle on the disk (`legend-vps-backup-2026-09-25.bundle`, September, which predates the stack). It records a complete history, so it restores without any other repository: `git clone <bundle> <dir>`.
No branch was landed, deleted, moved or rebased; no SCI_CODEX worktree was read or touched (a bundle reads refs only); no ranking or view file changed; no dependency added.

## 2. Population, with the event counted beside each number
* Refs: 30 local `codex/sci-*` branches, **all 30 are ancestors of the tip** `codex/sci-trigonelline-20261202` (8a123e332); 0 `codex/sci-*` refs on any remote.
* Commits on the tip not on `development/main`: 104.
* Paths changed on the tip since the merge-base with main (8c46b7227): **307**. Of those, **299 never existed in main's history** (checked against `git log --name-only development/main`, 23,357 distinct paths) and 8 are paths main has had. So the brief's 299 reproduces as "never on main in any commit"; the 307 is the looser "differs from main". Of the 299, 30 folders under `continuous_compounds/` (one per compound) and 25 other paths outside it.
* Duplicate check by content: no bundle other than the September one exists on the disk (`find /` for `*.bundle`), and `files/` is gitignored and held none.

## 3. Verification by content, not by file existence
* `git bundle verify`: complete history; 30 heads listed.
* Cloned the bundle (bare) into a scratch directory and compared with the live repository: tip SHA equal; the 30 refs equal name by name and object by object; the tree at the tip has 19,298 entries, **all equal**; of the 299 never-on-main paths, **299 of 299** blob-identical. The scratch clone and the scratch export were deleted afterwards.

## 4. What it does and does not protect (stated plainly)
* **Protects against:** a branch deletion, a `git gc` of unreachable refs, a worktree or repository clean-up on this machine, a hand-run or scripted "tidy up codex branches". Restoring is one `git clone` or `git fetch <bundle> 'refs/heads/codex/sci-*:refs/heads/codex/sci-*'`.
* **Does not protect against:** loss or failure of this disk. The bundle is on the same disk, and the brief asked for recoverability independent of the machine. That last step is the operator's, by the existing class A/E pattern of `framework/protocols/storage_policy.md`: pull the one file to the Mac, e.g. `rsync -a --progress <vps>:legend-codex-sci-stack-2026-12-20.bundle* ~/legend_archive/` (the host name is the operator's, not written here), then compare the SHA-256 above. Until then the claim is "two places on one disk", not "off the machine".
* Not worked around: no remote ref and no push was used, see section 5.

## 5. The route not taken, and why
A non-main backup ref on the `development` remote would also be off-machine. I did not use it: the repository is the public edition, a pushed ref is visible and cannot be un-published, and the landing decision is the operator's. For the record, the check the brief asked for was run on the content: the per-file scans (privacy and case linkage, secrets, local markdown links) over the **299 stack-only paths** exported from the tip gave PRECHECK PASS, 0 blocks. That is a pre-check of those files only, not the gate verdict: provenance, README consistency and the clean clone were not run on that tree, and the stack was not pushed. If the operator prefers the ref route, this is the evidence it starts from, not a clearance.

## 6. Record
A dated sentence was added to step 86 of `ledger/tasks/orchestrator/ORCH-ROADMAP-IT59-20261119.json` (its `blocker` and `updated_at`), in the same field and style as the 2026-12-19 amendment, saying the bundle exists, where, and what it does not cover.

## 7. Inferred, not measured
* That `git gc` and a worktree clean-up are the realistic threats it covers: stated from how the deletion was nearly done on 2026-12-19, not tested.
* That nothing on the Mac already holds the stack: the Mac archive is not visible from here; the brief's own check found none and I did not see otherwise.
* The generator defect (assessment dossier link targets) is not part of this task and was not touched.
