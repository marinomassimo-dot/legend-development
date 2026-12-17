#!/usr/bin/env python3
"""The aggregate release verdict must disclose skipped verification."""
from __future__ import annotations

import contextlib
import importlib.util
import io
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RUNNER_PATH = ROOT / "scripts/run_release_regressions.py"
SPEC = importlib.util.spec_from_file_location("release_runner", RUNNER_PATH)
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)
PROTOCOL_TEST = "disease-models/wwox/analysis/scripts/test_dismech_independent_protocol.py"


class EveryTestSuiteIsActuallyRun(unittest.TestCase):
    """🔴 A suite nobody runs is not a suite, and the inventory is hand-maintained.

    `TESTS` in the runner is a literal tuple, so a new file is only verified if its author
    remembers to register it. Two did not: `test_dossier_quote_audit.py` and
    `test_reading_state.py` were both written, both green, and neither was in the release
    battery — which reported PASS over 57 targets while ignoring them.

    `test_release_surface.py` already checks a convention on new script files (the executable
    bit) and caught a missing one the same day it shipped. It just checks the wrong level:
    whether the file looks right, not whether anything runs it. Same defence, next site — the
    uneven-application failure this repository keeps finding in itself.
    """

    # Since 2026-09-06 the runner discovers suites itself (`discover_tests`), so "every
    # tracked test file is in TESTS" holds by construction and a test restating it with the
    # same `git ls-files` call could never fail (blind review finding 4). What can still
    # go wrong is now asserted instead: an exclusion that names nothing on disk, a priority
    # entry that no longer exists, and a battery that is not exactly discovery minus the
    # recorded exclusions.

    def test_the_battery_is_discovery_minus_recorded_exclusions(self) -> None:
        discovered = set(runner.discover_tests(ROOT))
        expected = (set(runner.PRIORITY_TESTS) | discovered) - set(runner.NOT_RUN_BY_DESIGN)
        self.assertEqual(expected, set(runner.TESTS))
        for path, reason in runner.NOT_RUN_BY_DESIGN.items():
            with self.subTest(excluded=path):
                self.assertTrue((ROOT / path).is_file(), "an exclusion must name a real suite")
                self.assertTrue(reason.strip(), "an exclusion must carry its reason")
                self.assertNotIn(path, runner.TESTS)

    def test_an_exclusion_actually_removes_the_suite(self) -> None:
        """Positive control for the mechanism the test above relies on."""
        self.assertEqual(("a.py", "b.py"),
                         runner.battery(("a.py",), ("b.py", "c.py"), {"c.py": "why"}))
        self.assertEqual(("b.py",),
                         runner.battery(("a.py",), ("a.py", "b.py"), {"a.py": "priority too"}))

    def test_the_runner_names_no_file_that_is_gone(self) -> None:
        """The other direction: a target that no longer exists would fail loudly, but a
        target renamed to something already covered would quietly shrink the battery."""
        absent = sorted(name for name in runner.TESTS if not (ROOT / name).is_file())
        self.assertEqual(absent, [], "TESTS names files that do not exist")


class VerdictFormattingTests(unittest.TestCase):
    def test_discovery_includes_untracked_suites_and_excludes_ignored_suites(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            (root / "test_new.py").write_text("pass\n")
            (root / "test_ignored.py").write_text("pass\n")
            (root / ".gitignore").write_text("test_ignored.py\n")
            self.assertEqual(("test_new.py",), runner.discover_tests(root))

    def test_archive_discovery_prunes_nested_checkouts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "test_source.py").write_text("pass\n")
            peer = root / "peer"
            peer.mkdir()
            (peer / ".git").write_text("gitdir: elsewhere")
            (peer / "test_peer.py").write_text("pass\n")
            self.assertEqual(("test_source.py",), runner.discover_tests(root))

    def test_plain_pass_requires_zero_skips(self) -> None:
        self.assertEqual(runner.format_success_verdict(40, []),
                         ["REGRESSION VERDICT: PASS (40 targets)"])

    def test_skips_are_counted_and_named(self) -> None:
        lines = runner.format_success_verdict(
            40, [(PROTOCOL_TEST, "Git object database absent")])
        self.assertEqual(lines[0],
                         "REGRESSION VERDICT: PASS WITH SKIPS (40 targets, 1 skipped)")
        self.assertIn("Git object database absent", lines[1])

    def test_timing_summary_ranks_the_slowest_and_sums_the_battery(self) -> None:
        lines = runner.format_timing_summary(
            [("a.py", 1.0), ("b.py", 30.0), ("c.py", 2.5)], top=2)
        self.assertEqual(lines[0], "SUITE TIME: 33.5s over 3 suite(s); slowest 2:")
        self.assertEqual([line.split()[-1] for line in lines[1:]], ["b.py", "c.py"])
        self.assertEqual(runner.format_timing_summary([]), [])

    def test_the_failed_suite_annotation_names_every_one_in_one_line(self) -> None:
        failed = [f"scripts/test_{i:02d}.py" for i in range(14)]
        self.assertEqual(runner.format_failed_annotation(failed, {}), [])
        self.assertEqual(runner.format_failed_annotation([], {"GITHUB_ACTIONS": "true"}), [])
        line, = runner.format_failed_annotation(failed + failed[:2], {"GITHUB_ACTIONS": "true"})
        self.assertTrue(line.startswith("::notice title=failed suites::14 failed; "))
        self.assertTrue(all(name in line for name in failed))

    def test_every_failed_test_is_named_in_one_line_from_real_unittest_output(self) -> None:
        program = ("import unittest\n"
                   "class A(unittest.TestCase):\n"
                   "    def test_fails(self): self.fail('FAIL: not a header')\n"
                   "    def test_errors(self): raise ValueError('x')\n"
                   "    def test_passes(self): pass\n"
                   "    def test_sub(self):\n"
                   "        for i in (1, 2):\n"
                   "            with self.subTest(i=i): self.fail('no')\n"
                   "class B(unittest.TestCase):\n"
                   "    @classmethod\n"
                   "    def setUpClass(cls): raise RuntimeError('setup')\n"
                   "    def test_never(self): pass\n"
                   "unittest.main()\n")
        output = subprocess.run([sys.executable, "-c", program], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True).stdout
        names = runner.extract_failed_tests(output)
        self.assertEqual(sorted(set(names)), ["A.test_errors", "A.test_fails", "A.test_sub", "B.setUpClass"])
        pairs = [("scripts/test_a.py", name) for name in names]
        self.assertEqual(runner.format_failed_tests_annotation(pairs, {}), [])
        line, = runner.format_failed_tests_annotation(pairs, {"GITHUB_ACTIONS": "true"})
        self.assertTrue(line.startswith("::notice title=failed tests::4 failed; test_a.py::"))
        short, = runner.format_failed_tests_annotation(pairs, {"GITHUB_ACTIONS": "true"}, limit=1)
        self.assertIn("4 failed, first 1 named; ", short)

    def test_the_timing_annotation_is_one_line_and_only_inside_actions(self) -> None:
        durations = [("a.py", 1.0), ("b.py", 30.4), ("c.py", 2.5)]
        self.assertEqual(runner.format_timing_annotation(durations, {}), [])
        self.assertEqual(runner.format_timing_annotation([], {"GITHUB_ACTIONS": "true"}), [])
        self.assertEqual(runner.format_timing_annotation(durations, {"GITHUB_ACTIONS": "true"}, top=2),
                         ["::notice title=suite time::total 34s over 3 suite(s); 30s b.py; 2s c.py"])

    def test_timing_lines_cannot_be_read_as_failures(self) -> None:
        """`integration_matrix.failing_suites` reads `- <suite>: exit N` lines as failures."""
        lines = runner.format_timing_summary([("x.py", 1.0)])
        self.assertFalse([line for line in lines if line.startswith("- ")])

    def test_unittest_skip_reason_is_parsed(self) -> None:
        output = (
            "test_anchor (...) ... skipped 'Git object database absent; verification unavailable'\n"
            "OK (skipped=1)\n")
        self.assertEqual(runner.extract_skip_reasons(output),
                         ["Git object database absent; verification unavailable"])


class ExitCodeMatchesTheVerdict(unittest.TestCase):
    """🔴 The exit code is the verdict an automation reads; it must agree with the printed one.

    On 2026-09-14 the runner was reported as printing `REGRESSION VERDICT: FAIL` and exiting 0.
    Measured without a pipe it exits 1: the report had read `$?` after `| tail`, which is
    tail's status. The runner was right; nothing pinned that it stays right. These cases run
    the real runner as a subprocess, in a scratch tree with no git, over synthetic suites, and
    read its own exit status. A declared skip must keep exiting 0: an environmental skip that
    turned red would train readers to ignore red.
    """

    def run_runner(self, suites: dict[str, str]) -> subprocess.CompletedProcess:
        with tempfile.TemporaryDirectory(prefix="legend-runner-exit-") as temporary:
            root = Path(temporary)
            (root / "scripts").mkdir()
            shutil.copy2(RUNNER_PATH, root / "scripts" / RUNNER_PATH.name)
            for name, body in suites.items():
                (root / name).write_text(body, encoding="utf-8")
            return subprocess.run(
                [sys.executable, "scripts/run_release_regressions.py",
                 *[arg for name in suites for arg in ("--only", name)]],
                cwd=root, capture_output=True, text=True)

    def test_a_failing_suite_exits_non_zero_and_says_fail(self) -> None:
        done = self.run_runner({"test_fails.py": "raise SystemExit(1)\n",
                                "test_passes.py": "print('ok')\n"})
        self.assertNotEqual(0, done.returncode, done.stdout + done.stderr)
        self.assertIn("REGRESSION VERDICT: FAIL", done.stderr)
        self.assertIn("test_fails.py: exit 1", done.stderr)

    def test_expected_but_nothing_ran_is_not_a_pass_and_an_import_error_is_a_startup_error(self) -> None:
        """🔴 A test file silently emptied exited 0 and the battery said PASS (IT15)."""
        cases = {
            "test_emptied.py": ("", "ZERO_TESTS"),
            "test_no_cases.py": ("import unittest\nunittest.main()\n", "ZERO_TESTS"),
            "test_bad_import.py": ("import no_such_module_for_this_test\n", "STARTUP_ERROR"),
        }
        for name, (body, status) in cases.items():
            with self.subTest(name=name):
                done = self.run_runner({name: body, "test_real.py": "print('ok')\n"})
                self.assertNotEqual(0, done.returncode, done.stdout + done.stderr)
                self.assertIn(f"{name}: exit", done.stderr)
                self.assertIn(f"({status})", done.stderr)
        self.assertEqual("EXECUTED", runner.classify_suite(0, "Ran 2 tests in 0.1s\n\nOK\n"))
        self.assertEqual("EXECUTED_WITH_SKIPS", runner.classify_suite(
            0, "x ... skipped 'why'\nRan 1 test in 0.1s\n\nOK (skipped=1)\n"))

    def test_a_passing_battery_exits_zero_and_says_pass(self) -> None:
        done = self.run_runner({"test_passes.py": "print('ok')\n"})
        self.assertEqual(0, done.returncode, done.stdout + done.stderr)
        self.assertIn("REGRESSION VERDICT: PASS (1 targets)", done.stdout)

    def test_a_declared_skip_exits_zero_and_is_named(self) -> None:
        skipping = ("import unittest\n"
                    "class T(unittest.TestCase):\n"
                    "    @unittest.skip('local corpus absent')\n"
                    "    def test_x(self):\n"
                    "        pass\n"
                    "unittest.main(verbosity=2)\n")
        done = self.run_runner({"test_skips.py": skipping})
        self.assertEqual(0, done.returncode, done.stdout + done.stderr)
        self.assertIn("REGRESSION VERDICT: PASS WITH SKIPS", done.stdout)
        self.assertIn("local corpus absent", done.stdout)

    def test_a_failure_beside_a_skip_still_exits_non_zero(self) -> None:
        skipping = ("import unittest\n"
                    "class T(unittest.TestCase):\n"
                    "    @unittest.skip('local corpus absent')\n"
                    "    def test_x(self):\n"
                    "        pass\n"
                    "unittest.main(verbosity=2)\n")
        done = self.run_runner({"test_skips.py": skipping,
                                "test_fails.py": "raise SystemExit(1)\n"})
        self.assertNotEqual(0, done.returncode, done.stdout + done.stderr)


class ParallelSwitchTests(unittest.TestCase):
    """`--jobs` is opt-in: it must run every selected suite once, keep the verdict, and leave the serial run as the default."""

    WAIT_FOR_PEER = ("import pathlib, sys, time\n"
                     "pathlib.Path('{me}').write_text('up')\n"
                     "end = time.time() + {seconds}\n"
                     "while not pathlib.Path('{peer}').exists():\n"
                     "    if time.time() > end:\n"
                     "        sys.exit('no peer ran beside this suite')\n"
                     "    time.sleep(0.02)\n"
                     "print('ok')\n")

    def run_runner(self, suites, *extra, env_jobs=None):
        with tempfile.TemporaryDirectory(prefix="legend-runner-jobs-") as temporary:
            root = Path(temporary)
            (root / "scripts").mkdir()
            shutil.copy2(RUNNER_PATH, root / "scripts" / RUNNER_PATH.name)
            for name, body in suites.items():
                (root / name).write_text(body, encoding="utf-8")
            env = {k: v for k, v in os.environ.items() if k != "LEGEND_REGRESSION_JOBS"}
            if env_jobs is not None:
                env["LEGEND_REGRESSION_JOBS"] = env_jobs
            return subprocess.run(
                [sys.executable, "scripts/run_release_regressions.py", *extra,
                 *[arg for name in suites for arg in ("--only", name)]],
                cwd=root, capture_output=True, text=True, env=env, timeout=120)

    def pair(self, seconds):
        return {"test_a.py": self.WAIT_FOR_PEER.format(me="a.up", peer="b.up", seconds=seconds),
                "test_b.py": self.WAIT_FOR_PEER.format(me="b.up", peer="a.up", seconds=seconds)}

    def test_two_workers_run_suites_beside_each_other_by_flag_and_by_environment(self):
        for extra, env_jobs in ((("--jobs", "2"), None), ((), "2")):
            done = self.run_runner(self.pair(60), *extra, env_jobs=env_jobs)
            self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
            self.assertIn("PARALLEL 2 suite(s) on 2 workers, then 0 alone", done.stdout)
            self.assertEqual(done.stdout.count("TIME test_"), 2)

    def test_the_default_is_serial(self):
        done = self.run_runner(self.pair(1))
        self.assertNotEqual(done.returncode, 0, done.stdout)
        self.assertNotIn("PARALLEL", done.stdout)

    def test_a_failure_in_the_parallel_phase_fails_the_run_and_every_suite_still_runs(self):
        done = self.run_runner({"test_fails.py": "raise SystemExit(1)\n", "test_passes.py": "print('ok')\n",
                                "test_emptied.py": ""}, "--jobs", "2")
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn("test_fails.py: exit 1", done.stderr)
        self.assertIn("test_emptied.py: exit 0 (ZERO_TESTS)", done.stderr)
        self.assertEqual(done.stdout.count("TIME test_"), 3)

    def test_a_job_count_that_is_not_a_positive_integer_is_an_error(self):
        for bad in ("0", "four"):
            done = self.run_runner({"test_passes.py": "print('ok')\n"}, env_jobs=bad)
            self.assertEqual(done.returncode, 2, done.stdout + done.stderr)
            self.assertNotIn("RUN ", done.stdout)

    def test_every_selected_suite_is_planned_exactly_once_and_the_alone_list_names_real_suites(self):
        shared, alone = runner.plan_parallel(runner.TESTS, runner.RUN_ALONE)
        self.assertEqual(sorted(shared + alone), sorted(runner.TESTS))
        self.assertEqual(sorted(set(runner.RUN_ALONE) - set(runner.TESTS)), [])
        shared, alone = runner.plan_parallel(("x.py", "framework/scripts/test_repurposing_view.py", "y.py"), {"y.py": "why"})
        self.assertEqual((shared, alone), (["framework/scripts/test_repurposing_view.py", "x.py"], ["y.py"]))


class ArchiveVerdictIntegrationTests(unittest.TestCase):
    def test_archive_runner_qualifies_git_anchor_skip(self) -> None:
        with tempfile.TemporaryDirectory(prefix="legend-runner-archive-") as temporary:
            archive_root = Path(temporary) / "archive"
            archive_root.mkdir()
            git_available = subprocess.run(
                ["git", "rev-parse", "--is-inside-work-tree"], cwd=ROOT,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
            if git_available:
                completed = subprocess.run(
                    ["git", "archive", "HEAD"], cwd=ROOT, check=True,
                    capture_output=True)
                with tarfile.open(fileobj=io.BytesIO(completed.stdout), mode="r:") as archive:
                    archive.extractall(archive_root)
            else:
                # We are already running from a legitimate source archive. Copy its
                # complete public surface, preserving the no-.git condition and avoiding
                # a second, hand-maintained approximation of protocol dependencies.
                shutil.copytree(ROOT, archive_root, dirs_exist_ok=True)

            result = subprocess.run(
                [sys.executable, "scripts/run_release_regressions.py",
                 "--only", PROTOCOL_TEST], cwd=archive_root,
                capture_output=True, text=True)
        combined = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, combined)
        # The property under test is that a git-anchored verification which cannot run is
        # REPORTED as unrun, not folded into a clean PASS. How MANY such tests exist is
        # incidental and grows every time another check learns to fail closed without a git
        # object database — which is the desirable direction. Pinning "1 skipped" made that
        # improvement look like a regression: adding the sealed-blob skip to
        # `test_two_file_reseal_disagrees_with_pinned_git_tree` turned this red while the
        # runner was doing exactly what it should.
        self.assertIn("REGRESSION VERDICT: PASS WITH SKIPS (1 targets,", combined)
        self.assertIn("Git object database absent", combined)
        self.assertNotIn("REGRESSION VERDICT: PASS (1 targets)", combined)


class EverySuiteCanBeAskedWhyItSkipped(unittest.TestCase):
    """🔴 A SKIP WHOSE REASON THE VERDICT CANNOT PRINT IS A SILENT PASS WEARING A LABEL.

    `extract_skip_reasons` parses `... skipped 'reason'`, which unittest emits only at
    `verbosity=2`. A suite invoked as a bare `unittest.main()` reports its skips as `s` and the
    verdict prints `reason unavailable` — which is the whole guarantee ("skipped, never passed")
    reduced to a number. Thirteen of the inventory's suites were in that state on 2026-09-18,
    including two this session had just taught to skip.

    Discovered, not listed: the population is the release inventory itself, so the next suite
    added fails this until it can say why it skipped.
    """

    @staticmethod
    def _verbosity(path: Path) -> str | None:
        """PARSED, NOT GREPPED — and the first cut of this check proves why.

        A substring scan for `unittest.main()` reported THIS file, whose docstring and failure
        message both quote the pattern they are about. A check that reads prose as code is the
        defect `artifact_index.py` rule 3 and `test_record_conventions.py` were each written
        against. Returns "bare", "verbose", or None when the file has no such call at all.
        """
        import ast
        try:
            tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
        except SyntaxError:                   # not our business here; other suites own that
            return None
        # 🔴 ONLY `unittest.main`, AND THE NARROWING WAS FORCED BY FIVE FALSE POSITIVES. The
        # first cut also matched a bare `main()`, so five suites with their OWN `main()` — one
        # of which does not import unittest at all and prints its own PASS/FAIL lines — were
        # told to add a `verbosity` argument to a function that has no such parameter. A suite
        # that emits no unittest skips has nothing to disclose and is not this check's business.
        imported = {alias.asname or alias.name
                    for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)
                    and node.module == "unittest" for alias in node.names}
        found = None
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            target = node.func
            if isinstance(target, ast.Attribute):
                if not (isinstance(target.value, ast.Name)
                        and target.value.id == "unittest" and target.attr == "main"):
                    continue
            elif isinstance(target, ast.Name):
                if target.id not in imported or "main" not in imported:
                    continue
            else:
                continue
            if any(keyword.arg == "verbosity" for keyword in node.keywords):
                return "verbose"
            found = "bare"
        return found

    @staticmethod
    def _tests_that_never_run(path: Path) -> bool:
        """True when the file defines unittest cases but has no `if __name__ == "__main__"` block and no `unittest.main` call.

        The battery runs every suite as a script (`python3 <file>`): such a file prints nothing, exits 0 and is read as ZERO_TESTS, which fails the release gate. A local run of the same
        file by discovery passes, and no landing ran it as a script (2026-12-17, run #4051: .claude/skills/legend-gene-compass/scripts/test_isoforms.py)."""
        import ast
        try:
            tree = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
        except SyntaxError:
            return False
        cases = any(isinstance(node, ast.ClassDef) and any(
            (isinstance(base, ast.Attribute) and base.attr.endswith("TestCase")) or (isinstance(base, ast.Name) and base.id.endswith("TestCase"))
            for base in node.bases) for node in ast.walk(tree))
        guarded = any(isinstance(node, ast.If) and isinstance(node.test, ast.Compare) and isinstance(node.test.left, ast.Name) and node.test.left.id == "__name__"
                      for node in ast.walk(tree))
        return cases and not guarded and EverySuiteCanBeAskedWhyItSkipped._verbosity(path) is None

    def test_no_inventory_suite_defines_cases_that_a_script_run_would_not_execute(self) -> None:
        import run_release_regressions as runner
        silent = [relative for relative in runner.TESTS
                  if (runner.ROOT / relative).is_file() and self._tests_that_never_run(runner.ROOT / relative)]
        self.assertFalse(silent, "these suites define unittest cases but have no `if __name__ == \"__main__\": unittest.main(verbosity=2)`, so the battery, which runs each file as a "
                                 "script, executes zero tests and fails the release gate (ZERO_TESTS):\n  " + "\n  ".join(silent))

    def test_that_check_tells_the_cases_without_a_runner_from_the_others(self) -> None:
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            for name, body, expected in (
                    ("silent.py", "import unittest\n\nclass T(unittest.TestCase):\n    def test_a(self):\n        pass\n", True),
                    ("guarded.py", "import unittest\n\nclass T(unittest.TestCase):\n    def test_a(self):\n        pass\n\nif __name__ == '__main__':\n    unittest.main(verbosity=2)\n", False),
                    ("called.py", "import unittest\n\nclass T(unittest.TestCase):\n    pass\nunittest.main(verbosity=2)\n", False),
                    ("plain.py", "def main():\n    return 0\nraise SystemExit(main())\n", False)):
                path = Path(tmp) / name
                path.write_text(body, encoding="utf-8")
                self.assertEqual(expected, self._tests_that_never_run(path), name)

    def test_no_inventory_suite_hides_its_skip_reasons(self) -> None:
        import run_release_regressions as runner
        bare = [relative for relative in runner.TESTS
                if (runner.ROOT / relative).is_file()
                and self._verbosity(runner.ROOT / relative) == "bare"]
        self.assertFalse(bare, "these suites call unittest.main() without verbosity=2, so a "
                               "skip of theirs reaches the release verdict with no reason "
                               "attached:\n  " + "\n  ".join(bare))

    def test_the_check_is_not_vacuous(self) -> None:
        """Three things, because each could make the case above pass while proving nothing."""
        import run_release_regressions as runner
        self.assertGreater(len(runner.TESTS), 50, "the inventory must be non-trivial")
        # the parser really does tell the two forms apart
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            bare = Path(tmp) / "bare.py"
            bare.write_text("import unittest\nunittest.main()\n", encoding="utf-8")
            verbose = Path(tmp) / "verbose.py"
            verbose.write_text("import unittest\nunittest.main(verbosity=2)\n", encoding="utf-8")
            prose = Path(tmp) / "prose.py"
            prose.write_text('"""a docstring naming unittest.main() and nothing else"""\n',
                             encoding="utf-8")
            own = Path(tmp) / "own.py"
            own.write_text("def main():\n    return 0\nraise SystemExit(main())\n",
                           encoding="utf-8")
            self.assertEqual("bare", self._verbosity(bare))
            self.assertEqual("verbose", self._verbosity(verbose))
            self.assertIsNone(self._verbosity(prose), "prose about the call is not the call")
            self.assertIsNone(self._verbosity(own),
                              "a suite's own main() is not unittest's, and has no verbosity")
        # and the runner keeps an unattributable skip rather than dropping it — stronger than
        # this check assumed on its first cut, and the reason the folded count can be trusted
        self.assertEqual(["reason unavailable"],
                         runner.extract_skip_reasons("s\n\nOK (skipped=1)\n"))
        self.assertEqual(["because"],
                         runner.extract_skip_reasons("test_x (M.C) ... skipped 'because'\n"))


class TheRunAnnouncesItsIdentity(unittest.TestCase):
    """🔴 A run a session cannot name is a run it stops with `pkill -f`.

    Measured 2026-09-28: `pkill -f run_release_regressions.py` killed a PEER's battery, because
    the pattern matches every session's on a shared checkout and the runner announced nothing.
    `framework/scripts/process_wait.py` already owns "name matching is not identity", so no second
    mechanism is added — the banner speaks that tool's `PID:START` format and `--pid-file` writes
    it where that tool reads it.
    """

    def test_the_identity_is_this_process_in_process_wait_s_own_format(self) -> None:
        sys.path.insert(0, str(ROOT / "framework" / "scripts"))
        import process_wait  # noqa: PLC0415

        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            identity = runner.announce_identity(None)
        pid, start = process_wait.parse_identity(identity)
        self.assertEqual(pid, os.getpid())
        self.assertEqual(start, process_wait.start_ticks(os.getpid()),
                         "PID alone is not identity: a recycled PID is a different process")
        printed = buffer.getvalue()
        self.assertIn(identity, printed)
        self.assertIn("pkill -f run_release_regressions.py", printed,
                      "the banner must name the trap, or it only names the PID")

    def test_the_pid_file_is_written_where_process_wait_reads_it(self) -> None:
        sys.path.insert(0, str(ROOT / "framework" / "scripts"))
        import process_wait  # noqa: PLC0415

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nested" / "battery.pid"
            with contextlib.redirect_stdout(io.StringIO()):
                identity = runner.announce_identity(str(path))
            self.assertEqual(path.read_text(encoding="utf-8").strip(), identity)
            self.assertEqual(process_wait.parse_identity(path.read_text(encoding="utf-8")),
                             (os.getpid(), process_wait.start_ticks(os.getpid())))


if __name__ == "__main__":
    unittest.main(verbosity=2)
