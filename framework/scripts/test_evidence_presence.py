#!/usr/bin/env python3
"""Tests for evidence_presence.py.

Each test is a distinction the tool would be useless without. In particular the third and
fourth: **absent and mismatched must never collapse into one state**, because the recovery
differs completely — absence is re-acquired, a mismatch invalidates every locator drawn from
those bytes. The measurement that motivated the tool found 21 artifacts absent and, once
re-acquired, 21 matching; a tool that reported only "problem/no problem" would have said the
same word about both situations.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "evidence_presence.py"


class EvidencePresenceTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    # helpers -----------------------------------------------------------------
    def run_tool(self, root: Path, *extra: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(root), *extra],
            capture_output=True,
            text=True,
        )

    def fixture(self, *, body: bytes = b"hello evidence", declared: str | None = None,
                write_file: bool = True) -> Path:
        root = self.tmp / "repo"
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        man = root / "disease-models" / "wwox" / "research" / "deepdive_manifests"
        man.mkdir(parents=True)
        art = root / "files" / "fulltext"
        art.mkdir(parents=True)
        if write_file:
            (art / "a.xml").write_bytes(body)
        digest = declared if declared is not None else hashlib.sha256(body).hexdigest()
        (man / "PMID111.json").write_text(
            json.dumps(
                {
                    "schema_version": 2,
                    "pmid": "111",
                    "source_artifacts": [
                        {"path": "files/fulltext/a.xml", "sha256": digest, "kind": "article_text"}
                    ],
                }
            ),
            encoding="utf-8",
        )
        return root

    # tests -------------------------------------------------------------------
    def test_present_and_matching_reports_complete(self):
        r = self.run_tool(self.fixture())
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("VERDICT: COMPLETE", r.stdout)
        self.assertIn("present: 1", r.stdout)

    def test_absent_is_reported_and_is_not_an_error(self):
        """A fresh checkout carries no evidence. Normal, and never an exit status."""
        r = self.run_tool(self.fixture(write_file=False), "--fail-on-mismatch")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("NO LOCAL EVIDENCE", r.stdout)
        self.assertIn("absent: 1", r.stdout)

    def write_notes(self, root: Path, *rows: str) -> None:
        header = "pmid\tdeclared_path\tdeclared_sha256\tkind\treplacement_path\treplacement_sha256\treceipt_id\tnoted_on\tnote\n"
        (root / "disease-models" / "wwox" / "research" / "evidence_artifact_notes.tsv").write_text(
            header + "".join(r + "\n" for r in rows), encoding="utf-8")

    def test_a_note_explains_an_absent_artefact_and_changes_no_state(self):
        digest = hashlib.sha256(b"lost").hexdigest()
        root = self.fixture(declared=digest, write_file=False)
        self.write_notes(root, f"111\tfiles/fulltext/a.xml\t{digest}\tREPLACED\tfiles/fulltext/b.xml\t{'0' * 64}\tFTR-X-02\t2026-11-28\t")
        text = self.run_tool(root)
        self.assertIn("ABSENT: files/fulltext/a.xml", text.stdout)
        self.assertIn("REPLACED by files/fulltext/b.xml (FTR-X-02, 2026-11-28)", text.stdout)
        self.assertIn("absent: 1", text.stdout)
        row = json.loads(self.run_tool(root, "--json").stdout.splitlines()[0])["artifacts"][0]
        self.assertEqual((row["state"], row["note"]["kind"]), ("ABSENT", "REPLACED"))
        self.assertEqual(self.run_tool(root, "--fail-on-mismatch").returncode, 0)

    def test_not_held_note_carries_its_text(self):
        digest = hashlib.sha256(b"lost").hexdigest()
        root = self.fixture(declared=digest, write_file=False)
        self.write_notes(root, f"111\tfiles/fulltext/a.xml\t{digest}\tNOT_HELD\t\t\t\t2026-11-28\tdigest search of five folders found nothing")
        self.assertIn("NOT_HELD (2026-11-28): digest search of five folders found nothing", self.run_tool(root).stdout)

    def test_a_stale_or_unknown_note_is_ignored_and_a_present_artefact_gets_none(self):
        digest = hashlib.sha256(b"lost").hexdigest()
        root = self.fixture(declared=digest, write_file=False)
        self.write_notes(root,
                         f"111\tfiles/fulltext/a.xml\t{'f' * 64}\tNOT_HELD\t\t\t\t2026-11-28\tstale: other bytes declared",
                         f"111\tfiles/fulltext/a.xml\t{digest}\tWHATEVER\t\t\t\t2026-11-28\tunknown kind")
        self.assertNotIn("note:", self.run_tool(root).stdout)

    def test_a_present_artefact_gets_no_note(self):
        root = self.fixture()
        digest = hashlib.sha256(b"hello evidence").hexdigest()
        self.write_notes(root, f"111\tfiles/fulltext/a.xml\t{digest}\tNOT_HELD\t\t\t\t2026-11-28\tshould not show")
        out = self.run_tool(root).stdout
        self.assertNotIn("note:", out)
        self.assertIn("COMPLETE", out)

    def test_mismatch_is_a_distinct_state_from_absent(self):
        """The load-bearing distinction: changed bytes are not missing bytes."""
        r = self.run_tool(self.fixture(declared="0" * 64))
        self.assertIn("DIGEST MISMATCH", r.stdout)
        self.assertIn("digest_mismatch: 1", r.stdout)
        self.assertIn("absent: 0", r.stdout)

    def test_fail_on_mismatch_raises_status_only_for_mismatch(self):
        root = self.fixture(declared="0" * 64)
        self.assertEqual(self.run_tool(root).returncode, 0)
        self.assertEqual(self.run_tool(root, "--fail-on-mismatch").returncode, 1)

    def test_pmid_filter_selects_nothing_when_unmatched(self):
        r = self.run_tool(self.fixture(), "--pmid", "999")
        self.assertIn("manifests: 0", r.stdout)

    def test_json_emits_one_record_per_manifest(self):
        r = self.run_tool(self.fixture(), "--json")
        lines = [l for l in r.stdout.splitlines() if l.startswith("{")]
        self.assertEqual(len(lines), 1)
        rec = json.loads(lines[0])
        self.assertEqual(rec["pmid"], "111")
        self.assertEqual(rec["artifacts"][0]["state"], "PRESENT")

    # --search / --restore (2026-09-28): absent is often misplaced, and only a digest finds it
    def misplaced(self, body: bytes = b"hello evidence") -> tuple[Path, Path]:
        root = self.fixture(body=body, write_file=False)
        cache = self.tmp / "upload-cache"
        cache.mkdir()
        (cache / "9d7dd3b0-Some_Publisher_Download.pdf").write_bytes(body)
        (cache / "unrelated.pdf").write_bytes(b"not the evidence")
        return root, cache

    def test_search_reports_a_misplaced_artefact_by_digest_and_writes_nothing(self):
        root, cache = self.misplaced()
        out = self.run_tool(root, "--search", str(cache))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("[RECOVERABLE] files/fulltext/a.xml", out.stdout)
        self.assertIn("Some_Publisher_Download", out.stdout)
        self.assertFalse((root / "files" / "fulltext" / "a.xml").exists())

    def test_restore_copies_only_a_digest_equal_file(self):
        root, cache = self.misplaced()
        out = self.run_tool(root, "--search", str(cache), "--restore")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual((root / "files" / "fulltext" / "a.xml").read_bytes(), b"hello evidence")
        again = self.run_tool(root)
        self.assertIn("present and matching", again.stdout)

    def test_restore_never_matches_on_name_alone(self):
        root = self.fixture(body=b"the real bytes", write_file=False)
        cache = self.tmp / "upload-cache"
        cache.mkdir()
        (cache / "a.xml").write_bytes(b"same name, different bytes")
        out = self.run_tool(root, "--search", str(cache), "--restore")
        self.assertIn("recoverable", out.stdout.lower())
        self.assertFalse((root / "files" / "fulltext" / "a.xml").exists())

    def test_restore_never_overwrites_a_mismatched_file(self):
        root = self.fixture(body=b"hello evidence", declared=hashlib.sha256(b"hello evidence").hexdigest())
        (root / "files" / "fulltext" / "a.xml").write_bytes(b"tampered")
        cache = self.tmp / "upload-cache"
        cache.mkdir()
        (cache / "copy.bin").write_bytes(b"hello evidence")
        self.run_tool(root, "--search", str(cache), "--restore")
        self.assertEqual((root / "files" / "fulltext" / "a.xml").read_bytes(), b"tampered")

    def test_unreadable_manifest_is_a_finding_not_a_crash(self):
        root = self.fixture()
        bad = root / "disease-models" / "wwox" / "research" / "deepdive_manifests" / "PMID222.json"
        bad.write_text("{ not json", encoding="utf-8")
        r = self.run_tool(root)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("UNREADABLE", r.stdout)


class AvailabilityIsAStateConsumersCanRead(unittest.TestCase):
    """HARNESS-P-20260914 P6: one function every consumer imports, so the per-PMID state is
    computed once and a second definition cannot drift. Before the fix only `tool_preflight.py`
    imported this module outside its own suite."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        self.man = self.root / "disease-models/wwox/research/deepdive_manifests"
        self.man.mkdir(parents=True)
        (self.root / "files/fulltext").mkdir(parents=True)

    def manifest(self, pmid: str, artefacts: list[tuple[str, bytes | None, str | None]]) -> None:
        rows = []
        for name, body, declared in artefacts:
            rel = f"files/fulltext/{name}"
            if body is not None:
                (self.root / rel).write_bytes(body)
            digest = declared or hashlib.sha256(body or b"never written").hexdigest()
            rows.append({"path": rel, "sha256": digest, "kind": "article_text"})
        (self.man / f"PMID{pmid}.json").write_text(
            json.dumps({"pmid": pmid, "source_artifacts": rows}), encoding="utf-8")

    def test_the_five_states_stay_apart(self) -> None:
        sys.path.insert(0, str(HERE))
        import evidence_presence as ep  # noqa: PLC0415
        self.manifest("1", [("a.xml", b"a", None)])
        self.manifest("2", [("b.xml", b"b", None), ("c.xml", None, None)])
        self.manifest("3", [("d.xml", None, None)])
        self.manifest("4", [("e.xml", b"e", "0" * 64), ("f.xml", None, None)])
        states = {pmid: row["state"] for pmid, row in
                  ep.availability(self.root, "wwox", ["1", "2", "3", "4", "5"]).items()}
        self.assertEqual({"1": ep.ALL_PRESENT, "2": ep.PARTIAL, "3": ep.NONE_PRESENT,
                          "4": ep.MISMATCH, "5": ep.NO_MANIFEST}, states)

    def test_lint_surfaces_availability_at_info_and_never_blocks(self) -> None:
        sys.path.insert(0, str(HERE))
        import legend_lint  # noqa: PLC0415
        self.manifest("3", [("d.xml", None, None)])
        ledger = self.root / "disease-models/wwox/registries/fulltext_read_receipts.jsonl"
        ledger.parent.mkdir(parents=True)
        ledger.write_text(json.dumps({
            "event_id": "FTR-X-3", "study_id": {"pmid": "3"},
            "evidence_depth": "complete_fulltext_read"}) + "\n", encoding="utf-8")
        findings: list = []
        legend_lint._check_evidence_availability(findings, str(self.root))
        codes = [(f.severity, f.code) for f in findings]
        self.assertEqual([("INFO", "EVIDENCE_AVAILABILITY")], codes)
        self.assertIn("none present: 1", findings[0].message)
        self.assertIn("not a verdict", findings[0].message)


class TheRealManifestsAreAudited(unittest.TestCase):
    """One real manifest through ``main`` over this checkout — read, reported, unchanged.

    The bytes it fingerprints live under gitignored ``files/``, so on a bare host every
    artifact is ABSENT and the verdict says so; that is the tool's documented answer, not a
    failure. The manifest itself is tracked and must be byte-identical afterwards.
    """

    ROOT = Path(__file__).resolve().parents[2]

    def test_one_real_manifest_through_main_in_json_and_text(self) -> None:
        manifests = sorted((self.ROOT / "disease-models/wwox/research/deepdive_manifests")
                           .glob("PMID*.json"))
        if not manifests:
            self.skipTest("skipped: no deepdive manifest in this checkout")
        chosen = manifests[0]
        pmid = chosen.stem.removeprefix("PMID")
        before = chosen.read_bytes()
        script = self.ROOT / "framework/scripts/evidence_presence.py"
        machine = subprocess.run(
            [sys.executable, str(script), "--root", str(self.ROOT), "--disease", "wwox",
             "--pmid", pmid, "--json"], capture_output=True, text=True, timeout=300)
        self.assertEqual(machine.returncode, 0, machine.stderr)
        lines = [line for line in machine.stdout.splitlines() if line.startswith("{")]
        self.assertEqual(len(lines), 1, "--pmid must select exactly one manifest record")
        record = json.loads(lines[0])
        self.assertEqual(record["pmid"], pmid)
        self.assertEqual(record["manifest"], chosen.relative_to(self.ROOT).as_posix())
        for row in record["artifacts"]:
            self.assertIn(row["state"], ("PRESENT", "ABSENT", "DIGEST_MISMATCH", "NO_DIGEST",
                                         "MISMATCH", "UNDECLARED", "HTML_UNDER_A_BINARY_NAME"))
        self.assertRegex(machine.stdout, r"manifests: 1 \| artifacts: \d+ \| present: \d+ \| "
                                         r"absent: \d+ \| digest_mismatch: \d+ \| no_digest: \d+ \| "
                                         r"html_under_a_binary_name: \d+")
        text = subprocess.run(
            [sys.executable, str(script), "--root", str(self.ROOT), "--disease", "wwox",
             "--pmid", pmid], capture_output=True, text=True, timeout=300)
        self.assertEqual(text.returncode, 0, text.stderr)
        self.assertIn("VERDICT:", text.stdout)
        self.assertEqual(chosen.read_bytes(), before, "the audit wrote a real manifest")


class AnHtmlPageWearingABinaryName(unittest.TestCase):
    """A served error page saved as `.jpg` must not read as PRESENT.

    Measured on 2026-10-23: six files in the live corpus were HTML error pages under `.jpg` and
    `.pdf` names. None was declared by a manifest, so nothing rested on one — but twice in two
    days an agent wrote a figure value from something that was not the figure, and `PRESENT` is
    the answer that invites it. The counter-case is the one that keeps this honest: an `.html`
    full text is a legitimate artefact and must stay PRESENT.
    """

    ERROR_PAGE = b"<!DOCTYPE html>\n<html lang=\"en\"><head><title>403</title></head></html>\n"
    REAL_JPEG = b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01" + b"\x00" * 64

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def fixture(self, name: str, body: bytes) -> Path:
        root = self.tmp / "repo"
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        man = root / "disease-models" / "wwox" / "research" / "deepdive_manifests"
        man.mkdir(parents=True)
        art = root / "files" / "figures"
        art.mkdir(parents=True)
        (art / name).write_bytes(body)
        (man / "PMID222.json").write_text(
            json.dumps({
                "schema_version": 2,
                "pmid": "222",
                "source_artifacts": [{"path": f"files/figures/{name}",
                                      "sha256": hashlib.sha256(body).hexdigest(),
                                      "kind": "figure"}],
            }),
            encoding="utf-8",
        )
        return root

    def run_tool(self, root: Path, *extra: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(root), *extra],
            capture_output=True, text=True,
        )

    def _manifest_only(self, pmid: str, artifacts: list) -> Path:
        root = self.tmp / "repo"
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        man = root / "disease-models" / "wwox" / "research" / "deepdive_manifests"
        man.mkdir(parents=True)
        (man / f"PMID{pmid}.json").write_text(json.dumps({"schema_version": 2, "pmid": pmid, "source_artifacts": artifacts}), encoding="utf-8")
        return root

    def test_a_manifest_that_declares_no_artefact_is_not_reported_as_complete(self):
        # PMID 35716775 (2026-11-19): a complete receipt whose manifest names no artefact printed "manifests: 1 | artifacts: 0 ... VERDICT: COMPLETE", a vacuous pass read as presence
        r = self.run_tool(self._manifest_only("35716775", []), "--pmid", "35716775")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("artifacts: 0", r.stdout)
        self.assertIn("NO ARTEFACT DECLARED", r.stdout)
        self.assertNotIn("VERDICT: COMPLETE", r.stdout)
        self.assertIn("[NO ARTEFACT DECLARED] PMID 35716775", r.stdout)

    def test_declared_but_absent_artefacts_keep_their_own_verdict(self):
        # PMID 19500159: two artefacts declared (pdf and html), neither on this disk: NO LOCAL EVIDENCE, as before
        art = [{"path": "files/fulltext/PMID19500159_Suzuki2009.pdf", "sha256": "ab" * 32, "kind": "pdf"},
               {"path": "files/fulltext/PMID19500159_Suzuki2009.html", "sha256": "cd" * 32, "kind": "html"}]
        r = self.run_tool(self._manifest_only("19500159", art), "--pmid", "19500159")
        self.assertIn("absent: 2", r.stdout)
        self.assertIn("VERDICT: NO LOCAL EVIDENCE", r.stdout)
        self.assertNotIn("NO ARTEFACT DECLARED", r.stdout)

    def test_no_manifest_at_all_is_not_a_pass_either(self):
        root = self.tmp / "repo"
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        (root / "disease-models" / "wwox" / "research" / "deepdive_manifests").mkdir(parents=True)
        r = self.run_tool(root)
        self.assertIn("VERDICT: NO ARTEFACT DECLARED — no manifest matches", r.stdout)

    def test_html_under_a_jpg_name_is_its_own_state_and_not_present(self):
        r = self.run_tool(self.fixture("fig1.jpg", self.ERROR_PAGE))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("html_under_a_binary_name: 1", r.stdout)
        self.assertIn("present: 0", r.stdout)
        self.assertNotIn("VERDICT: COMPLETE", r.stdout)
        self.assertIn("HTML_UNDER_A_BINARY_NAME", r.stdout)

    def test_a_real_jpeg_is_present_so_the_guard_does_not_over_fire(self):
        r = self.run_tool(self.fixture("fig1.jpg", self.REAL_JPEG))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("present: 1", r.stdout)
        self.assertIn("html_under_a_binary_name: 0", r.stdout)
        self.assertIn("VERDICT: COMPLETE", r.stdout)

    def test_an_html_full_text_under_an_html_name_stays_present(self):
        """The counter-case: a legitimate HTML artefact is not a masquerade."""
        r = self.run_tool(self.fixture("body.html", self.ERROR_PAGE))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("present: 1", r.stdout)
        self.assertIn("html_under_a_binary_name: 0", r.stdout)

    def test_it_never_gates_even_under_fail_on_mismatch(self):
        r = self.run_tool(self.fixture("fig1.pdf", self.ERROR_PAGE), "--fail-on-mismatch")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("html_under_a_binary_name: 1", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
