"""Exercise the shared link and recovery offline, without a live Codex profile."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import reader_guard as guard


class PublicationRevision(unittest.TestCase):
    def setUp(self):
        self.enterContext(patch.object(guard.subprocess, "run", return_value=subprocess.CompletedProcess([], 0)))
        self.git = self.enterContext(patch.object(guard, "git"))

    def test_manual_only_after_publication(self):
        self.git.side_effect = [b"head refs/heads/main", b"", b"framework/manuals/scientific_graph.md\0"]
        guard.verify_remote("pages")
        self.git.assert_any_call("merge-base", "--is-ancestor", "pages", "head")

    def test_rejects_other_changes_and_unrelated_history(self):
        self.git.side_effect = [b"head refs/heads/main", b"", b"framework/graph_curator/agent_access.py\0"]
        with self.assertRaisesRegex(RuntimeError, "differ"):
            guard.verify_remote("pages")
        self.git.side_effect = [b"head refs/heads/main", subprocess.CalledProcessError(1, "merge-base")]
        with self.assertRaises(subprocess.CalledProcessError):
            guard.verify_remote("pages")


class ReaderGuard(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.entry = root / "reader" / "agent_access.py"
        self.old = root / "old" / self.entry.name
        self.new = root / "new" / self.entry.name
        for package in (self.old, self.new):
            package.parent.mkdir()
            for name in guard.MODULES:
                (package.parent / name).write_text(package.parent.name)
        self.metadata = dict(revision="old", modules=guard.hashes(self.old))
        self.active = root / "activated.json"
        guard.save(self.active, self.metadata)
        self.enterContext(patch.multiple(guard, HERE=root, ENTRY=self.entry))
        guard.replace(self.old)
        for name in ("verify_configuration", "verify_edition", "premise_cases"):
            self.enterContext(patch.object(guard, name))
        self.enterContext(patch.object(guard.reader_checks, "cli"))
        self.enterContext(patch.object(guard, "public_revision", return_value="new"))
        self.enterContext(patch.object(guard, "stage", return_value=self.new))
        self.alert = self.enterContext(patch.object(guard, "notify"))
        self.probe = self.enterContext(patch.object(guard, "test"))
        self.pair = self.enterContext(patch.object(guard, "prepare_pair", return_value={
            "current": "new", "previous": "old", "digests": {}}))
        self.manifest = root / "editions/active.json"
        self.manifest.parent.mkdir()
        guard.save(self.manifest, {"current": "old"})

    def test_failed_switch_restores_package_and_alerts_once(self):
        self.probe.side_effect = [None, RuntimeError("after switch")] * 2
        with patch.object(guard.traceback, "print_exc"):
            for _ in range(2):
                with self.assertRaises(guard.RolledBack):
                    guard.run()
                self.assertEqual(self.entry.resolve(), self.old)
                self.assertEqual(json.loads(self.manifest.read_bytes()), {"current": "old"})
                self.assertEqual(json.loads(self.active.read_text()), self.metadata)
        self.alert.assert_called_once()

    def test_successful_switch_is_silent_and_not_repeated(self):
        guard.run()
        guard.run()
        self.assertEqual(self.entry.resolve(), self.new)
        self.assertEqual(self.probe.call_count, 2)
        self.alert.assert_not_called()

    def test_data_only_update_restores_pair_if_acceptance_fails(self):
        guard.stage.return_value = self.old
        self.probe.side_effect = RuntimeError("comparison failed")
        with self.assertRaises(guard.RolledBack):
            guard.check_reader("new")
        self.assertEqual(json.loads(self.manifest.read_bytes()), {"current": "old"})
        self.assertEqual(self.entry.resolve(), self.old)

    def test_interrupted_switch_recovers_before_next_check(self):
        guard.save(guard.HERE / "guard-pending.json", dict(
            old=str(self.old), candidate=str(self.new), metadata=self.metadata))
        guard.replace(self.new)
        with patch.object(guard.traceback, "print_exc"), self.assertRaises(guard.RolledBack):
            guard.run()
        self.assertEqual(self.entry.resolve(), self.old)
        self.probe.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
