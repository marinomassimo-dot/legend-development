"""Private temporary fixtures only. No queue, scientific edits or real receipts."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

import sinapsi_start as reader


class Start(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        (self.home / ".lock").touch()
        self.day = "2026-12-31"
        self.folder = self.home / "riscontri" / self.day
        self.folder.mkdir(parents=True)
        self.original = self.home / "storico" / (self.day + "-prima-dei-riscontri.md")
        self.original.parent.mkdir()
        self.original.write_text("testo originale")
        self.note = self.folder / "ritorno-001.md"
        self.note.write_text("### 31 dicembre · R1 · nota successiva")
        self.latest = self.home / "latest.md"
        self.publish(self.day, "testo originale\n" + reader.SECTION + "\nnota successiva")

    def publish(self, date, content):
        path = self.home / (date + ".md")
        path.write_text(content)
        self.latest.unlink(missing_ok=True)
        self.latest.symlink_to(path.name)

    def invoke(self, *args, code=0):
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream), contextlib.redirect_stderr(stream):
            self.assertEqual(reader.main(list(args), self.home), code, stream.getvalue())
        return stream.getvalue()

    def status(self, who):
        return json.loads(self.invoke(who, "--status"))

    def record(self, who, item, code=0):
        return self.invoke(who, "--record", item, "--task", "LL4-example", "--round", "4",
                           "--before", "ipotesi iniziale", "--after", "scelta motivata",
                           "--test", "risultato contrario", code=code)

    def test_separate_reaction_and_synthesis(self):
        first, second = self.status("LA")
        self.assertEqual(first, "SINAPSI-20261231-E-LA")
        self.assertEqual(second, "SINAPSI-20261231-R1-LA")
        self.assertIn("testo originale", self.invoke("LA"))
        self.assertNotIn("nota successiva", self.invoke("LA"))
        self.assertFalse((self.folder / "avvio").exists())
        self.record("LA", second, code=2)
        self.record("SL", first, code=2)
        self.invoke("LA", "--record", first, code=2)
        self.assertIn("nota successiva", self.record("LA", first))
        self.record("LA", first, code=2)
        self.assertEqual(self.status("LA"), [second])
        self.assertEqual(len(self.status("KE")), 2)
        self.record("LA", second)
        self.assertEqual(self.status("LA"), [])

    def test_new_day_and_late_revision(self):
        for key in self.status("SL"):
            self.record("SL", key)
        self.publish("2027-01-01", "nuovo rapporto")
        (self.folder / "ritorno-002.md").write_text("### 31 dicembre · R2 · aggiornamento")
        self.assertEqual(self.status("SL"), ["SINAPSI-20261231-R2-SL", "SINAPSI-20270101-E-SL"])
        self.assertEqual(len(self.status("LA")), 4)

    def test_old_edition_without_note_keeps_only_expected_reader(self):
        self.note.unlink()
        (self.folder / "avvio").mkdir()
        (self.folder / "avvio/attesi.json").write_text('["LA"]')
        self.publish("2027-01-01", "nuovo rapporto")
        self.assertEqual(self.status("LA")[0], "SINAPSI-20261231-E-LA")
        self.assertEqual(self.status("KE"), ["SINAPSI-20270101-E-KE"])

    def test_missing_original_never_exposes_interpretation(self):
        self.original.unlink()
        self.assertNotIn("nota successiva", self.invoke("LA", code=2))


if __name__ == "__main__":
    unittest.main(verbosity=2)
