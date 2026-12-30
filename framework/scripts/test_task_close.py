#!/usr/bin/env python3
"""Exercise task closure on real Git repositories, including interrupted and unsafe cases."""
from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

import task_close as tc
from test_branch_hygiene import run, commit

SCRIPT = Path(__file__).resolve().parent / "task_close.py"


def run_cli(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=cwd,
                          capture_output=True, text=True, timeout=120)


class TaskClosure(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="legend-close-")
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name) / "root"
        self.repo.mkdir()
        run(["init", "-q", "-b", "main"], self.repo)
        run(["config", "user.name", "close-test"], self.repo)
        run(["config", "user.email", "close@example.invalid"], self.repo)
        commit(self.repo, "base", "base")
        self.wt = Path(self.tmp.name) / "task space"
        run(["worktree", "add", "-b", "task/test", str(self.wt)], self.repo)
        commit(self.wt, "task", "completed task")
        self.tip = run(["rev-parse", "HEAD"], self.wt).strip()

    def assert_kept(self):
        self.assertEqual(self.tip, run(["rev-parse", "task/test"], self.repo).strip())
        self.assertTrue(self.wt.exists())

    def test_lands_detaches_deletes_and_keeps_reusable_worktree(self):
        tc.close_task(self.wt)
        self.assertEqual("", run(["branch", "--show-current"], self.wt).strip())
        self.assertEqual(self.tip, run(["rev-parse", "HEAD"], self.wt).strip())
        self.assertEqual("", run(["branch", "--list", "task/test"], self.repo).strip())
        run(["merge-base", "--is-ancestor", self.tip, "main"], self.repo)
        self.assertEqual("", run(["status", "--porcelain"], self.repo))

    def test_warn_about_parallel_numbering_on_dry_run(self):
        path = "disease-models/demo/research/discovery_ledger_current.md"
        for root, title in ((self.repo, "Alpha"), (self.wt, "Beta")):
            (root / path).parent.mkdir(parents=True)
            commit(root, path, "### DL-MECH-32 " + title)
        result = run_cli(self.wt, "--dry-run")
        self.assertIn("Review DL-MECH-32", result.stderr)
        self.assertIn("Alpha", (self.repo / path).read_text())

    def test_completed_task_with_open_queue_warns_once_without_blocking_or_editing(self):
        path = "ledger/tasks/demo/run.json"
        (self.wt / path).parent.mkdir(parents=True)
        task = dict(CURRENT_STATE="COMPLETE", MANDATE_STATE="COMPLETE",
                    AUTHORISED_QUEUE={}, AUTHORISED_QUEUE_B={"MANDATE_STATE": "PAUSED"})
        commit(self.wt, path, json.dumps(task))
        for args in (["--dry-run"], []):
            result = run_cli(self.wt, *args)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stderr.count("COMPLETE with an open queue"), 1)
            self.assertIn("mandate_continuity.py status --record " + path, result.stderr)
        self.assertEqual(json.loads((self.repo / path).read_text()), task)

    def test_released_queues_and_ongoing_tasks_are_quiet(self):
        (self.wt / "ledger/tasks/demo").mkdir(parents=True)
        for state in ("COMPLETE", "PAUSED", "CANCELLED", "OPEN"):
            task = dict(CURRENT_STATE="ACTIVE" if state == "OPEN" else "COMPLETE",
                        AUTHORISED_QUEUE={"MANDATE_STATE": state})
            commit(self.wt, f"ledger/tasks/demo/{state}.json", json.dumps(task))
        result = run_cli(self.wt, "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("mandate_continuity.py", result.stderr)

    def test_optional_removal(self):
        tc.close_task(self.wt, remove_worktree=True)
        self.assertFalse(self.wt.exists())
        self.assertEqual("", run(["branch", "--list", "task/test"], self.repo).strip())

    def test_dry_run_changes_nothing(self):
        before = run(["rev-parse", "main"], self.repo)
        self.assertEqual(3, len(tc.close_task(self.wt, dry_run=True)))
        self.assertEqual(before, run(["rev-parse", "main"], self.repo))
        self.assert_kept()

    def test_the_refusal_names_the_paths_and_whose_they_may_be(self):
        """"not clean: <dir>" cost two rounds of guessing on 2026-09-28; the paths are named."""
        stranger = self.repo / "governance" / "SOMEONE-ELSES-WORK.md"
        stranger.parent.mkdir(parents=True, exist_ok=True)
        stranger.write_text("in progress\n", encoding="utf-8")
        self.addCleanup(stranger.unlink)
        result = run_cli(self.wt)
        self.assertEqual(result.returncode, 2, result.stdout)
        self.assertIn("governance/SOMEONE-ELSES-WORK.md", result.stderr)
        self.assertIn("another actor's work in progress", result.stderr)
        self.assertIn("commit it on the branch it belongs to", result.stderr)
        self.assertNotIn("or stash", result.stderr)
        self.assert_kept()

    def test_dirty_checkout_is_refused(self):
        for checkout in (self.repo, self.wt):
            with self.subTest(checkout=checkout):
                path = checkout / "uncommitted"
                path.write_text("preserve")
                with self.assertRaises(tc.GitError):
                    tc.close_task(self.wt)
                self.assert_kept()
                path.unlink()

    def test_every_dirty_shape_in_either_checkout_is_named_and_left_intact(self):
        """Modified tracked, staged and untracked, in the destination (another actor's checkout)
        and in the task worktree: the exact path and its `git status` code are named, no stash or
        deletion happens, the content survives, and the branch is kept."""
        shapes = {
            "modified": ("base", " M", lambda c, p: p.write_text("edited by someone\n")),
            "staged": ("staged.txt", "A ", lambda c, p: (p.write_text("staged\n"),
                                                        run(["add", "--", p.name], c))),
            "untracked": ("somebody-elses-file.md", "??", lambda c, p: p.write_text("wip\n")),
        }
        for label, (name, code, make) in shapes.items():
            for checkout in (self.repo, self.wt):
                with self.subTest(shape=label, checkout=checkout.name):
                    path = checkout / name
                    before = path.read_text() if path.exists() else None
                    make(checkout, path)
                    written = path.read_text()
                    with self.assertRaises(tc.GitError) as caught:
                        tc.close_task(self.wt)
                    message = str(caught.exception)
                    # the exact line, status columns and all: an unstaged and a staged edit of
                    # the same file must not read alike
                    self.assertIn(f"\n  {code} {name}", message)
                    self.assertIn("work in progress", message)
                    self.assertEqual(path.read_text(), written, "the refusal touched the file")
                    self.assertEqual(run(["stash", "list"], self.repo).strip(), "",
                                     "a stash was created")
                    self.assert_kept()
                    if label == "untracked":
                        path.unlink()
                    else:
                        run(["reset", "-q", "--hard", "HEAD"], checkout)
                        if label == "staged" and path.exists():
                            path.unlink()
                    self.assertEqual(run(["status", "--porcelain"], checkout).strip(), "")
                    if before is not None:
                        self.assertEqual(path.read_text(), before)

    def test_ignored_material_prevents_removal(self):
        (self.wt / ".gitignore").write_text("private-cache\n")
        run(["add", ".gitignore"], self.wt)
        run(["commit", "-m", "ignore cache"], self.wt)
        (self.wt / "private-cache").write_text("keep")
        with self.assertRaises(tc.GitError):
            tc.close_task(self.wt, remove_worktree=True)
        self.assertTrue((self.wt / "private-cache").exists())

    def test_bytecode_caches_alone_do_not_prevent_removal(self):
        """2026-11-13: every worktree that ran a test holds __pycache__, so `--remove-worktree` refused all of them; the caches are regenerable, other ignored material still refuses."""
        (self.wt / ".gitignore").write_text("__pycache__/\n*.pyc\nprivate-cache\n")
        run(["add", ".gitignore"], self.wt)
        run(["commit", "-m", "ignore caches"], self.wt)
        (self.wt / "pkg" / "__pycache__").mkdir(parents=True)
        (self.wt / "pkg" / "__pycache__" / "m.cpython-312.pyc").write_bytes(b"x")
        (self.wt / "private-cache").write_text("keep")
        with self.assertRaises(tc.GitError):                      # a real ignored file next to the caches still refuses
            tc.close_task(self.wt, remove_worktree=True)
        (self.wt / "private-cache").unlink()
        tc.close_task(self.wt, remove_worktree=True)              # only the caches left: landed and removed
        self.assertFalse(self.wt.exists())

    def test_landing_never_overwrites_ignored_material_on_main(self):
        commit(self.repo, ".gitignore", "local-data")
        (self.repo / "local-data").write_text("preserve this ignored file")
        commit(self.wt, "local-data", "tracked task output")
        self.tip = run(["rev-parse", "HEAD"], self.wt).strip()
        with self.assertRaises(tc.GitError):
            tc.close_task(self.wt)
        self.assertEqual("preserve this ignored file", (self.repo / "local-data").read_text())
        self.assert_kept()

    def test_main_is_never_a_task(self):
        with self.assertRaises(tc.GitError):
            tc.close_task(self.repo)
        self.assert_kept()

    def test_unrelated_ignored_material_does_not_block_landing(self):
        commit(self.repo, ".gitignore", "cache/")
        (self.repo / "cache").mkdir()
        (self.repo / "cache" / "data").write_text("keep")
        tc.close_task(self.wt)
        self.assertEqual("keep", (self.repo / "cache" / "data").read_text())

    def test_ignored_directory_file_collision_is_refused(self):
        commit(self.repo, ".gitignore", "local-dir/")
        (self.repo / "local-dir").mkdir()
        (self.repo / "local-dir" / "data").write_text("keep")
        commit(self.wt, "local-dir", "file replaces directory")
        with self.assertRaises(tc.GitError):
            tc.close_task(self.wt)
        self.assertEqual("keep", (self.repo / "local-dir" / "data").read_text())

    def test_conflict_restores_main_and_keeps_task_for_retry(self):
        """A conflicted merge left in the checkout holding main would refuse EVERY other
        actor's closure until a human resolved it by hand (blind review, 2026-09-06)."""
        commit(self.repo, "base", "main change")
        commit(self.wt, "base", "task change")
        self.tip = run(["rev-parse", "HEAD"], self.wt).strip()
        main_before = run(["rev-parse", "main"], self.repo).strip()
        with self.assertRaises(tc.GitError) as caught:
            tc.close_task(self.wt)
        self.assertIn("conflict", str(caught.exception).lower())
        self.assertIn("base", str(caught.exception), "the cause names the conflicted path")
        self.assert_kept()
        self.assertEqual("task/test", run(["branch", "--show-current"], self.wt).strip())
        # main is exactly as it was: same tip, clean tree, no merge in progress.
        self.assertEqual(main_before, run(["rev-parse", "main"], self.repo).strip())
        self.assertEqual("", run(["status", "--porcelain"], self.repo))
        self.assertFalse((self.repo / ".git" / "MERGE_HEAD").exists())
        # An unrelated actor lands while the conflict is still unrepaired.
        other = Path(self.tmp.name) / "other"
        run(["worktree", "add", "-b", "task/other", str(other), "main"], self.repo)
        commit(other, "elsewhere", "unrelated work")
        tc.close_task(other)
        # The repair is made on the task side, then the closure is retried.
        with self.assertRaises(AssertionError):
            run(["merge", "--no-edit", "main"], self.wt)
        (self.wt / "base").write_text("resolved\n")
        run(["add", "base"], self.wt)
        run(["commit", "--no-edit"], self.wt)
        tc.close_task(self.wt)
        self.assertEqual("", run(["branch", "--list", "task/test"], self.repo).strip())
        self.assertEqual("resolved\n", (self.repo / "base").read_text())

    def test_resume_after_detachment(self):
        run(["merge", "--no-ff", "--no-edit", "task/test"], self.repo)
        run(["switch", "--detach", "HEAD"], self.wt)
        tc.close_task(self.wt, resume_branch="task/test")
        self.assertEqual("", run(["branch", "--list", "task/test"], self.repo).strip())

    def test_cannot_close_a_peers_branch(self):
        peer = Path(self.tmp.name) / "peer"
        run(["worktree", "add", "-b", "task/peer", str(peer)], self.repo)
        with self.assertRaises(tc.GitError):
            tc.close_task(self.wt, resume_branch="task/peer")
        self.assert_kept()

    def test_concurrent_closer_is_refused(self):
        lock = self.repo / ".git" / "legend-task-close.lock"
        lock.write_text("another closer")
        with self.assertRaises(tc.GitError):
            tc.close_task(self.wt)
        self.assertTrue(lock.exists())
        self.assert_kept()

    def test_locked_worktree_is_not_partially_closed_for_removal(self):
        run(["worktree", "lock", str(self.wt)], self.repo)
        with self.assertRaises(tc.GitError):
            tc.close_task(self.wt, remove_worktree=True)
        self.assert_kept()
        self.assertEqual("task/test", run(["branch", "--show-current"], self.wt).strip())

class NoWorktreeHoldsMain(unittest.TestCase):
    """2026-11-28: the root checkout is detached and actors publish with safe_push, so every closure was refused and landed branches stayed."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="legend-close-")
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name) / "root"
        self.repo.mkdir()
        run(["init", "-q", "-b", "main"], self.repo)
        run(["config", "user.name", "close-test"], self.repo)
        run(["config", "user.email", "close@example.invalid"], self.repo)
        commit(self.repo, "base", "base")
        run(["switch", "-q", "--detach", "HEAD"], self.repo)
        self.wt = Path(self.tmp.name) / "task space"
        run(["worktree", "add", "-q", "-b", "task/test", str(self.wt), "main"], self.repo)
        commit(self.wt, "task", "completed task")
        self.tip = run(["rev-parse", "HEAD"], self.wt).strip()

    def publish(self):
        run(["update-ref", "refs/remotes/development/main", self.tip], self.repo)

    def branches(self):
        return run(["branch", "--list", "task/test"], self.repo).strip()

    def test_an_unpublished_tip_is_refused_with_the_command_and_nothing_changes(self):
        done = run_cli(self.wt)
        self.assertEqual(done.returncode, 2, done.stdout + done.stderr)
        self.assertIn(f"safe_push.py <remote> main --expect-sha {self.tip}", done.stderr)
        self.assertTrue(self.branches())
        self.assertEqual("task/test", run(["branch", "--show-current"], self.wt).strip())

    def test_a_published_tip_is_closed_without_touching_local_main(self):
        self.publish()
        before = run(["rev-parse", "main"], self.repo)
        run(["config", "branch.task/test.remote", "development"], self.repo)
        done = run_cli(self.wt)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn(f"PUBLISHED_IN refs/remotes/development/main {self.tip}", done.stdout)
        self.assertIn("TASK_CLOSED", done.stdout)
        self.assertNotIn("MERGED_MAIN", done.stdout)
        self.assertEqual("", self.branches())
        self.assertEqual("", run(["branch", "--show-current"], self.wt).strip())
        self.assertEqual(before, run(["rev-parse", "main"], self.repo))

    def test_removal_and_dry_run(self):
        self.publish()
        dry = run_cli(self.wt, "--dry-run", "--remove-worktree")
        self.assertEqual(dry.returncode, 0, dry.stderr)
        self.assertTrue(self.branches() and self.wt.exists())
        done = run_cli(self.wt, "--remove-worktree")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertFalse(self.wt.exists())
        self.assertEqual("", self.branches())

    def test_a_dirty_task_checkout_is_still_refused(self):
        self.publish()
        (self.wt / "stray").write_text("x\n")
        done = run_cli(self.wt)
        self.assertEqual(done.returncode, 2)
        self.assertIn("not clean", done.stderr)
        self.assertTrue(self.branches())


class TheCliIsDriven(unittest.TestCase):
    """``main`` as a subprocess from the task worktree — what §21e tells an actor to run.

    ``close_task`` was exercised in-process fourteen ways; the command line, its exit codes
    and what it prints were certified by nothing (retrospective § 9.3).
    """

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="legend-close-cli-")
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name) / "root"
        self.repo.mkdir()
        run(["init", "-q", "-b", "main"], self.repo)
        run(["config", "user.name", "close-test"], self.repo)
        run(["config", "user.email", "close@example.invalid"], self.repo)
        commit(self.repo, "base", "base")
        self.wt = Path(self.tmp.name) / "task space"
        run(["worktree", "add", "-b", "task/test", str(self.wt)], self.repo)
        commit(self.wt, "task", "completed task")
        self.tip = run(["rev-parse", "HEAD"], self.wt).strip()

    def test_dry_run_prints_the_sequence_and_changes_nothing(self):
        main_before = run(["rev-parse", "main"], self.repo)
        result = run_cli(self.wt, "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = result.stdout.splitlines()
        self.assertEqual(lines[-1], "DRY_RUN")
        self.assertEqual(len(lines), 4, "three git commands, then the verdict")
        self.assertTrue(all(line.startswith("git ") for line in lines[:3]), lines)
        self.assertEqual(main_before, run(["rev-parse", "main"], self.repo))
        self.assertEqual(self.tip, run(["rev-parse", "task/test"], self.repo).strip())

    def test_closure_lands_and_says_task_closed(self):
        result = run_cli(self.wt)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines()[-1], "TASK_CLOSED")
        run(["merge-base", "--is-ancestor", self.tip, "main"], self.repo)
        self.assertEqual("", run(["branch", "--list", "task/test"], self.repo).strip())
        self.assertEqual("", run(["branch", "--show-current"], self.wt).strip())

    def test_closure_prints_the_full_merged_object_id_before_the_verdict(self):
        result = run_cli(self.wt)
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = result.stdout.splitlines()
        self.assertEqual(lines[-1], "TASK_CLOSED")
        merged = [line for line in lines if line.startswith("MERGED_MAIN ")]
        self.assertEqual(len(merged), 1, lines)
        self.assertRegex(merged[0], r"^MERGED_MAIN [0-9a-f]{40}$")
        self.assertEqual(merged[0].split()[1], run(["rev-parse", "main"], self.repo).strip())

    def test_a_dry_run_prints_no_merged_id(self):
        self.assertNotIn("MERGED_MAIN", run_cli(self.wt, "--dry-run").stdout)

    def test_a_refusal_is_exit_2_with_the_reason_on_stderr(self):
        result = run_cli(self.repo)
        self.assertEqual(result.returncode, 2)
        self.assertTrue(result.stderr.startswith("task_close: "), result.stderr)
        self.assertEqual("", result.stdout)
        self.assertEqual(self.tip, run(["rev-parse", "task/test"], self.repo).strip())


class ARemoteFirstTaskBase(unittest.TestCase):
    """A task cut from `origin/main` (§21e hygiene, 2026-09-28): it lands, its branch is deleted,
    and the lander is told which unpublished commits on main are not theirs."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="legend-close-remote-")
        self.addCleanup(self.tmp.cleanup)
        base = Path(self.tmp.name)
        self.origin = base / "origin.git"
        run(["init", "-q", "--bare", "-b", "main", str(self.origin)], base)
        self.repo = base / "root"
        run(["clone", "-q", str(self.origin), str(self.repo)], base)
        run(["config", "user.name", "close-test"], self.repo)
        run(["config", "user.email", "close@example.invalid"], self.repo)
        commit(self.repo, "base", "base")
        run(["push", "-q", "-u", "origin", "main"], self.repo)
        commit(self.repo, "peer", "a peer's unpublished commit")
        self.wt = base / "task space"
        run(["worktree", "add", "--track", "-b", "task/remote", str(self.wt), "origin/main"],
            self.repo)
        run(["config", "user.name", "close-test"], self.wt)
        commit(self.wt, "task", "the task's own commit")
        self.tip = run(["rev-parse", "HEAD"], self.wt).strip()

    def test_a_branch_tracking_origin_main_is_deleted_after_landing(self):
        self.assertIn("origin/main", run(["branch", "-vv", "--list", "task/remote"], self.repo))
        result = run_cli(self.wt)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines()[-1], "TASK_CLOSED")
        run(["merge-base", "--is-ancestor", self.tip, "main"], self.repo)
        self.assertEqual("", run(["branch", "--list", "task/remote"], self.repo).strip())

    def test_the_push_note_names_only_the_commits_the_task_did_not_make(self):
        result = run_cli(self.wt, "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines()[-1], "DRY_RUN")
        self.assertIn("PUSH_NOTE", result.stderr)
        self.assertIn("a peer's unpublished commit", result.stderr)
        self.assertNotIn("the task's own commit", result.stderr)

    def test_the_note_is_last_in_a_merged_stream(self):
        """`task_close 2>&1 | tail -n` must still show it."""
        merged = subprocess.run([sys.executable, str(SCRIPT), "--dry-run"], cwd=self.wt,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                                timeout=120)
        self.assertEqual(merged.returncode, 0, merged.stdout)
        tail = merged.stdout.splitlines()[-2:]
        self.assertTrue(any("a peer's unpublished commit" in line for line in tail), tail)

    def test_the_note_counts_and_lists_several_foreign_commits_and_never_the_tasks_own(self):
        for index in (2, 3):
            commit(self.repo, f"peer{index}", f"peer commit number {index}")
        result = run_cli(self.wt, "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("publishes 3 commit(s) this task did not make", result.stderr)
        for subject in ("a peer's unpublished commit", "peer commit number 2",
                        "peer commit number 3"):
            self.assertIn(subject, result.stderr)
        self.assertNotIn("the task's own commit", result.stderr)
        # display abbreviates; identity does not: each listed commit resolves to one full ID
        for line in [l for l in result.stderr.splitlines() if l.startswith("  ")]:
            abbreviated = line.split()[0]
            full = run(["rev-parse", "--verify", abbreviated + "^{commit}"], self.repo).strip()
            self.assertRegex(full, r"^[0-9a-f]{40}$")

    def test_no_note_when_main_carries_nothing_foreign(self):
        run(["push", "-q", "origin", "main"], self.repo)
        run(["fetch", "-q", "origin"], self.repo)
        result = run_cli(self.wt, "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("PUSH_NOTE", result.stderr)


class GeneratedSurfaceFreshnessOnLanding(unittest.TestCase):
    """task_close verifies the generated surfaces on the MERGE RESULT before touching main.

    H0 (2026-09-24): an input landed without its regenerated surface and the surface stayed
    stale until the next batch commit. These pin the refusal, the stated-reason override, and
    that a regenerated landing passes — with a toy generator declared in place of the real map.
    """

    def setUp(self):
        from unittest import mock
        import candidate_tree_freshness as ctf
        import test_candidate_tree_freshness as fixture
        self.fixture = fixture
        self.tmp = tempfile.TemporaryDirectory(prefix="legend-close-fresh-")
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name) / "root"
        self.repo.mkdir()
        run(["init", "-q", "-b", "main"], self.repo)
        run(["config", "user.name", "close-test"], self.repo)
        run(["config", "user.email", "close@example.invalid"], self.repo)
        self.write(self.repo, "framework/scripts/toy_gen.py", fixture.TOY_GEN)
        self.write(self.repo, "framework/scripts/toy_helper.py", fixture.TOY_HELPER)
        self.write(self.repo, fixture.INPUT, "alpha\n")
        self.regenerate(self.repo)
        run(["add", "."], self.repo)
        run(["commit", "-q", "-m", "seed"], self.repo)
        self.wt = Path(self.tmp.name) / "task"
        run(["worktree", "add", "-q", "-b", "task/fresh", str(self.wt)], self.repo)
        patcher = mock.patch.dict(ctf.GENERATORS, fixture.TOY, clear=True)
        patcher.start()
        self.addCleanup(patcher.stop)

    @staticmethod
    def write(root: Path, relative: str, text: str) -> None:
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def regenerate(self, root: Path) -> None:
        subprocess.run([sys.executable, "framework/scripts/toy_gen.py", "--out",
                        self.fixture.SURFACE], cwd=root, check=True)

    def commit_input(self, regenerate: bool) -> str:
        self.write(self.wt, self.fixture.INPUT, "beta\n")
        if regenerate:
            self.regenerate(self.wt)
        run(["add", "."], self.wt)
        run(["commit", "-q", "-m", "input"], self.wt)
        return run(["rev-parse", "HEAD"], self.wt).strip()

    def test_a_stale_merge_result_lands_and_main_is_regenerated_alone(self):
        """N3 (2026-10-20): the task branch never regenerates the shared surfaces; main does."""
        tip = self.commit_input(regenerate=False)
        commands = tc.close_task(self.wt)
        self.assertIn("--regenerate", commands[-1])
        run(["merge-base", "--is-ancestor", tip, "main"], self.repo)
        self.assertEqual(f"repository: regenerate derived surfaces after landing task/fresh",
                         run(["log", "-1", "--format=%s", "main"], self.repo).strip())
        self.assertEqual([self.fixture.SURFACE],
                         run(["show", "--name-only", "--format=", "main"], self.repo).split())
        self.assertEqual("", run(["status", "--porcelain"], self.repo).strip())
        import candidate_tree_freshness as ctf
        self.assertEqual(0, ctf.evaluate(self.repo, mode="candidate", tip="main",
                                         base="main", run_all=True).exit_code)
        common = Path(run(["rev-parse", "--path-format=absolute", "--git-common-dir"],
                          self.repo).strip())
        self.assertFalse((common / "legend-task-close.lock").exists())

    def test_regenerate_on_main_is_one_command_and_idempotent(self):
        import candidate_tree_freshness as ctf
        self.write(self.repo, self.fixture.INPUT, "gamma\n")
        run(["commit", "-q", "-am", "input landed alone"], self.repo)
        self.assertEqual([self.fixture.SURFACE], ctf.regenerate_and_commit(self.repo))
        self.assertEqual([], ctf.regenerate_and_commit(self.repo))
        self.assertEqual("", run(["status", "--porcelain"], self.repo).strip())

    def test_the_dry_run_names_the_regeneration_and_changes_nothing(self):
        self.commit_input(regenerate=False)
        before = run(["rev-parse", "main"], self.repo)
        commands = tc.close_task(self.wt, dry_run=True)
        self.assertIn("--regenerate", commands[-1])
        self.assertEqual(before, run(["rev-parse", "main"], self.repo))

    def test_a_failed_regeneration_keeps_the_landing_and_says_so(self):
        from unittest import mock
        import candidate_tree_freshness as ctf
        tip = self.commit_input(regenerate=False)
        with mock.patch.object(ctf, "regenerate_and_commit",
                               side_effect=ctf.RegenerationError("toy failure")):
            with self.assertRaises(tc.LandedButNotRegenerated) as caught:
                tc.close_task(self.wt)
        self.assertIn("LANDED", str(caught.exception))
        run(["merge-base", "--is-ancestor", tip, "main"], self.repo)

    def test_a_stated_reason_lands_the_stale_candidate(self):
        tip = self.commit_input(regenerate=False)
        tc.close_task(self.wt, stale_because="test: the surface is regenerated by the next batch")
        run(["merge-base", "--is-ancestor", tip, "main"], self.repo)

    def test_a_regenerated_landing_passes(self):
        tip = self.commit_input(regenerate=True)
        tc.close_task(self.wt)
        run(["merge-base", "--is-ancestor", tip, "main"], self.repo)

    def test_an_unverifiable_merge_result_is_refused_and_main_is_untouched(self):
        from unittest import mock
        import candidate_tree_freshness as ctf
        self.commit_input(regenerate=False)
        before = run(["rev-parse", "main"], self.repo)
        broken = {k: ctf.Generator(inputs=g.inputs, check=("--no-such-flag",),
                                   regenerate=g.regenerate) for k, g in self.fixture.TOY.items()}
        with mock.patch.dict(ctf.GENERATORS, broken, clear=True):
            with self.assertRaises(tc.GitError) as caught:
                tc.close_task(self.wt, stale_because="   ")
        self.assertIn("unverifiable", str(caught.exception))
        self.assertEqual(before, run(["rev-parse", "main"], self.repo))


if __name__ == "__main__":
    unittest.main(verbosity=2)
