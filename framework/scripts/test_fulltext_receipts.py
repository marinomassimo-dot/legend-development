#!/usr/bin/env python3
"""Tests for append-only full-text receipt validation and duplicate-work blocking."""

from __future__ import annotations

import copy
import hashlib
import json
import multiprocessing
import os
import tempfile
import subprocess
import sys
import time
import unittest
from unittest import mock
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent))

import fulltext_receipts as receipts  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]

try:
    import fcntl
except ImportError:  # pragma: no cover - the runtime deliberately fails closed without it
    fcntl = None


def example(event_id: str, depth: str = "complete_fulltext_read") -> dict:
    return {
        "event_id": event_id,
        "record_kind": "contemporaneous_receipt",
        "study_id": {"pmid": "42193054", "doi": "10.1000/example"},
        "event_at": "2026-07-25T20:00:00Z",
        "analysis_at": "2026-07-25T19:30:00Z",
        "workflow": "test",
        "evidence_depth": depth,
        "source_locator": "PMC123",
        "source_fingerprint": None,
        "source_kind": "fulltext_remote",
        "analysis_time_precision": "second",
        "coverage": {key: "read" for key in receipts.COVERAGE_KEYS},
        "outputs": ["dossier_42193054.md"],
        "evidence_basis": ["coverage_map", "dossier"],
        "prior_receipt": None,
        "reread_reason": "first_read",
    }


def append_worker(ledger: str, result_queue: multiprocessing.Queue) -> None:
    try:
        receipts.append_receipt(Path(ledger), example("FTR-20260725-42193054-01"))
        result_queue.put("recorded")
    except Exception as error:  # pragma: no cover - surfaced through the parent assertion
        result_queue.put(f"error:{error}")


class FulltextReceiptTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.ledger = Path(self.temporary.name) / "receipts.jsonl"

    def test_complete_receipt_is_append_only_and_queryable(self) -> None:
        receipt = example("FTR-20260725-42193054-01")
        receipts.append_receipt(self.ledger, receipt)
        loaded = receipts.load_ledger(self.ledger)
        self.assertEqual([item["event_id"] for item in loaded], [receipt["event_id"]])
        self.assertTrue(receipts.same_study(loaded[0], "42193054", ""))

    def test_new_complete_receipt_refuses_pubmed_abstract_url(self) -> None:
        receipt = example("FTR-20260725-42193054-01")
        receipt["source_locator"] = "https://pubmed.ncbi.nlm.nih.gov/42193054/"
        errors = receipts.validate_new_receipt(receipt)
        self.assertTrue(any("PubMed record URL" in error for error in errors))

    def test_authoritative_complete_read_requires_local_snapshot(self) -> None:
        receipt = example("FTR-20260725-42193054-01")
        errors = receipts._strict_local_source(receipt, Path(self.temporary.name))
        self.assertTrue(any("require source_kind `fulltext_local`" in error for error in errors))

    def test_abstract_only_receipt_may_name_the_corpus_without_clearing_debt(self) -> None:
        receipt = example("FTR-20260725-42193054-01", "abstract_only")
        receipt.update({
            "source_locator": "files/corpus/wwox.jsonl",
            "source_fingerprint": "a" * 64,
            "source_kind": "corpus_export",
        })
        self.assertEqual(receipts.validate_receipt(receipt), [])
        self.assertEqual(receipts.validate_new_receipt(receipt), [])

    def test_a_workflow_that_says_it_is_not_in_the_ledger_is_refused_at_the_write(self) -> None:
        """A prepared receipt's prose must not assert the ledger's present contents.

        Twice this week a receipt travelled as a JSON file whose `workflow` said, in the
        present tense, that the event "is explicitly NOT in the ledger" — true of a file,
        false forever once appended, and then durable, because the ledger is append-only and
        `receipt_correction` is scoped to where an output went and not to a narrative tense.
        Both times a later reader believed the sentence and a canonical record landed saying
        an event already in the ledger was still owed. The refusal is at the write, which is
        the one moment the sentence turns false; the past-tense form is fine.
        """
        receipt = example("FTR-20260725-42193054-01")
        for prose in ("prepared as JSON and is explicitly NOT in the ledger",
                      "this event is not yet appended by its author",
                      "not recorded in the ledger; the appender must verify"):
            receipt["workflow"] = prose
            self.assertTrue(
                any("not in the ledger" in error
                    for error in receipts.validate_new_receipt(receipt)), prose)
        receipt["workflow"] = "was not appended at preparation time; the integrator appended it"
        self.assertEqual(receipts.validate_new_receipt(receipt), [])

    def test_history_keeps_a_self_negating_workflow_rather_than_halting_on_it(self) -> None:
        """The live ledger carries one such sentence and must stay loadable.

        `validate_receipt` runs over every line whenever the ledger is loaded, so putting the
        refusal there would not correct the past — it would halt the system on a record that
        cannot be edited. Measured: the guard in `validate_receipt` turned `verify` red on the
        real ledger. Grandfathered on purpose, same shape as the state manifest's ratchets.
        """
        receipt = example("FTR-20260725-42193054-01")
        receipt["workflow"] = "prepared as JSON and is explicitly NOT in the ledger"
        self.assertEqual(receipts.validate_receipt(receipt), [])

    def test_new_receipt_uses_precision_not_midnight_string_guessing(self) -> None:
        receipt = example("FTR-20260725-42193054-01")
        receipt["analysis_at"] = "2026-07-25T00:00:00Z"
        self.assertEqual(receipts.validate_new_receipt(receipt), [])
        del receipt["analysis_time_precision"]
        self.assertTrue(any("analysis_time_precision" in error
                            for error in receipts.validate_new_receipt(receipt)))

    def test_direct_append_to_authoritative_sink_cannot_skip_work_manifest(self) -> None:
        root = Path(self.temporary.name)
        ledger = root / "disease-models/test/registries/fulltext_read_receipts.jsonl"
        state = root / "framework/state/state_manifest_current.md"
        state.parent.mkdir(parents=True)
        state.write_text(
            "fulltext_ledger_events: 0\nfulltext_ledger_head: null\n", encoding="utf-8")
        fulltext = root / "files/fulltext/paper.xml"
        fulltext.parent.mkdir(parents=True)
        fulltext.write_text("<article><body>full text</body></article>", encoding="utf-8")
        receipt = example("FTR-20260725-42193054-01")
        receipt.update({
            "source_locator": "files/fulltext/paper.xml",
            "source_fingerprint": hashlib.sha256(fulltext.read_bytes()).hexdigest(),
            "source_kind": "fulltext_local",
        })
        with self.assertRaisesRegex(ValueError, "no deep-dive work manifest"):
            receipts.append_receipt(ledger, receipt)
        self.assertFalse(ledger.exists(), "the gate ran after persistence")

    def test_declared_manifest_gap_blocks_a_new_complete_read(self) -> None:
        receipt = example("FTR-20260725-42193054-01")
        root = Path(self.temporary.name)
        work = root / "disease-models/test/research/deepdive_manifests/PMID42193054.json"
        work.parent.mkdir(parents=True)
        work.write_text(json.dumps({
            "source_artifacts": [{"path": "PMC123", "sha256": ""}]
        }), encoding="utf-8")
        with mock.patch("deepdive_manifest.load_and_validate",
                        return_value=([], ["missing locator surface"])):
            with self.assertRaisesRegex(ValueError, "declared gap"):
                receipts.require_work_manifest(receipt, root, "test", strict=True)

    def test_work_manifest_forwards_explicit_artifact_workspace(self) -> None:
        receipt = example("FTR-20260725-42193054-01")
        root = Path(self.temporary.name) / "branch"
        evidence = Path(self.temporary.name) / "shared"
        work = root / "disease-models/test/research/deepdive_manifests/PMID42193054.json"
        work.parent.mkdir(parents=True)
        work.write_text(json.dumps({
            "source_artifacts": [{"path": "PMC123", "sha256": ""}]
        }), encoding="utf-8")
        with mock.patch("deepdive_manifest.load_and_validate", return_value=([], [])) as gate:
            receipts.require_work_manifest(
                receipt, root, "test", strict=True, artifact_root=evidence)
        self.assertEqual(gate.call_args.kwargs["artifact_root"], evidence.resolve())

    def test_missing_manifest_validator_fails_closed(self) -> None:
        receipt = example("FTR-20260725-42193054-01")
        real_import = __import__

        def refuse_validator(name, *args, **kwargs):
            if name == "deepdive_manifest":
                raise ImportError("simulated missing validator")
            return real_import(name, *args, **kwargs)

        saved = sys.modules.pop("deepdive_manifest", None)
        try:
            with mock.patch("builtins.__import__", side_effect=refuse_validator):
                with self.assertRaisesRegex(ValueError, "validator unavailable"):
                    receipts.require_work_manifest(
                        receipt, Path(self.temporary.name), "test", strict=True)
        finally:
            if saved is not None:
                sys.modules["deepdive_manifest"] = saved

    def test_complete_read_cannot_rest_on_captions_only(self) -> None:
        """A caption is authored prose; the figure is the data (D-14).

        The 2026-07-26 finding — a supplementary figure whose panels contradict its own
        caption — was invisible at caption level. A depth that cannot tell the two apart
        would certify a read that could not have caught it.
        """
        receipt = example("FTR-20260725-42193054-01")
        receipt["coverage"]["figures"] = "captions_only"
        self.assertTrue(
            any("captions_only" in error for error in receipts.validate_receipt(receipt))
        )

    def test_captions_only_is_valid_for_a_partial_read(self) -> None:
        receipt = example("FTR-20260725-42193054-01", depth="partial_fulltext_read")
        receipt["coverage"]["figures"] = "captions_only"
        self.assertEqual([], receipts.validate_receipt(receipt))

    def test_optional_references_coverage_is_accepted_and_not_required(self) -> None:
        """`references` is a ratchet, not a retro-fit: 28 persisted events predate it."""
        without = example("FTR-20260725-42193054-01")
        self.assertEqual([], receipts.validate_receipt(without))
        with_refs = example("FTR-20260725-42193054-02")
        with_refs["coverage"]["references"] = "read"
        self.assertEqual([], receipts.validate_receipt(with_refs))

    def test_unknown_coverage_section_is_still_rejected(self) -> None:
        receipt = example("FTR-20260725-42193054-01")
        receipt["coverage"]["acknowledgements"] = "read"
        self.assertTrue(receipts.validate_receipt(receipt))

    def test_complete_with_unread_section_is_rejected(self) -> None:
        receipt = example("FTR-20260725-42193054-01")
        receipt["coverage"]["supplementary"] = "not_read"
        self.assertTrue(
            any(
                "cannot leave a section not_read" in error
                for error in receipts.validate_receipt(receipt)
            )
        )

    def test_semantically_empty_complete_receipt_is_rejected(self) -> None:
        receipt = example("FTR-20260725-42193054-01")
        receipt["event_at"] = "not-a-date"
        receipt["analysis_at"] = "also-not-a-date"
        receipt["workflow"] = ""
        receipt["source_locator"] = ""
        receipt["outputs"] = []
        receipt["evidence_basis"] = []
        receipt["coverage"] = {key: "unavailable" for key in receipts.COVERAGE_KEYS}
        errors = receipts.validate_receipt(receipt)
        for expected in (
            "invalid event_at",
            "invalid analysis_at",
            "workflow must be non-empty",
            "source_locator must be non-empty",
            "complete_fulltext_read requires at least one read section",
            "outputs must be a non-empty list",
            "evidence_basis must be a non-empty list",
        ):
            self.assertTrue(any(expected in error for error in errors), (expected, errors))

    def test_analysis_timestamp_cannot_follow_receipt_event(self) -> None:
        receipt = example("FTR-20260725-42193054-01")
        receipt["analysis_at"] = "2026-07-25T20:00:01Z"
        self.assertIn(
            "analysis_at cannot be later than event_at",
            receipts.validate_receipt(receipt),
        )

    def test_legacy_unknown_coverage_is_explicit_and_never_complete(self) -> None:
        legacy = example("FTR-20260725-42193054-01", "partial_fulltext_read")
        legacy["record_kind"] = "legacy_reconstruction"
        legacy["analysis_at"] = None
        legacy["coverage"] = {key: "unknown_legacy" for key in receipts.COVERAGE_KEYS}
        self.assertFalse(receipts.validate_receipt(legacy))

        contemporary = copy.deepcopy(legacy)
        contemporary["record_kind"] = "contemporaneous_receipt"
        contemporary["analysis_at"] = "2026-07-25T19:30:00Z"
        self.assertTrue(
            any("unknown_legacy" in error for error in receipts.validate_receipt(contemporary))
        )

        legacy["evidence_depth"] = "complete_fulltext_read"
        self.assertTrue(
            any("unknown_legacy" in error for error in receipts.validate_receipt(legacy))
        )

    def test_missing_ledger_fails_closed_for_reads(self) -> None:
        with self.assertRaisesRegex(ValueError, "ledger does not exist"):
            receipts.load_ledger(self.ledger)

    @unittest.skipIf(fcntl is None, "POSIX file locking unavailable")
    def test_append_waits_for_exclusive_ledger_lock(self) -> None:
        self.ledger.touch()
        context = multiprocessing.get_context("spawn")
        result_queue = context.Queue()
        with self.ledger.open("a+", encoding="utf-8") as handle:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
            process = context.Process(
                target=append_worker,
                args=(str(self.ledger), result_queue),
            )
            process.start()
            time.sleep(0.25)
            self.assertTrue(process.is_alive(), "append bypassed the exclusive ledger lock")
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
        process.join(timeout=5)
        self.assertEqual(process.exitcode, 0)
        self.assertEqual(result_queue.get(timeout=1), "recorded")
        self.assertEqual(len(receipts.load_ledger(self.ledger)), 1)

    def test_repeat_complete_read_needs_reason_and_lineage(self) -> None:
        first = example("FTR-20260725-42193054-01")
        receipts.append_receipt(self.ledger, first)
        duplicate = example("FTR-20260725-42193054-02")
        with self.assertRaisesRegex(ValueError, "prior_receipt"):
            receipts.append_receipt(self.ledger, duplicate)

        reread = copy.deepcopy(duplicate)
        reread["prior_receipt"] = first["event_id"]
        reread["reread_reason"] = "adversarial_reanalysis"
        receipts.append_receipt(self.ledger, reread)
        self.assertEqual(len(receipts.load_ledger(self.ledger)), 2)

    def test_receipt_correction_can_change_outputs_but_not_reading_evidence(self) -> None:
        first = example("FTR-20260725-42193054-01")
        receipts.append_receipt(self.ledger, first)
        correction = copy.deepcopy(first)
        correction.update({
            "event_id": "FTR-20260725-42193054-02",
            "event_at": "2026-07-25T21:00:00Z",
            "workflow": "output-path correction; no reread",
            "outputs": ["correct_dossier_42193054.md"],
            "evidence_basis": ["prior receipt", "correct output"],
            "prior_receipt": first["event_id"],
            "reread_reason": "receipt_correction",
        })
        receipts.append_receipt(self.ledger, correction)
        index = receipts.receipt_depth_index(self.ledger)
        self.assertEqual(correction["event_id"], index["pmid:42193054"]["event_id"])

        bad = copy.deepcopy(correction)
        bad.update({
            "event_id": "FTR-20260725-42193054-03",
            "event_at": "2026-07-25T22:00:00Z",
            "prior_receipt": correction["event_id"],
            "coverage": dict(correction["coverage"], supplementary="unavailable"),
        })
        with self.assertRaisesRegex(ValueError, "changed substantive fields"):
            receipts.append_receipt(self.ledger, bad)

    def test_receipt_invalidation_quarantines_a_misattributed_legacy_event(self) -> None:
        """Append-only history can retract an index claim without rewriting the bad event."""
        legacy = example("FTR-20260725-42193054-01", "partial_fulltext_read")
        legacy["record_kind"] = "legacy_reconstruction"
        legacy["analysis_at"] = None
        legacy["coverage"] = {key: "unknown_legacy" for key in receipts.COVERAGE_KEYS}
        receipts.append_receipt(self.ledger, legacy)

        invalidation = copy.deepcopy(legacy)
        invalidation.update({
            "event_id": "FTR-20260725-42193054-02",
            "event_at": "2026-07-25T21:00:00Z",
            "record_kind": "receipt_invalidation",
            "workflow": "identity audit; no reread",
            "evidence_basis": ["the persisted output belongs to a different PMID"],
            "prior_receipt": legacy["event_id"],
            "reread_reason": "receipt_invalidation",
            "invalidates_receipt": legacy["event_id"],
            "invalidation_reason": (
                "The legacy reconstruction points to a PAPER entry owned by a different "
                "PMID, so it cannot attest reading depth for this study."
            ),
        })
        receipts.append_receipt(self.ledger, invalidation)

        self.assertEqual(len(receipts.load_ledger(self.ledger)), 2)
        self.assertFalse(receipts.receipt_depth_index(self.ledger))

        bad = copy.deepcopy(invalidation)
        bad.update({
            "event_id": "FTR-20260725-42193054-03",
            "event_at": "2026-07-25T22:00:00Z",
            "prior_receipt": invalidation["event_id"],
            "invalidates_receipt": invalidation["event_id"],
            "invalidation_reason": "too short",
        })
        with self.assertRaisesRegex(ValueError, "substantive invalidation_reason"):
            receipts.append_receipt(self.ledger, bad)

    def test_cited_or_different_study_does_not_match(self) -> None:
        receipt = example("FTR-20260725-42193054-01")
        receipts.append_receipt(self.ledger, receipt)
        self.assertFalse(receipts.same_study(receipt, "22222222", "10.1000/other"))

    def test_partial_receipt_does_not_masquerade_as_complete(self) -> None:
        receipt = example("FTR-20260725-42193054-01", "partial_fulltext_read")
        receipt["coverage"]["supplementary"] = "not_read"
        self.assertFalse(receipts.validate_receipt(receipt))
        receipts.append_receipt(self.ledger, receipt)
        self.assertEqual(receipts.load_ledger(self.ledger)[0]["evidence_depth"], "partial_fulltext_read")

    def test_partial_to_complete_keeps_lineage(self) -> None:
        partial = example("FTR-20260725-42193054-01", "partial_fulltext_read")
        partial["coverage"]["supplementary"] = "not_read"
        receipts.append_receipt(self.ledger, partial)
        complete = example("FTR-20260725-42193054-02")
        with self.assertRaisesRegex(ValueError, "prior_receipt"):
            receipts.append_receipt(self.ledger, complete)
        complete["prior_receipt"] = partial["event_id"]
        complete["reread_reason"] = "inadequate_prior_coverage"
        receipts.append_receipt(self.ledger, complete)
        self.assertEqual(len(receipts.load_ledger(self.ledger)), 2)

    def test_first_contact_with_the_text_after_a_legacy_reconstruction(self) -> None:
        """A `legacy_reconstruction` is a record ABOUT a reading, not a reading.

        The protocol's duplicate-work gate says a prior reconstruction means the article
        has never been opened, so the next event is a `first_read`. Two rules made that
        sentence unwritable and an actor hit both in one append on 2026-09-09: the reading
        was first, and the ledger would accept neither the truth nor a defensible
        falsehood.
        """
        legacy = example("FTR-20260725-42193054-01", "partial_fulltext_read")
        legacy["record_kind"] = "legacy_reconstruction"
        legacy["coverage"] = {key: "unknown_legacy" for key in receipts.COVERAGE_KEYS}
        legacy["source_fingerprint"] = None
        legacy["evidence_basis"] = ["registry line, not the article"]
        receipts.append_receipt(self.ledger, legacy)

        first_contact = example("FTR-20260909-42193054-02")
        first_contact["reread_reason"] = "first_read"
        first_contact["prior_receipt"] = legacy["event_id"]
        receipts.append_receipt(self.ledger, first_contact)
        self.assertEqual(2, len(receipts.load_ledger(self.ledger)))

    def test_first_contact_after_a_reconstruction_must_name_it(self) -> None:
        """The reading is first; the record of it is not. The lineage is still owed."""
        legacy = example("FTR-20260725-42193054-01", "partial_fulltext_read")
        legacy["record_kind"] = "legacy_reconstruction"
        legacy["coverage"] = {key: "unknown_legacy" for key in receipts.COVERAGE_KEYS}
        legacy["evidence_basis"] = ["registry line, not the article"]
        receipts.append_receipt(self.ledger, legacy)

        orphan = example("FTR-20260909-42193054-02")
        orphan["reread_reason"] = "first_read"
        orphan["prior_receipt"] = None
        with self.assertRaisesRegex(ValueError, "must name the reconstruction"):
            receipts.append_receipt(self.ledger, orphan)

    def test_first_read_may_not_invent_a_parent_that_does_not_exist(self) -> None:
        genuine_first = example("FTR-20260909-42193054-01")
        genuine_first["prior_receipt"] = "FTR-20260101-42193054-00"
        with self.assertRaisesRegex(ValueError, "no earlier event"):
            receipts.append_receipt(self.ledger, genuine_first)

    def test_persisted_events_are_chained_and_rewriting_history_is_detected(self) -> None:
        first = receipts.append_receipt(self.ledger, example("FTR-20260725-42193054-01"))
        second = example("FTR-20260725-42193054-02", "partial_fulltext_read")
        second["coverage"]["supplementary"] = "not_read"
        second["prior_receipt"] = first["event_id"]
        second["reread_reason"] = "adversarial_reanalysis"
        receipts.append_receipt(self.ledger, second)

        self.assertIsNone(first[receipts.CHAIN_FIELD])
        loaded = receipts.load_ledger(self.ledger)
        self.assertEqual(loaded[1][receipts.CHAIN_FIELD], receipts.receipt_digest(loaded[0]))

        # Edit the first event in place: every later link must stop matching.
        lines = self.ledger.read_text(encoding="utf-8").splitlines()
        tampered = json.loads(lines[0])
        tampered["workflow"] = "rewritten-after-the-fact"
        lines[0] = json.dumps(tampered, ensure_ascii=False, sort_keys=True)
        self.ledger.write_text("\n".join(lines) + "\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "broken hash chain"):
            receipts.load_ledger(self.ledger)

    def test_deleting_a_historical_event_breaks_the_chain(self) -> None:
        first = receipts.append_receipt(self.ledger, example("FTR-20260725-42193054-01"))
        second = example("FTR-20260725-42193054-02")
        second["prior_receipt"] = first["event_id"]
        second["reread_reason"] = "explicit_operator_request"
        receipts.append_receipt(self.ledger, second)
        lines = self.ledger.read_text(encoding="utf-8").splitlines()
        self.ledger.write_text(lines[1] + "\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "broken hash chain"):
            receipts.load_ledger(self.ledger)

    def _chain_of_two(self) -> dict:
        first = receipts.append_receipt(self.ledger, example("FTR-20260725-42193054-01"))
        second = example("FTR-20260725-42193054-02", "partial_fulltext_read")
        second["coverage"]["supplementary"] = "not_read"
        second["prior_receipt"] = first["event_id"]
        second["reread_reason"] = "adversarial_reanalysis"
        return receipts.append_receipt(self.ledger, second)

    def _rewrite_line(self, position: int, **changes) -> None:
        lines = self.ledger.read_text(encoding="utf-8").splitlines()
        record = json.loads(lines[position])
        record.update(changes)
        lines[position] = json.dumps(record, ensure_ascii=False, sort_keys=True)
        self.ledger.write_text("\n".join(lines) + "\n", encoding="utf-8")

    def _third_event(self) -> dict:
        follow_up = example("FTR-20260725-42193054-03", "partial_fulltext_read")
        follow_up["coverage"]["supplementary"] = "not_read"
        follow_up["prior_receipt"] = "FTR-20260725-42193054-02"
        follow_up["reread_reason"] = "new_question_outside_prior_coverage"
        return follow_up

    def test_appending_onto_a_rewritten_body_fails_closed(self) -> None:
        """The lock protects concurrency; this protects against extending a corrupted past."""
        self._chain_of_two()
        self._rewrite_line(0, workflow="rewritten-after-the-fact")
        with self.assertRaisesRegex(ValueError, "broken hash chain"):
            receipts.append_receipt(self.ledger, self._third_event())

    def test_appending_cannot_launder_a_rewritten_head(self) -> None:
        """A chain leaves its own last link unbound; only the anchor can hold it.

        Without this check the sequence "edit the newest event, append a fresh one, let the
        append re-anchor" would convert a tampered head into permanently verified history.
        """
        self._chain_of_two()
        manifest = Path(self.temporary.name) / "state_manifest_current.md"
        manifest.write_text(
            "fulltext_ledger_events: 0\nfulltext_ledger_head: null\n", encoding="utf-8"
        )
        receipts.write_state_anchor(manifest, receipts.load_ledger(self.ledger))

        self._rewrite_line(1, evidence_depth="complete_fulltext_read",
                           coverage={key: "read" for key in receipts.COVERAGE_KEYS})
        # The chain alone still sees nothing wrong: the edited record is the last one.
        self.assertFalse(receipts.validate_ledger_chain(receipts.load_ledger(self.ledger)))
        with self.assertRaisesRegex(ValueError, "refusing to append onto unverified history"):
            receipts.append_receipt(self.ledger, self._third_event(), manifest=manifest)

    def test_manifest_bound_append_updates_the_anchor_before_success(self) -> None:
        self.ledger.touch()
        manifest = Path(self.temporary.name) / "state_manifest_current.md"
        manifest.write_text(
            "fulltext_ledger_events: 0\nfulltext_ledger_head: null\n",
            encoding="utf-8",
        )
        persisted = receipts.append_receipt(
            self.ledger,
            example("FTR-20260725-42193054-01"),
            manifest=manifest,
        )
        loaded = receipts.load_ledger(self.ledger)
        self.assertEqual(loaded, [persisted])
        self.assertFalse(
            receipts.validate_state_anchor(manifest.read_text(encoding="utf-8"), loaded)
        )

    def test_failed_anchor_update_rolls_back_the_uncommitted_append(self) -> None:
        self.ledger.touch()
        manifest = Path(self.temporary.name) / "state_manifest_current.md"
        manifest.write_text(
            "fulltext_ledger_events: 0\nfulltext_ledger_head: null\n",
            encoding="utf-8",
        )
        with mock.patch.object(
            receipts, "write_state_anchor", side_effect=OSError("simulated anchor failure")
        ):
            with self.assertRaisesRegex(OSError, "simulated anchor failure"):
                receipts.append_receipt(
                    self.ledger,
                    example("FTR-20260725-42193054-01"),
                    manifest=manifest,
                )
        self.assertEqual(receipts.load_ledger(self.ledger), [])

    def test_manifest_bound_append_refuses_an_absent_anchor(self) -> None:
        """The public persistence route may not silently downgrade its integrity mode."""
        self._chain_of_two()
        manifest = Path(self.temporary.name) / "state_manifest_current.md"
        manifest.write_text("current_state: READY\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "exactly one fulltext_ledger_events"):
            receipts.append_receipt(self.ledger, self._third_event(), manifest=manifest)
        self.assertEqual(len(receipts.load_ledger(self.ledger)), 2)

    def test_tail_truncation_is_invisible_to_the_chain_and_caught_by_the_anchor(self) -> None:
        first = receipts.append_receipt(self.ledger, example("FTR-20260725-42193054-01"))
        second = example("FTR-20260725-42193054-02", "partial_fulltext_read")
        second["coverage"]["supplementary"] = "not_read"
        second["prior_receipt"] = first["event_id"]
        second["reread_reason"] = "adversarial_reanalysis"
        receipts.append_receipt(self.ledger, second)
        manifest = Path(self.temporary.name) / "state_manifest_current.md"
        manifest.write_text(
            "fulltext_ledger_events: 0\nfulltext_ledger_head: null\n", encoding="utf-8"
        )
        self.assertTrue(receipts.write_state_anchor(manifest, receipts.load_ledger(self.ledger)))
        anchored = manifest.read_text(encoding="utf-8")
        self.assertFalse(receipts.validate_state_anchor(anchored, receipts.load_ledger(self.ledger)))

        lines = self.ledger.read_text(encoding="utf-8").splitlines()
        self.ledger.write_text(lines[0] + "\n", encoding="utf-8")
        survivors = receipts.load_ledger(self.ledger)
        # The chain cannot see this: the surviving prefix is still perfectly consistent.
        self.assertFalse(receipts.validate_ledger_chain(survivors))
        problems = receipts.validate_state_anchor(anchored, survivors)
        self.assertTrue(any("truncated" in problem for problem in problems))

    def test_absent_tail_anchor_is_itself_a_failure(self) -> None:
        receipts.append_receipt(self.ledger, example("FTR-20260725-42193054-01"))
        problems = receipts.validate_state_anchor("no anchor here\n", receipts.load_ledger(self.ledger))
        self.assertTrue(any("exactly one fulltext_ledger_events" in problem for problem in problems))

    def test_local_artifact_receipt_must_bind_to_a_digest(self) -> None:
        receipt = example("FTR-20260725-42193054-01")
        receipt["source_locator"] = "files/fulltext/PMID42193054.pdf"
        self.assertTrue(
            any("requires source_fingerprint" in error for error in receipts.validate_receipt(receipt))
        )
        receipt["source_fingerprint"] = "a" * 64
        self.assertFalse(receipts.validate_receipt(receipt))

        for locator in ("paper.pdf", "file:///tmp/paper.pdf", r"C:\\fulltext\\paper.pdf"):
            local = example("FTR-20260725-42193054-01")
            local["source_locator"] = locator
            self.assertTrue(
                any(
                    "requires source_fingerprint" in error
                    for error in receipts.validate_receipt(local)
                ),
                locator,
            )

        # A remote locator has nothing to hash, and a legacy record cannot hash what it
        # never witnessed: neither is required to invent a digest.
        for locator in ("PMC123", "https://example.org/article", "10.1000/example"):
            remote = example("FTR-20260725-42193054-01")
            remote["source_locator"] = locator
            self.assertFalse(receipts.validate_receipt(remote), locator)
        legacy = example("FTR-20260725-42193054-01", "partial_fulltext_read")
        legacy["record_kind"] = "legacy_reconstruction"
        legacy["analysis_at"] = None
        legacy["source_locator"] = "files/fulltext/PMID42193054.pdf"
        legacy["coverage"] = {key: "unknown_legacy" for key in receipts.COVERAGE_KEYS}
        self.assertFalse(receipts.validate_receipt(legacy))

    def test_authored_receipts_carry_no_integrity_bookkeeping(self) -> None:
        """A skill emits the protocol receipt; the ledger owns the chain field."""
        self.assertNotIn(receipts.CHAIN_FIELD, receipts.REQUIRED)
        authored = example("FTR-20260725-42193054-01")
        self.assertFalse(receipts.validate_receipt(authored))
        stray = example("FTR-20260725-42193054-01")
        stray["invented_field"] = "x"
        self.assertTrue(any("unknown fields" in error for error in receipts.validate_receipt(stray)))

    def test_legacy_reconstruction_is_explicit_and_evidence_based(self) -> None:
        legacy = example("FTR-20260725-42193054-01", "partial_fulltext_read")
        legacy["record_kind"] = "legacy_reconstruction"
        legacy["analysis_at"] = None
        legacy["evidence_basis"] = []
        self.assertTrue(
            any("evidence_basis" in error for error in receipts.validate_receipt(legacy))
        )
        legacy["evidence_basis"] = ["surviving dossier with partial coverage"]
        self.assertFalse(receipts.validate_receipt(legacy))

    def test_two_readings_of_one_study_may_share_a_parent(self) -> None:
        """🔴 The rule this replaced demanded the LATEST prior, and that is a positional proxy
        for a lineage question. It held only while history was linear.

        Measured on 2026-08-10: two actors read PMID 42422765 in parallel, at 10:17 and 12:19,
        and both legitimately continued the same earlier receipt. Neither had seen the other.
        The old rule would have forced the ledger to assert that one built on a reading its
        author never saw — a known falsehood written to satisfy a positional invariant.
        """
        first = receipts.append_receipt(self.ledger, example("FTR-20260725-42193054-01"))
        second = example("FTR-20260725-42193054-02", "partial_fulltext_read")
        second["coverage"]["supplementary"] = "not_read"
        second["prior_receipt"] = first["event_id"]
        second["reread_reason"] = "new_question_outside_prior_coverage"
        receipts.append_receipt(self.ledger, second)

        sibling = example("FTR-20260725-42193054-03")
        sibling["prior_receipt"] = first["event_id"]
        sibling["reread_reason"] = "adversarial_reanalysis"
        receipts.append_receipt(self.ledger, sibling)
        self.assertEqual(len(receipts.load_ledger(self.ledger)), 3)

    def test_advisory_for_parallel_first_reads(self):
        left = example("FTR-20260725-42193054-01")
        right = example("FTR-20260725-42193054-02")
        for item in (left, right):
            item["prior_receipt"] = None
        self.assertEqual(list(receipts.parallel_roots([left], [right])),
                         [(left["event_id"], right["event_id"])])
        self.assertEqual(list(receipts.parallel_roots([left], [left])), [])
        right["prior_receipt"] = left["event_id"]
        self.assertEqual(list(receipts.parallel_roots([left], [right])), [])

    def test_a_repeated_reading_may_still_not_declare_no_parent_at_all(self) -> None:
        """Membership replaced recency; it did not replace the duty to say what came before.

        Deliberately declared `first_read`, because that is the gap the LEDGER-level check
        covers and the per-record one does not: "continued or repeated work requires
        prior_receipt" is keyed on the reason the author gave, and an author who believes they
        are reading a paper for the first time gives `first_read` honestly. Only the ledger
        knows the study already has a receipt.
        """
        receipts.append_receipt(self.ledger, example("FTR-20260725-42193054-01"))
        orphan = example("FTR-20260725-42193054-02")
        orphan["prior_receipt"] = None
        orphan["reread_reason"] = "first_read"
        with self.assertRaisesRegex(ValueError, "prior_receipt is null"):
            receipts.append_receipt(self.ledger, orphan)

    def test_a_parent_from_another_study_is_still_refused(self) -> None:
        """The membership check is what remains load-bearing once recency is gone."""
        receipts.append_receipt(self.ledger, example("FTR-20260725-42193054-01"))
        stray = example("FTR-20260725-42193054-02")
        stray["prior_receipt"] = "FTR-20260725-11111111-01"
        stray["reread_reason"] = "adversarial_reanalysis"
        with self.assertRaisesRegex(ValueError, "not an earlier event for this study"):
            receipts.append_receipt(self.ledger, stray)


class CorpusCheckScope(unittest.TestCase):
    """The content half of the firewall, and what it must NOT refuse."""

    RECEIPT = {
        "event_id": "FTR-20260806-99999999-01", "record_kind": "contemporaneous_receipt",
        "study_id": {"pmid": "99999999", "doi": "10.1000/x"},
        "event_at": "2026-08-06T10:00:00Z", "analysis_at": "2026-08-06T10:00:00Z",
        "workflow": "deep read", "evidence_depth": "partial_fulltext_read",
        "source_locator": "files/fulltext/paper.xml", "source_fingerprint": "a" * 64,
        "coverage": {k: "read" for k in receipts.COVERAGE_KEYS},
        "outputs": ["x.md"], "evidence_basis": ["coverage_map"],
        "prior_receipt": None, "reread_reason": "first_read"}

    def test_a_renamed_corpus_is_refused_from_any_working_directory(self) -> None:
        """The check resolved the locator against the process CWD, not the repository.

        Running the CLI from anywhere but the repo root disabled the content half silently:
        a renamed abstract export was accepted from `/` and refused from the repo. Fail-open
        at write and fail-closed at read — once persisted, `verify` and the LINT both report
        BLOCK_SYSTEM forever and the only edit that clears it breaks the hash chain.
        """
        with TemporaryDirectory() as tmp:
            sandbox = Path(tmp)
            (sandbox / "files/fulltext").mkdir(parents=True)
            (sandbox / "files/fulltext/PMID99999999_paper.jsonl").write_text(
                json.dumps({"pmid": "1", "record_type": "PubmedArticle", "title": "A paper",
                            "identifiers": {}, "abstract_parts": []}) + "\n",
                encoding="utf-8")
            bad = {**self.RECEIPT,
                   "source_locator": "files/fulltext/PMID99999999_paper.jsonl"}
            cwd = os.getcwd()
            os.chdir(tempfile.gettempdir())
            try:
                errors = receipts.validate_receipt(bad, sandbox)
            finally:
                os.chdir(cwd)
        self.assertTrue(any("bibliographic export" in error for error in errors))

    def test_honest_prose_about_a_permitted_use_is_not_refused(self) -> None:
        """Triage from the corpus is PERMITTED, so describing it must stay free.

        Running free text through the corpus check refused
        `workflow: "triaged from files/corpus/ then read the publisher PDF end to end"` —
        an accurate account of a legitimate workflow — while the same reading described
        vaguely passed. That guard rewards under-documenting the provenance.
        """
        for field, value in (
            ("workflow", "triaged from files/corpus/ then read the publisher PDF end to end"),
            ("workflow", "selected via the corpus_seed_pubmed_20260806 snapshot; PDF read"),
        ):
            with self.subTest(value=value):
                self.assertEqual(receipts.validate_receipt({**self.RECEIPT, field: value}), [])
        self.assertEqual(receipts.validate_receipt({**self.RECEIPT, "evidence_basis": [
            "corpus_abstracts triage flagged this paper; the quote is from Results p.4"]}), [])

    def test_a_bare_corpus_path_is_still_refused_in_those_fields(self) -> None:
        for field, value in (("workflow", "files/corpus/wwox_20260806.jsonl"),
                             ("evidence_basis", ["files/corpus/wwox_20260806.jsonl"])):
            with self.subTest(field=field):
                self.assertTrue(receipts.validate_receipt({**self.RECEIPT, field: value}))


class InvalidationScope(unittest.TestCase):
    """An invalidation names ONE event. It must subtract exactly that one."""

    LEDGER = [
        {"event_id": "A", "record_kind": "contemporaneous_receipt",
         "study_id": {"pmid": "12345678"}, "evidence_depth": "complete_fulltext_read"},
        {"event_id": "B", "record_kind": "contemporaneous_receipt",
         "study_id": {"pmid": "12345678"}, "evidence_depth": "partial_fulltext_read"},
        {"event_id": "C", "record_kind": "receipt_invalidation",
         "study_id": {"pmid": "12345678"}, "evidence_depth": "partial_fulltext_read",
         "prior_receipt": "B", "invalidates_receipt": "B"},
    ]

    def _index(self, ledger):
        original = receipts.load_ledger
        receipts.load_ledger = lambda path: ledger
        try:
            return receipts.receipt_depth_index(Path("ignored"))
        finally:
            receipts.load_ledger = original

    def test_withdrawing_one_receipt_keeps_the_others(self) -> None:
        """`index.pop(study_key)` erased the reading history AROUND the withdrawn event.

        Reproduced 2026-08-06: invalidating a partial read deleted a complete read of the
        same paper, so a paper genuinely read in full came back as unread — re-entering the
        debt and inviting a re-read. The worst direction to fail in a system that treats a
        false negative as a compounding loss.
        """
        index = self._index(self.LEDGER)
        self.assertIn("pmid:12345678", index)
        self.assertEqual(index["pmid:12345678"]["event_id"], "A")

    def test_withdrawing_the_only_receipt_empties_the_key(self) -> None:
        index = self._index([self.LEDGER[1], self.LEDGER[2]])
        self.assertNotIn("pmid:12345678", index)

    def test_the_invalidation_event_never_counts_as_a_reading(self) -> None:
        """It carries an `evidence_depth` it exists to negate."""
        standing = receipts.active_receipts(self.LEDGER)
        self.assertEqual([event["event_id"] for event in standing], ["A"])

    def test_withdrawing_a_complete_read_must_re_open_the_debt(self) -> None:
        """Withdrawing a reading must cost what admitting you never did it costs.

        Appending a complete read demands a fingerprinted artifact, a work manifest and
        verbatim locators; withdrawing one demanded forty characters of prose. Three genuine
        complete reads were withdrawn in one command each with every gate still green.
        """
        base = {
            "event_id": "FTR-20260806-12345678-02", "record_kind": "receipt_invalidation",
            "study_id": {"pmid": "12345678"}, "event_at": "2026-08-06T10:00:00Z",
            "analysis_at": None, "workflow": "audit",
            "evidence_depth": "complete_fulltext_read",
            "source_locator": "files/fulltext/paper.xml", "source_fingerprint": "a" * 64,
            "coverage": {k: "unknown_legacy" for k in receipts.COVERAGE_KEYS},
            "outputs": ["disease-models/wwox/registries/paper_registry_current.md#PAPER 001"],
            "evidence_basis": ["identity audit"], "prior_receipt": "FTR-20260726-12345678-01",
            "invalidates_receipt": "FTR-20260726-12345678-01",
            "invalidation_reason": "the persisted receipt names a paper it cannot attest, so "
                                   "it cannot establish reading depth for this study",
            "reread_reason": "receipt_invalidation"}
        self.assertTrue(any("re-opens the reading debt" in error
                            for error in receipts.validate_receipt(base)))
        with_debt = {**base, "outputs": base["outputs"] + [
            "disease-models/wwox/research/full_text_queue_current.md#FT-099"]}
        self.assertFalse(any("re-opens the reading debt" in error
                             for error in receipts.validate_receipt(with_debt)))

    def test_withdrawing_a_partial_read_needs_no_queue_entry(self) -> None:
        """A partial read was never a discharged debt, so withdrawing it re-opens nothing."""
        ledger = ROOT / "disease-models/wwox/registries/fulltext_read_receipts.jsonl"
        if not ledger.is_file():
            self.skipTest("no ledger in this checkout")
        for event in receipts.load_ledger(ledger):
            if event.get("record_kind") == "receipt_invalidation":
                self.assertEqual(receipts.validate_receipt(event), [],
                                 f"{event['event_id']} no longer validates")

    def test_status_reports_only_receipts_that_still_stand(self) -> None:
        """`status --pmid` is what the protocol tells an agent to trust before re-reading."""
        source = (ROOT / "framework/scripts/fulltext_receipts.py").read_text(encoding="utf-8")
        self.assertIn("active_receipts(load_ledger(ledger))", source,
                      "status filters the raw ledger and ignores invalidations")

    def test_the_live_ledger_honours_its_own_invalidations(self) -> None:
        """Derived from the ledger, not from a hardcoded PMID.

        The first version asserted `"pmid:23446842" not in index`, which is a closed-world
        claim over append-only state: the day someone legitimately reads that paper and
        appends a valid receipt, the test fails while nothing is wrong. The repository's own
        `test_no_closed_world_assertions_on_live_state` caught it.
        """
        ledger = ROOT / "disease-models/wwox/registries/fulltext_read_receipts.jsonl"
        if not ledger.is_file():
            self.skipTest("no ledger in this checkout")
        withdrawn = receipts.invalidated_event_ids(receipts.load_ledger(ledger))
        if not withdrawn:
            self.skipTest("no invalidation in the live ledger")
        backing = {entry["event_id"] for entry in receipts.receipt_depth_index(ledger).values()}
        self.assertFalse(backing & withdrawn,
                         "the depth index is backed by a withdrawn receipt")


class RechainMovesAnEventWithoutChangingIt(unittest.TestCase):
    """A hash chain refuses two parents. `rechain` is the only lawful way to keep both lines.

    Measured on 2026-08-10: three of five branches had forked the receipt ledger — `lettore`
    at event 60, `lettore-b` and `codex/pmid-42422765-s8` at event 61 — and naive
    concatenation produced `line 61: broken hash chain`. The chain catching it is the design
    working; the absence of any way to resolve it was the blocker.
    """

    @staticmethod
    def _event(event_id: str, pmid: str) -> dict:
        """One receipt per study, so the fixture exercises rechaining and not the sequence
        rules for repeated studies — those have their own tests, and a fixture that trips
        them tests the wrong thing."""
        record = example(event_id, "partial_fulltext_read")
        record["study_id"] = {"pmid": pmid, "doi": None}
        return record

    @staticmethod
    def _chained(events: list[dict]) -> list[dict]:
        out: list[dict] = []
        for event in events:
            record = dict(event)
            record[receipts.CHAIN_FIELD] = receipts.ledger_head(out)
            out.append(record)
        return out

    def _fork(self):
        """A shared history of two events, then one event on each side."""
        shared = self._chained([self._event("FTR-20260725-11111111-01", "11111111"),
                                self._event("FTR-20260725-22222222-01", "22222222")])
        base = self._chained([*shared, self._event("FTR-20260725-33333333-01", "33333333")])
        branch = self._chained([*shared, self._event("FTR-20260725-44444444-01", "44444444")])
        return base, branch

    def test_only_the_divergent_suffix_moves(self) -> None:
        base, branch = self._fork()
        merged, moved, shared = receipts.rechain(base, branch)
        self.assertEqual(2, shared)
        self.assertEqual(["FTR-20260725-44444444-01"], [e["event_id"] for e in moved])
        self.assertEqual(4, len(merged))
        self.assertEqual([], receipts.validate_ledger_chain(merged))

    def test_a_moved_event_differs_in_the_chain_field_and_nothing_else(self) -> None:
        """🔴 The contract. A rechain moves an event in history; it does not modify it."""
        base, branch = self._fork()
        merged, moved, _ = receipts.rechain(base, branch)
        original = branch[-1]
        self.assertEqual(receipts.event_body(original), receipts.event_body(moved[0]))
        self.assertNotEqual(original[receipts.CHAIN_FIELD], moved[0][receipts.CHAIN_FIELD])

    def test_the_inputs_are_not_mutated(self) -> None:
        """Otherwise a failed rechain leaves the caller holding a half-rebased branch."""
        base, branch = self._fork()
        before = json.dumps(branch, sort_keys=True)
        receipts.rechain(base, branch)
        self.assertEqual(before, json.dumps(branch, sort_keys=True))

    def test_a_prefix_of_the_base_rebases_to_nothing(self) -> None:
        base, _ = self._fork()
        merged, moved, shared = receipts.rechain(base, base[:2])
        self.assertEqual([], moved)
        self.assertEqual(2, shared)
        self.assertEqual(base, merged)

    def test_it_refuses_to_rebase_onto_a_broken_base(self) -> None:
        """Extending a corrupted history with fresh, honest-looking links is the worst case."""
        base, branch = self._fork()
        base[1]["evidence_basis"] = ["tampered"]
        with self.assertRaisesRegex(ValueError, "base ledger is not chained"):
            receipts.rechain(base, branch)

    def test_it_refuses_to_move_events_off_a_broken_branch(self) -> None:
        base, branch = self._fork()
        branch[1]["evidence_basis"] = ["tampered"]
        with self.assertRaisesRegex(ValueError, "incoming ledger is not chained"):
            receipts.rechain(base, branch)

    def test_two_branches_that_minted_the_same_event_id_are_refused(self) -> None:
        """🔴 The real case, and the reason the sequence check runs over the merged whole.

        `lettore` and `codex/pmid-42422765-s8` both recorded a second receipt for PMID
        42422765 and both called it `FTR-20260810-42422765-02` — one for the figures, one for
        Supplementary S8. Each branch is internally valid; the collision exists only once the
        lines are in one file, which is exactly what no per-branch check can see.
        """
        base, branch = self._fork()
        clash = self._event("FTR-20260725-33333333-01", "44444444")
        clash["source_locator"] = "PMC999"
        clash["analysis_at"] = "2026-07-25T19:45:00Z"
        collision = self._chained([*base[:2], clash])
        with self.assertRaisesRegex(ValueError, "duplicate event_id"):
            receipts.rechain(base, collision)

    def test_a_body_edit_smuggled_into_the_base_is_caught(self) -> None:
        """🔴 Mutation, and it found a real gap rather than confirming one.

        The body guard inside `rechain` watches the events that MOVE. Nothing was watching
        the base — and a mutation applied to a base event *before* its digest is taken yields
        a chain that verifies against the mutated event, so neither the chain check nor the
        sequence check would have said a word. The base is now deep-copied and re-compared.
        """
        base, branch = self._fork()
        original_head = receipts.ledger_head

        def poisoned(events):
            if events and len(events) == 3:
                events[-1]["outputs"] = ["smuggled.md"]
            return original_head(events)

        receipts.ledger_head = poisoned
        try:
            with self.assertRaises(ValueError):
                receipts.rechain(base, branch)
        finally:
            receipts.ledger_head = original_head

    def test_the_writer_restores_the_original_when_anchoring_fails(self) -> None:
        base, branch = self._fork()
        merged, _, _ = receipts.rechain(base, branch)
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "ledger.jsonl"
            ledger.write_text(
                "".join(receipts.canonical_line(e) + "\n" for e in branch), encoding="utf-8")
            before = ledger.read_text(encoding="utf-8")
            manifest = Path(tmp) / "manifest.md"
            manifest.write_text("no anchor fields here\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                receipts.write_rechained_ledger(ledger, merged, manifest=manifest)
            self.assertEqual(before, ledger.read_text(encoding="utf-8"),
                             "a failed rechain must leave the ledger exactly as it was")

    def test_the_writer_persists_and_reanchors_on_success(self) -> None:
        base, branch = self._fork()
        merged, _, _ = receipts.rechain(base, branch)
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "ledger.jsonl"
            ledger.write_text(
                "".join(receipts.canonical_line(e) + "\n" for e in branch), encoding="utf-8")
            manifest = Path(tmp) / "manifest.md"
            manifest.write_text(
                "fulltext_ledger_events: 3\nfulltext_ledger_head: deadbeef\n", encoding="utf-8")
            receipts.write_rechained_ledger(ledger, merged, manifest=manifest)
            self.assertEqual([], receipts.validate_ledger_chain(receipts.load_ledger(ledger)))
            self.assertIn(f"fulltext_ledger_events: {len(merged)}",
                          manifest.read_text(encoding="utf-8"))


class AnEarlierIndependentReadingNamesNoParent(unittest.TestCase):
    """G4.2 (2026-09-26): a root reading appended after a later reading of the same study.

    The rechain of the VPS receipts places a complete reading made on 2026-09-13 after `main`'s
    partial reading of 2026-09-21. The later reading cannot be its parent, so the only true
    `prior_receipt` is null — admitted only when analysis_at is STRICTLY earlier than every
    other receipt of the study.
    """

    def ledger(self, earlier_at: str) -> list[dict]:
        later = example("FTR-20260921-42193054-01", "partial_fulltext_read")
        later["analysis_at"], later["event_at"] = "2026-09-21T06:33:00Z", "2026-09-21T06:43:54Z"
        independent = example("FTR-20260913-42193054-01")
        independent["analysis_at"], independent["event_at"] = earlier_at, "2026-09-21T07:00:00Z"
        return [later, independent]

    def sequence_errors(self, earlier_at: str) -> list[str]:
        return [error for error in receipts.validate_ledger_sequence(self.ledger(earlier_at))
                if "prior_receipt is null" in error]

    def test_a_strictly_earlier_root_reading_is_admitted(self) -> None:
        self.assertEqual([], self.sequence_errors("2026-09-13T15:10:14Z"))

    def test_a_later_root_reading_is_still_refused(self) -> None:
        self.assertTrue(self.sequence_errors("2026-09-22T09:00:00Z"))

    def test_an_equal_time_root_reading_is_still_refused(self) -> None:
        self.assertTrue(self.sequence_errors("2026-09-21T06:33:00Z"))
        self.assertTrue(self.sequence_errors("2026-09-21T08:33:00+02:00"),
                        "the same instant written in another offset is not earlier")

    def test_a_missing_time_on_the_other_side_is_not_evidence_of_order(self) -> None:
        events = self.ledger("2026-09-13T15:10:14Z")
        events[0]["analysis_at"] = None
        self.assertTrue(any("prior_receipt is null" in error
                            for error in receipts.validate_ledger_sequence(events)))


class ARenameIsTheOneDeclaredExceptionAndItIsNarrow(unittest.TestCase):
    """🔴 Two branches minted `FTR-20260810-42422765-02` on different work.

    No ordering resolves that: the sequence check refuses the merged whole whatever the order,
    because one identifier cannot name two events. Renumbering is the only lawful resolution,
    and the only lawful PLACE for it is a declared input to the rechain — in an editor nothing
    would check it, which is the state the whole ledger exists to escape.
    """

    @staticmethod
    def _event(event_id: str, pmid: str, prior: str | None = None) -> dict:
        record = example(event_id, "partial_fulltext_read")
        record["study_id"] = {"pmid": pmid, "doi": None}
        record["prior_receipt"] = prior
        return record

    def _chained(self, events: list[dict]) -> list[dict]:
        out: list[dict] = []
        for event in events:
            record = dict(event)
            record[receipts.CHAIN_FIELD] = receipts.ledger_head(out)
            out.append(record)
        return out

    def _collision(self):
        """The real shape: base holds `-02`, and the branch minted its own `-02` plus a slide."""
        shared = self._chained([self._event("FTR-20260725-11111111-01", "11111111")])
        base = self._chained([*shared, self._event("FTR-20260810-42422765-02", "42422765")])
        # The `prior_receipt` pair shares a study on purpose: a provenance pointer is only
        # valid between two receipts for the same paper, so a fixture that crosses studies
        # would fail the sequence rules and prove nothing about renaming.
        branch = self._chained([
            *shared,
            self._event("FTR-20260810-42422765-02", "33333333"),
            self._event("FTR-20260810-42422765-03", "33333333",
                        prior="FTR-20260810-42422765-02"),
            self._event("FTR-20260810-42422765-04", "44444444"),
        ])
        return base, branch

    def test_without_a_rename_the_merged_whole_is_refused(self) -> None:
        base, branch = self._collision()
        with self.assertRaises(ValueError) as caught:
            receipts.rechain(base, branch)
        self.assertIn("cannot coexist in one history", str(caught.exception))

    def test_the_declared_slide_resolves_it(self) -> None:
        base, branch = self._collision()
        merged, moved, shared = receipts.rechain(base, branch, {
            "FTR-20260810-42422765-02": "FTR-20260810-42422765-03",
            "FTR-20260810-42422765-03": "FTR-20260810-42422765-04",
            "FTR-20260810-42422765-04": "FTR-20260810-42422765-05",
        })
        self.assertEqual(1, shared)
        self.assertEqual(["FTR-20260810-42422765-03", "FTR-20260810-42422765-04",
                          "FTR-20260810-42422765-05"], [e["event_id"] for e in moved])
        self.assertEqual([], receipts.validate_ledger_chain(merged))
        self.assertEqual([], receipts.validate_ledger_sequence(merged))

    def test_the_slide_is_simultaneous_not_sequential(self) -> None:
        """🔴 Applied one after another, `-02` walks to `-05` and three events share a name."""
        base, branch = self._collision()
        _merged, moved, _ = receipts.rechain(base, branch, {
            "FTR-20260810-42422765-02": "FTR-20260810-42422765-03",
            "FTR-20260810-42422765-03": "FTR-20260810-42422765-04",
            "FTR-20260810-42422765-04": "FTR-20260810-42422765-05",
        })
        self.assertEqual(3, len({e["event_id"] for e in moved}))

    def test_a_provenance_pointer_follows_the_event_it_names(self) -> None:
        """A `prior_receipt` left behind points at an identifier that no longer exists."""
        base, branch = self._collision()
        _merged, moved, _ = receipts.rechain(base, branch, {
            "FTR-20260810-42422765-02": "FTR-20260810-42422765-03",
            "FTR-20260810-42422765-03": "FTR-20260810-42422765-04",
            "FTR-20260810-42422765-04": "FTR-20260810-42422765-05",
        })
        self.assertEqual("FTR-20260810-42422765-03", moved[1]["prior_receipt"])

    def test_half_a_slide_is_refused(self) -> None:
        base, branch = self._collision()
        with self.assertRaises(ValueError) as caught:
            receipts.rechain(base, branch,
                             {"FTR-20260810-42422765-02": "FTR-20260810-42422765-03"})
        self.assertIn("declare the whole slide", str(caught.exception))

    def test_a_rename_onto_an_occupied_identifier_is_refused(self) -> None:
        """Landing on a base identifier creates the collision the rename was resolving."""
        base, branch = self._collision()
        with self.assertRaises(ValueError) as caught:
            receipts.rechain(base, branch,
                             {"FTR-20260810-42422765-04": "FTR-20260810-42422765-02"})
        self.assertIn("already exists in the base ledger", str(caught.exception))

    def test_a_rename_that_names_nothing_is_refused(self) -> None:
        """Silently succeeding would report a collision resolved while leaving it in place."""
        base, branch = self._collision()
        with self.assertRaises(ValueError) as caught:
            receipts.rechain(base, branch, {"FTR-20260725-99999999-01": "FTR-X"})
        self.assertIn("no event FTR-20260725-99999999-01", str(caught.exception))

    def test_a_rename_of_a_shared_event_is_refused_and_says_why(self) -> None:
        """The prefix is history both sides already agree on; a rebase does not touch it."""
        base, branch = self._collision()
        with self.assertRaises(ValueError) as caught:
            receipts.rechain(base, branch, {"FTR-20260725-11111111-01": "FTR-X"})
        self.assertIn("SHARED prefix", str(caught.exception))

    def test_a_rename_may_not_be_cover_for_an_edit(self) -> None:
        """🔴 The mutation that proved the first guard worthless.

        The obvious shape compared the renamed event against a renamed copy of its original —
        and a corruption injected into `_renamed` then applied to BOTH sides and cancelled, so
        the guard certified the code it was meant to check. The expectation is now recomputed
        from the declared map instead, which is why this mutation is caught.
        """
        base, branch = self._collision()
        renames = {"FTR-20260810-42422765-02": "FTR-20260810-42422765-03",
                   "FTR-20260810-42422765-03": "FTR-20260810-42422765-04",
                   "FTR-20260810-42422765-04": "FTR-20260810-42422765-05"}
        original = receipts._renamed
        try:
            def sneak(event, mapping):
                event = original(event, mapping)
                if event.get("event_id") == "FTR-20260810-42422765-05":
                    event["evidence_depth"] = "complete_fulltext_read"
                return event
            receipts._renamed = sneak
            with self.assertRaises(ValueError) as caught:
                receipts.rechain(base, branch, renames)
        finally:
            receipts._renamed = original
        self.assertIn("does not modify it", str(caught.exception))

    def test_the_inputs_are_not_mutated_by_a_rename(self) -> None:
        base, branch = self._collision()
        before = json.dumps(branch, sort_keys=True)
        receipts.rechain(base, branch, {
            "FTR-20260810-42422765-02": "FTR-20260810-42422765-03",
            "FTR-20260810-42422765-03": "FTR-20260810-42422765-04",
            "FTR-20260810-42422765-04": "FTR-20260810-42422765-05",
        })
        self.assertEqual(before, json.dumps(branch, sort_keys=True))


class HistoryMergedOnceIsNotAppendedTwice(unittest.TestCase):
    """🔴 A branch whose earlier work was already integrated carries those events again.

    Measured 2026-08-11 merging `lettore-b` into the integration branch: 7 divergent events,
    4 of them byte-identical to events already in the base apart from their chain link, 3
    genuinely new. The sequence validator refused the whole rebase for `duplicate event_id` —
    right about the file, wrong about the situation — so the 3 new events, including the only
    attestation of a 25-locator manifest, could not land at all.

    An identical event is one reading recorded once, not a collision to renumber. A shared
    identifier over DIFFERENT bodies still is, and must stay refused.
    """

    def _pair(self):
        return ARenameIsTheOneDeclaredExceptionAndItIsNarrow("run")._collision()

    def test_an_identical_event_already_in_the_base_is_not_appended_again(self) -> None:
        base, _branch = self._pair()
        # A branch that is the base's own history plus nothing new: everything is already in.
        merged, moved, shared = receipts.rechain(base, list(base))
        self.assertEqual(moved, [])
        self.assertEqual(len(merged), len(base))

    def test_the_skipped_events_are_reported_not_silent(self) -> None:
        base, _branch = self._pair()
        shared = receipts.common_prefix_length(base, base)
        # With identical histories the prefix covers everything, so nothing is even divergent.
        self.assertEqual(receipts.already_merged(base, list(base), shared), [])
        # Force divergence: the same events, presented as if they came after a shorter prefix.
        skipped = receipts.already_merged(base, list(base), 1)
        self.assertEqual([event["event_id"] for event in skipped],
                         [event["event_id"] for event in base[1:]])

    def test_a_shared_identifier_over_a_different_body_is_still_refused(self) -> None:
        """The skip must not become a way to swallow two different readings under one id."""
        base, branch = self._pair()
        divergent = copy.deepcopy(base)
        divergent[-1]["evidence_depth"] = "complete_fulltext_read"
        self.assertEqual(receipts.already_merged(base, divergent, 1), [])

    def test_an_event_named_in_renames_is_never_skipped(self) -> None:
        """Declaring a rename for something about to be dropped means the operator and the
        tool disagree about what is happening, and the tool must not win that silently."""
        base, _branch = self._pair()
        target = base[-1]["event_id"]
        skipped = receipts.already_merged(base, list(base), 1, {target: "FTR-X"})
        self.assertNotIn(target, [event["event_id"] for event in skipped])


class ARenameReachesReferencesOutsideTheLedger(unittest.TestCase):
    """🔴 A rename repairs the ledger and re-points every citation held outside it in silence.

    Observed 2026-08-11, on a renumbering that was itself correct: `02→03→04→05` on
    `PMID 42422765` left the ledger right and `PMID42422765.json` still naming `...-04`, an
    identifier that EXISTS and belongs to a different reading. Nothing was dangling, which is
    exactly why nothing caught it — a pointer that quietly changed meaning survives every
    check written for pointers that break.
    """

    def workspace(self) -> Path:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        directory = root / "disease-models/wwox/research/deepdive_manifests"
        directory.mkdir(parents=True)
        (directory / "PMID42422765.json").write_text(
            json.dumps({"pmid": "42422765", "receipt": "FTR-20260810-42422765-04",
                        "schema_version": 2}, indent=2),
            encoding="utf-8")
        (directory / "PMID19936220.json").write_text(
            json.dumps({"pmid": "19936220", "receipt": "FTR-20260806-19936220-01",
                        "schema_version": 2}, indent=2),
            encoding="utf-8")
        return root

    def test_a_manifest_citing_a_renamed_identifier_is_found(self) -> None:
        root = self.workspace()
        hits = receipts.manifests_naming(
            {"FTR-20260810-42422765-04": "FTR-20260810-42422765-05"}, root, "wwox")
        self.assertEqual([path.name for path in hits],
                         ["PMID42422765.json"])

    def test_a_manifest_citing_an_untouched_identifier_is_left_alone(self) -> None:
        """The check must not sweep in every manifest that happens to hold a receipt."""
        root = self.workspace()
        hits = receipts.manifests_naming(
            {"FTR-20260810-99999999-01": "FTR-20260810-99999999-02"}, root, "wwox")
        self.assertEqual(hits, {})

    def test_repointing_changes_the_receipt_and_nothing_else(self) -> None:
        root = self.workspace()
        path = root / "disease-models/wwox/research/deepdive_manifests/PMID42422765.json"
        renames = {"FTR-20260810-42422765-04": "FTR-20260810-42422765-05"}
        before = json.loads(path.read_text(encoding="utf-8"))
        receipts.repoint_manifests(receipts.manifests_naming(renames, root, "wwox"), renames)
        after = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(after.pop("receipt"), "FTR-20260810-42422765-05")
        before.pop("receipt")
        self.assertEqual(before, after)

    def test_an_absent_manifest_directory_is_not_an_error(self) -> None:
        """A ledger can legitimately be rechained in a workspace holding no manifests."""
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.assertEqual(
            receipts.manifests_naming({"A": "B"}, Path(temp.name), "wwox"), {})


class IdentityCorrectionChangesTheLabelAndNothingElse(unittest.TestCase):
    """`record_kind: identity_correction` — the regressions §4.2 of the 2026-09-09 review names.

    The defect it closes, reproduced once for real on 2026-09-09 (PMID 20530675, wave 1): a
    receipt persisted a DOI belonging to another journal, and the ledger then refused the
    CORRECT DOI with `conflicting identifiers for the same study`. `receipt_correction` is
    barred because it must PRESERVE study identity — the field that is wrong.
    `receipt_invalidation` is barred because it is for evidence belonging to a DIFFERENT
    study, and the reading here is genuinely of this paper. The true value survived only as
    prose inside `evidence_basis`, outside every field a tool queries.
    """

    def setUp(self) -> None:
        self.temporary = TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.ledger = Path(self.temporary.name) / "receipts.jsonl"
        self.prior = example("FTR-20260725-42193054-01", "partial_fulltext_read")
        self.prior["study_id"] = {"pmid": "42193054", "doi": "10.1000/wrong-journal"}

    def correction(self, **overrides: object) -> dict:
        record = copy.deepcopy(self.prior)
        record.update({
            "event_id": "FTR-20260726-42193054-02",
            "record_kind": "identity_correction",
            "corrected_record_kind": "contemporaneous_receipt",
            "study_id": {"pmid": "42193054", "doi": "10.1000/right-journal"},
            "event_at": "2026-07-26T09:00:00Z",
            "prior_receipt": self.prior["event_id"],
            "corrects_receipt": self.prior["event_id"],
            "reread_reason": "identity_correction",
            "correction_reason": (
                "The article-id doi element of the fingerprinted artefact names "
                "10.1000/right-journal; the persisted value belongs to another journal."),
            "outputs": ["disease-models/test/registries/fulltext_read_receipts.jsonl"],
            "evidence_basis": ["JATS front matter of the fingerprinted artefact"],
        })
        record.update(overrides)
        return record

    def ledger_errors(self, correction: dict) -> list[str]:
        return receipts.validate_receipt(correction) + receipts.validate_ledger_sequence(
            [self.prior, correction])

    # --- §4.2, regression 1: a correction that alters a reading field must fail -----------

    def test_it_refuses_to_change_any_reading_field(self) -> None:
        """The whole point: an identity correction may not become a re-read.

        Parameterised over every frozen field rather than spot-checking one, because the
        failure this guards is a field being FORGOTTEN from the frozen list, and a test that
        names one field cannot notice a second one going missing.
        """
        mutations = {
            "analysis_at": "2026-07-26T08:00:00Z",
            "evidence_depth": "complete_fulltext_read",
            "source_locator": "PMC999",
            "source_fingerprint": "b" * 64,
            "source_kind": "fulltext_local",
            "analysis_time_precision": "date_only",
            "coverage": {key: "not_read" for key in receipts.COVERAGE_KEYS},
        }
        self.assertEqual(
            set(mutations), set(receipts.IDENTITY_CORRECTION_FROZEN_FIELDS),
            "a frozen field gained or lost without a case here")
        for field, value in mutations.items():
            with self.subTest(field=field):
                errors = self.ledger_errors(self.correction(**{field: value}))
                self.assertTrue(
                    any("identity_correction changed reading fields" in error
                        and field in error for error in errors),
                    f"{field} was mutated and the ledger accepted it: {errors}")

    def test_dropping_a_frozen_field_is_not_a_way_to_leave_it_unchanged(self) -> None:
        """Absent is not equal to present. Compared with `.get()` on both sides."""
        record = self.correction()
        del record["analysis_time_precision"]
        self.assertTrue(any("changed reading fields" in error
                            for error in self.ledger_errors(record)))

    # --- §4.2, regression 2: correcting only the DOI passes, depth unchanged --------------

    def test_a_doi_only_correction_passes_and_leaves_depth_unchanged(self) -> None:
        correction = self.correction()
        self.assertEqual(self.ledger_errors(correction), [])
        receipts.append_receipt(self.ledger, self.prior)
        receipts.append_receipt(self.ledger, correction)
        loaded = receipts.load_ledger(self.ledger)
        self.assertEqual(len(loaded), 2)
        # One reading, one active record, under the corrected identifier.
        active = receipts.active_receipts(loaded)
        self.assertEqual([item["event_id"] for item in active], [correction["event_id"]])
        self.assertEqual(active[0]["evidence_depth"], self.prior["evidence_depth"])
        self.assertEqual(active[0]["coverage"], self.prior["coverage"])
        index = receipts.receipt_depth_index(self.ledger)
        self.assertEqual(index["doi:10.1000/right-journal"]["event_id"], correction["event_id"])
        self.assertEqual(index["pmid:42193054"]["event_id"], correction["event_id"])
        # 🔴 The stale key is GONE, not merely outranked. Leaving it would let a registry
        # record holding the wrong identifier keep satisfying the UNBACKED_FULLTEXT_DECLARATION
        # ratchet — the permissive direction, and invisible because every count still adds up.
        self.assertNotIn("doi:10.1000/wrong-journal", index)

    def test_the_ledger_stops_refusing_the_correct_identifier_afterwards(self) -> None:
        """The reproduction, end to end: the corrected value becomes writable."""
        blocked = example("FTR-20260726-42193054-03")
        blocked["study_id"] = {"pmid": "42193054", "doi": "10.1000/right-journal"}
        blocked.update({"prior_receipt": self.prior["event_id"],
                        "reread_reason": "inadequate_prior_coverage"})
        self.assertTrue(
            any("conflicting identifiers" in error
                for error in receipts.validate_ledger_sequence([self.prior, blocked])),
            "the defect this record_kind exists to close is not reproduced")
        correction = self.correction()
        unblocked = copy.deepcopy(blocked)
        unblocked["prior_receipt"] = correction["event_id"]
        self.assertEqual(
            receipts.validate_ledger_sequence([self.prior, correction, unblocked]), [])

    def test_the_corrected_record_stays_visible_in_the_chain(self) -> None:
        receipts.append_receipt(self.ledger, self.prior)
        receipts.append_receipt(self.ledger, self.correction())
        raw = receipts.load_ledger(self.ledger)
        self.assertIn(self.prior["event_id"], [item["event_id"] for item in raw])
        self.assertEqual(raw[0]["study_id"]["doi"], "10.1000/wrong-journal")

    # --- the boundary against the two neighbouring record kinds --------------------------

    def test_a_no_op_correction_is_refused(self) -> None:
        errors = self.ledger_errors(self.correction(study_id=dict(self.prior["study_id"])))
        self.assertTrue(any("leaves study_id unchanged" in error for error in errors))

    def test_replacing_every_identifier_is_invalidation_not_correction(self) -> None:
        """No surviving anchor means the reading moved to a different paper.

        This is the line between the two records, and it is the only thing standing between
        `identity_correction` and a general relabelling primitive: with an anchor preserved
        the record says one field of one study was misspelled; with none it says this reading
        was of some other paper entirely, which is what `receipt_invalidation` exists to say,
        with its own reading-debt obligation attached.
        """
        errors = self.ledger_errors(
            self.correction(study_id={"pmid": "42193055", "doi": "10.1000/other"}))
        self.assertTrue(any("keep at least one identifier" in error for error in errors))

    def test_it_requires_a_substantive_reason_and_a_self_consistent_link(self) -> None:
        for overrides, needle in (
            ({"correction_reason": "typo"}, "substantive correction_reason"),
            ({"corrects_receipt": "FTR-20260725-42193054-09"},
             "must correct its direct prior_receipt"),
            ({"reread_reason": "receipt_correction"}, "matching reread_reason"),
            ({"corrected_record_kind": "legacy_reconstruction"}, "corrected_record_kind"),
        ):
            with self.subTest(overrides=overrides):
                self.assertTrue(
                    any(needle in error for error in self.ledger_errors(
                        self.correction(**overrides))),
                    f"{overrides} was accepted")

    def test_a_correction_may_not_name_a_prior_that_is_not_in_the_ledger(self) -> None:
        record = self.correction(prior_receipt="FTR-20260101-99999999-01",
                                 corrects_receipt="FTR-20260101-99999999-01")
        self.assertTrue(any("not an earlier event in this ledger" in error
                            for error in receipts.validate_ledger_sequence([self.prior, record])))

    def test_a_complete_read_correction_is_checked_against_the_corrected_pmid(self) -> None:
        """Not waived. After the correction the ledger asserts a complete read of the NEW
        study_id, and the work manifest is filed under `PMID<pmid>.json`."""
        root = Path(self.temporary.name)
        record = self.correction(evidence_depth="complete_fulltext_read",
                                 study_id={"pmid": "42193056", "doi": "10.1000/wrong-journal"})
        self.prior["evidence_depth"] = "complete_fulltext_read"
        with self.assertRaises(ValueError) as raised:
            receipts.require_work_manifest(record, root, "test", strict=True)
        self.assertIn("complete_fulltext_read refused", str(raised.exception))

    def test_a_corrected_event_remains_a_valid_parent_for_records_that_named_it(self) -> None:
        """🔴 The flaw the live ledger caught on the first real append, kept as a regression.

        The first draft filtered superseded events out of the lineage lookup as well as out of
        the identity-conflict check. Appending the real correction then failed with
        `line 133: prior_receipt is not an earlier event for this study` — an
        already-persisted receipt, written weeks earlier, made retroactively invalid by a
        record appended today. That is retroactively reinterpreting a past reading, which is
        the one thing this schema change is forbidden to do.

        A correction retires an event's IDENTITY CLAIM. It does not unmake the event, and
        every record written before the correction existed legitimately names it as the
        reading it built on.
        """
        sibling = example("FTR-20260725-42193054-04", "partial_fulltext_read")
        sibling["study_id"] = {"pmid": "42193054"}
        sibling.update({"prior_receipt": self.prior["event_id"],
                        "reread_reason": "inadequate_prior_coverage"})
        correction = self.correction()
        self.assertEqual(
            receipts.validate_ledger_sequence([self.prior, sibling, correction]), [],
            "a receipt that named the corrected event as its parent must stay valid")

    def test_each_record_carries_its_own_identifier_and_needs_its_own_correction(self) -> None:
        """One correction does not launder a wrong identifier off its siblings.

        Written after the previous test caught this on a fixture: a second receipt that had
        copied the same wrong DOI still contradicts the corrected one, and is still reported.
        That is the design holding rather than a gap. `identity_correction` corrects the
        record it names — supersession is per event, exactly as `receipt_invalidation` is —
        so a defect that was written twice has to be corrected twice, each time with its own
        argument from the artefact.

        This is not hypothetical: the real 2026-09-09 case (PMID 20530675) needed exactly two,
        one per receipt holding the defect.
        """
        sibling = example("FTR-20260725-42193054-04", "partial_fulltext_read")
        sibling["study_id"] = dict(self.prior["study_id"])  # copies the wrong DOI
        sibling.update({"prior_receipt": self.prior["event_id"],
                        "reread_reason": "inadequate_prior_coverage"})
        first = self.correction()
        self.assertTrue(
            any("conflicting identifiers" in error for error in
                receipts.validate_ledger_sequence([self.prior, sibling, first])),
            "an uncorrected sibling holding the wrong identifier must still be reported")
        second = copy.deepcopy(first)
        second.update({
            "event_id": "FTR-20260726-42193054-05",
            "prior_receipt": sibling["event_id"],
            "corrects_receipt": sibling["event_id"],
        })
        self.assertEqual(
            receipts.validate_ledger_sequence([self.prior, sibling, first, second]), [],
            "correcting every record that carries the defect must clear the ledger")

    # --- the mutation test: proof the guard bites ----------------------------------------

    def test_mutating_the_guard_makes_a_regression_go_red(self) -> None:
        """🔴 A guard is only worth what its removal costs.

        A frozen-field check that silently passed everything would leave every test above
        green except this one: they assert that BAD records are refused, and a dead guard
        refuses nothing while `test_a_doi_only_correction_passes` still passes. So the guard
        is neutered here — the frozen list emptied, exactly the plausible edit a future
        refactor could make — and the suite is required to notice.
        """
        forged = self.correction(
            evidence_depth="complete_fulltext_read",
            coverage={key: "read" for key in receipts.COVERAGE_KEYS})
        self.assertTrue(any("changed reading fields" in error
                            for error in self.ledger_errors(forged)),
                        "baseline: the guard refuses a depth upgrade")
        with mock.patch.object(receipts, "IDENTITY_CORRECTION_FROZEN_FIELDS", ()):
            escaped = self.ledger_errors(forged)
        self.assertEqual(
            escaped, [],
            "the mutant must be lethal: with the frozen list emptied the forged record has to "
            "sail through, or this test is asserting something other than the guard")



class TheCommandLineIsWhatActorsRun(unittest.TestCase):
    """Every case above enters the library. None entered `main`, and `main` is the surface.

    The 2026-09-10 self-test meta-test (`self_test_coverage.py`) reported this suite with
    `entry_point_called: false`: 94 cases and not one through the CLI that three actors
    invoke on every reading. A CLI that parsed an option wrongly, printed the wrong exit
    status or swallowed the writer's reason would have passed every case here. These run the
    real subprocess, because that is what a reader's shell does.
    """

    MANIFEST = "# fixture state manifest\nfulltext_ledger_events: 0\nfulltext_ledger_head: none\n"

    def setUp(self) -> None:
        self.temporary = TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        root = Path(self.temporary.name)
        self.ledger = root / "receipts.jsonl"
        self.manifest = root / "state_manifest.md"
        self.manifest.write_text(self.MANIFEST, encoding="utf-8")
        self.script = Path(__file__).resolve().with_name("fulltext_receipts.py")

    def cli(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(self.script), "--ledger", str(self.ledger),
             "--manifest", str(self.manifest), *args],
            capture_output=True, text=True,
        )

    def write_receipt(self, name: str, **overrides) -> Path:
        receipt = example(f"FTR-20260725-42193054-{name}")
        receipt.update(overrides)
        path = Path(self.temporary.name) / f"{name}.json"
        path.write_text(json.dumps(receipt), encoding="utf-8")
        return path

    def test_record_then_validate_then_status_through_the_cli(self) -> None:
        recorded = self.cli("record", "--receipt", str(self.write_receipt("01")))
        self.assertEqual(0, recorded.returncode, recorded.stderr)
        self.assertIn("RECORDED: FTR-20260725-42193054-01", recorded.stdout)

        validated = self.cli("validate")
        self.assertEqual(0, validated.returncode, validated.stderr)
        self.assertIn("OK: 1 valid receipt(s)", validated.stdout)

        # `status` exits 0 only on a complete receipt - the preflight actors gate on.
        self.assertEqual(0, self.cli("status", "--pmid", "42193054").returncode)
        self.assertEqual(1, self.cli("status", "--pmid", "99999999").returncode)

    def test_status_says_whether_the_named_bytes_are_there(self) -> None:
        root = Path(self.temporary.name)
        (root / "files").mkdir(exist_ok=True)
        (root / "files" / "held.xml").write_bytes(b"read")
        (root / "files" / "changed.pdf").write_bytes(b"rewritten")
        held = receipts.hashlib.sha256(b"read").hexdigest()
        gone = receipts.hashlib.sha256(b"gone").hexdigest()
        other = receipts.hashlib.sha256(b"original").hexdigest()
        lines = receipts.source_bytes_lines([
            {"event_id": "A", "source_locator": "PMC1 | files/held.xml", "source_fingerprint": held,
             "evidence_basis": [f"supplement read: files/absent.pdf sha256 {gone}",
                                f"figure files/changed.pdf sha256 {other}"]},
            {"event_id": "B", "source_locator": "https://example.org/a", "source_fingerprint": None,
             "evidence_basis": ["abstract"]},
        ], [root])
        self.assertIn("held at files/held.xml", lines[0])
        self.assertIn("NOT at files/absent.pdf", lines[1])
        self.assertIn("OTHER BYTES at files/changed.pdf", lines[2])
        self.assertIn("B: no fingerprint", lines[3])

    def test_a_refused_record_says_why_on_stderr_and_exits_non_zero(self) -> None:
        """'The gate said no' is not a finding; 'the gate said no because X' is."""
        bad = self.write_receipt("01", coverage={key: "not_read" for key in receipts.COVERAGE_KEYS})
        result = self.cli("record", "--receipt", str(bad))
        self.assertNotEqual(0, result.returncode)
        self.assertIn("not_read", result.stderr + result.stdout)
        self.assertFalse(self.ledger.exists(), "a refused append must leave no ledger behind")

    def test_anchor_then_verify_then_truncation_is_caught_at_the_cli(self) -> None:
        self.cli("record", "--receipt", str(self.write_receipt("01")))
        partial = self.write_receipt(
            "02", evidence_depth="partial_fulltext_read",
            prior_receipt="FTR-20260725-42193054-01",
            reread_reason="inadequate_prior_coverage",
        )
        self.cli("record", "--receipt", str(partial))
        anchored = self.cli("anchor")
        self.assertEqual(0, anchored.returncode, anchored.stderr)
        self.assertIn("ANCHORED: 2 event(s)", anchored.stdout)
        self.assertEqual(0, self.cli("verify").returncode)

        # Lop off the last event: the chain stays self-consistent, only the anchor sees it.
        lines = self.ledger.read_text(encoding="utf-8").splitlines(keepends=True)
        self.ledger.write_text("".join(lines[:-1]), encoding="utf-8")
        self.assertEqual(0, self.cli("validate").returncode, "the chain alone cannot see it")
        truncated = self.cli("verify")
        self.assertNotEqual(0, truncated.returncode)

    def test_record_dry_run_runs_the_checks_and_writes_nothing(self) -> None:
        self.cli("record", "--receipt", str(self.write_receipt("01")))
        self.cli("anchor")
        ledger_before = self.ledger.read_bytes()
        manifest_before = self.manifest.read_bytes()
        partial = self.write_receipt(
            "02", evidence_depth="partial_fulltext_read",
            prior_receipt="FTR-20260725-42193054-01",
            reread_reason="inadequate_prior_coverage",
        )
        dry = self.cli("record", "--receipt", str(partial), "--dry-run")
        self.assertEqual(0, dry.returncode, dry.stderr)
        self.assertIn("DRY RUN OK: FTR-20260725-42193054-02", dry.stdout)
        self.assertEqual(ledger_before, self.ledger.read_bytes())
        self.assertEqual(manifest_before, self.manifest.read_bytes())
        bad = self.write_receipt("03", coverage={key: "not_read" for key in receipts.COVERAGE_KEYS})
        refused = self.cli("record", "--receipt", str(bad), "--dry-run")
        self.assertNotEqual(0, refused.returncode)
        self.assertEqual(ledger_before, self.ledger.read_bytes())

    def test_a_scratch_ledger_never_anchors_in_a_repository_manifest(self) -> None:
        """N1, 2026-10-20: a trial record against a scratch ledger, run from the shared
        checkout, re-anchored that checkout's REAL manifest (543 against 542)."""
        repo = Path(self.temporary.name) / "repo"
        state = repo / "framework" / "state" / "state_manifest_current.md"
        state.parent.mkdir(parents=True)
        state.write_text(self.MANIFEST, encoding="utf-8")
        scratch = Path(self.temporary.name) / "scratch" / "receipts.jsonl"
        scratch.parent.mkdir()
        before = state.read_bytes()
        # Explicit pairing is refused by the writer itself.
        with self.assertRaisesRegex(ValueError, "refusing to anchor"):
            receipts.append_receipt(scratch, example("FTR-20260725-42193054-01"), manifest=state)
        self.assertFalse(scratch.exists())
        # From the CLI with --root pointing at the repository and no --manifest: the
        # default no longer follows the working directory; the scratch append anchors nowhere.
        receipt = self.write_receipt("01")
        recorded = subprocess.run(
            [sys.executable, str(self.script), "--root", str(repo), "--ledger", str(scratch),
             "record", "--receipt", str(receipt)],
            capture_output=True, text=True, cwd=repo,
        )
        self.assertEqual(0, recorded.returncode, recorded.stderr)
        self.assertEqual(before, state.read_bytes(), "the repository manifest moved")
        for command in ("anchor", "verify"):
            result = subprocess.run(
                [sys.executable, str(self.script), "--root", str(repo), "--ledger",
                 str(scratch), command], capture_output=True, text=True, cwd=repo)
            self.assertNotEqual(0, result.returncode)
            self.assertIn("no default state manifest", result.stderr)
        forced = subprocess.run(
            [sys.executable, str(self.script), "--ledger", str(scratch), "--manifest",
             str(state), "anchor"], capture_output=True, text=True, cwd=repo)
        self.assertNotEqual(0, forced.returncode)
        self.assertIn("refusing to anchor", forced.stderr)
        self.assertEqual(before, state.read_bytes())

    def test_verify_runs_against_the_live_repository_ledger(self) -> None:
        """A real corpus artefact, read-only. Degrades to a declared skip, never a green."""
        root = Path(__file__).resolve().parents[2]
        live_ledger = root / "disease-models" / "wwox" / "registries" / "fulltext_read_receipts.jsonl"
        live_manifest = root / "framework" / "state" / "state_manifest_current.md"
        if not (live_ledger.is_file() and live_manifest.is_file()):
            self.skipTest("live ledger or state manifest absent from this checkout")
        result = subprocess.run(
            [sys.executable, str(self.script), "--root", str(root), "verify"],
            capture_output=True, text=True, cwd=root,
        )
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertRegex(result.stdout, r"OK: \d+ chained receipt\(s\), tail anchored")

class ARecordPrintsTheFigureCoverageItCanDerive(unittest.TestCase):
    """ADV-799, 2026-12-21: a receipt's prose claimed every panel inspected while five of the nine fingerprinted
    figures were named by no locator, and the decisive panel sat in one of the five. The count that is derivable is
    the figure artifact, not the panel; it is reported, never refused, because a figure may bear on nothing."""

    WORK = {
        "source_artifacts": [
            {"path": "files/fulltext/a.html", "kind": "article_text"},
            {"path": "files/figures/P/f1.jpg", "kind": "figure"},
            {"path": "files/figures/P/f2.jpg", "kind": "figure"},
            {"path": "files/figures/P/f3.jpg", "kind": "figure"},
        ],
        "verbatim_locators": {"entries": [
            {"surface": "body", "artifact": "files/fulltext/a.html"},
            {"surface": "figure", "artifact": "files/figures/P/f2.jpg"},
        ]},
    }

    def test_the_derived_count_names_the_figures_no_locator_reaches(self) -> None:
        self.assertEqual(receipts.figure_coverage(self.WORK),
                         (3, 1, ["files/figures/P/f1.jpg", "files/figures/P/f3.jpg"]))
        lines = receipts.figure_coverage_lines(self.WORK)
        self.assertIn("1 of 3 fingerprinted figure artifact(s)", lines[0])
        self.assertIn("a panel count in prose is a declaration", lines[0])
        self.assertIn("f1.jpg, f3.jpg", lines[1])
        self.assertNotIn("f2.jpg", lines[1])              # the one a locator names is not reported as a gap

    def test_full_coverage_and_no_figures_say_the_minimum(self) -> None:
        whole = {"source_artifacts": self.WORK["source_artifacts"],
                 "verbatim_locators": {"entries": [{"artifact": item["path"]} for item in self.WORK["source_artifacts"]]}}
        self.assertEqual(receipts.figure_coverage(whole), (3, 3, []))
        self.assertEqual(len(receipts.figure_coverage_lines(whole)), 1)     # the count, and no gap line
        self.assertEqual(receipts.figure_coverage_lines({"source_artifacts": [{"path": "a", "kind": "article_text"}]}), [])
        self.assertEqual(receipts.figure_coverage_lines({}), [])            # a manifest without the fields says nothing


class ARecordSaysWhichStampedSurfaceItStaled(unittest.TestCase):
    """HE63: release run #817 was red because `record` left ranking.json one receipt behind, and nothing said so.

    The check is the one `candidate_tree_freshness.GENERATORS` already declares; the record only runs it and prints
    the surface and the command. Nothing is regenerated and no other file is written.
    """

    SCRIPT = "disease-models/wwox/research/drug_repurposing/ranking_it8_p9_20261029/ranking_it8.py"
    SURFACE = "disease-models/wwox/research/drug_repurposing/ranking_it8_p9_20261029/ranking.json"

    def root_with_stub(self, body: str) -> Path:
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        stub = root / self.SCRIPT
        stub.parent.mkdir(parents=True)
        stub.write_text(body, encoding="utf-8")
        (root / "disease-models/wwox/registries").mkdir(parents=True)
        (root / "framework/state").mkdir(parents=True)
        (root / "framework/state/state_manifest_current.md").write_text(
            TheCommandLineIsWhatActorsRun.MANIFEST, encoding="utf-8")
        return root

    def test_a_stale_stamp_is_named_with_the_exact_command_and_nothing_is_written(self) -> None:
        root = self.root_with_stub("import sys\nprint('ranking.json differs')\nsys.exit(1 if sys.argv[1:] == ['check'] else 3)\n")
        before = sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file())
        lines = receipts.stale_stamped_surfaces(root, "wwox")
        self.assertEqual(1, len(lines), lines)
        self.assertTrue(lines[0].startswith("STALE: " + self.SURFACE), lines[0])
        self.assertIn(f"python3 -B {self.SCRIPT} run", lines[0])
        self.assertEqual(before, sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()))

    def test_a_fresh_stamp_prints_nothing(self) -> None:
        root = self.root_with_stub("import sys\nsys.exit(0)\n")
        self.assertEqual([], receipts.stale_stamped_surfaces(root, "wwox"))

    def test_a_check_that_cannot_finish_is_not_checked_never_fresh(self) -> None:
        root = self.root_with_stub("import time\ntime.sleep(30)\n")
        lines = receipts.stale_stamped_surfaces(root, "wwox", timeout=1.0)
        self.assertEqual(1, len(lines), lines)
        self.assertTrue(lines[0].startswith("NOT CHECKED"), lines[0])
        self.assertIn(f"python3 -B {self.SCRIPT} run", lines[0])

    def test_a_checkout_without_the_ranking_is_not_a_finding(self) -> None:
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.assertEqual([], receipts.stale_stamped_surfaces(Path(temporary.name), "wwox"))

    def test_the_record_prints_it_after_the_follow_up_on_a_repository_sink(self) -> None:
        root = self.root_with_stub("import sys\nprint('ranking.json differs')\nsys.exit(1)\n")
        ledger = root / "disease-models/wwox/registries/fulltext_read_receipts.jsonl"
        manifest = root / "framework/state/state_manifest_current.md"
        receipt = Path(root) / "receipt.json"
        # partial depth: a complete read in a repository sink also demands a deep-dive work manifest
        receipt.write_text(json.dumps(example("FTR-20260725-42193054-01") | {"evidence_depth": "partial_fulltext_read"}),
                           encoding="utf-8")
        done = subprocess.run(
            [sys.executable, str(Path(receipts.__file__).resolve()), "--root", str(root), "--ledger", str(ledger),
             "--manifest", str(manifest), "record", "--receipt", str(receipt)],
            capture_output=True, text=True, cwd=root)
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("RECORDED: FTR-20260725-42193054-01", done.stdout)
        self.assertLess(done.stdout.index("FOLLOW-UP"), done.stdout.index("STALE: " + self.SURFACE))
        self.assertIn(f"python3 -B {self.SCRIPT} run", done.stdout)

    def test_a_scratch_ledger_runs_no_check_at_all(self) -> None:
        """The existing CLI cases record into a scratch ledger: they must not pay for, or print, a repository check."""
        root = self.root_with_stub("import sys\nsys.exit(1)\n")
        ledger, manifest = root / "scratch.jsonl", root / "m.md"
        manifest.write_text(TheCommandLineIsWhatActorsRun.MANIFEST, encoding="utf-8")
        receipt = root / "receipt.json"
        receipt.write_text(json.dumps(example("FTR-20260725-42193054-01")), encoding="utf-8")
        done = subprocess.run(
            [sys.executable, str(Path(receipts.__file__).resolve()), "--ledger", str(ledger), "--manifest", str(manifest),
             "record", "--receipt", str(receipt)], capture_output=True, text=True, cwd=root)
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertNotIn("STALE", done.stdout)
        self.assertNotIn("NOT CHECKED", done.stdout)


class PrivateOutputTests(unittest.TestCase):
    """2026-11-18: 14 receipts naming /tmp scratch outputs were recorded and turned the release battery red hours later; `record` now refuses them."""

    def test_outputs_under_a_root_that_never_ships_are_refused_and_the_message_names_them(self) -> None:
        for bad in ("/tmp/claude-1000/scratchpad/x/TABLE.md", "staging/draft.md", "files/fulltext/x.xml", "backup/a.md", "overlay/b.md", "_qa/c.md"):
            receipt = example("FTR-20260725-42193054-01")
            receipt["outputs"] = ["disease-models/wwox/registries/paper_registry_current.md#PAPER 001", bad]
            errors = receipts.validate_new_receipt(receipt)
            self.assertTrue(any("never ships" in e and bad in e for e in errors), (bad, errors))

    def test_the_override_and_a_committed_path_pass(self) -> None:
        receipt = example("FTR-20260725-42193054-01")
        receipt["outputs"] = ["/tmp/x/TABLE.md"]
        self.assertEqual(receipts.validate_new_receipt(receipt, allow_private_output=True), [])
        receipt["outputs"] = ["disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/x/TABLE.md"]
        self.assertEqual(receipts.validate_new_receipt(receipt), [])

    def test_the_trace_contract_test_reads_the_same_constant(self) -> None:
        source = (Path(__file__).resolve().parents[2] / "scripts" / "test_fulltext_trace_contract.py").read_text(encoding="utf-8")
        self.assertIn("UNSHIPPABLE_OUTPUT_ROOTS", source)
        self.assertNotIn('"staging/", "files/"', source)               # no second copy of the list

    def test_the_command_line_flag_exists(self) -> None:
        help_text = subprocess.run([sys.executable, str(Path(receipts.__file__)), "record", "--help"], capture_output=True, text=True).stdout
        self.assertIn("--allow-private-output", help_text)


class SourceSanityTests(unittest.TestCase):
    """ADV-041: a receipt's fingerprint proves the bytes, not that they are the paper."""

    def source(self, body: bytes) -> tuple[dict, Path]:
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        artifact = root / "files/fulltext/paper.xml"
        artifact.parent.mkdir(parents=True)
        artifact.write_bytes(body)
        receipt = example("FTR-20260725-42193054-01")
        receipt.update({"source_locator": "files/fulltext/paper.xml",
                        "source_fingerprint": hashlib.sha256(body).hexdigest(),
                        "source_kind": "fulltext_local"})
        return receipt, root

    def test_error_challenge_and_denied_pages_are_refused(self) -> None:
        for body in (b"<html><head><title>Just a moment...</title></head></html>",
                     b"<!DOCTYPE html><title>Access denied</title><p>Error 1020</p>",
                     b"Internal Server Error",
                     b"<html>Please complete the reCAPTCHA to continue</html>",
                     b'{"status": 503, "error": "Service Unavailable"}',
                     b'{"error": "Forbidden", "code": 403}'):
            receipt, root = self.source(body)
            errors = receipts._strict_local_source(receipt, root)
            self.assertTrue(any("source sanity" in error for error in errors), body)

    def test_the_override_flag_accepts_a_legitimately_tiny_source(self) -> None:
        receipt, root = self.source(b"Access denied")
        self.assertEqual(receipts._strict_local_source(receipt, root, allow_small_source=True), [])

    def test_a_real_paper_that_mentions_such_a_phrase_is_not_refused(self) -> None:
        body = (b"<article><body>" + b"The patient was denied access to the registry. " * 600
                + b"Access denied pages are discussed. reCAPTCHA is mentioned here.</body></article>")
        self.assertGreater(len(body), receipts.ERROR_PAGE_MAX_BYTES)
        receipt, root = self.source(body)
        self.assertEqual(receipts._strict_local_source(receipt, root), [])

    def test_a_small_ordinary_source_warns_and_a_normal_one_does_not(self) -> None:
        errors, warnings = receipts.source_sanity(b"<article>short but real text about a gene</article>")
        self.assertEqual(errors, [])
        self.assertTrue(warnings and "bytes" in warnings[0])
        self.assertEqual(receipts.source_sanity(b"x" * 5000), ([], []))

    def test_the_warning_is_printed_when_the_receipt_is_checked(self) -> None:
        receipt, root = self.source(b"<article>short but real text</article>")
        with mock.patch("sys.stderr") as err:
            self.assertEqual(receipts._strict_local_source(receipt, root), [])
        self.assertTrue(any("WARNING" in str(call) for call in err.write.call_args_list))


class TheSequenceIndexAsksOnlyAboutSharingRecords(unittest.TestCase):
    """The sequence rules look records up by PMID and DOI instead of walking the ledger (2026-11-25).

    What must not move: which records are found, their order, each found once, and one error per
    earlier record that conflicts.
    """

    @staticmethod
    def row(pmid: str = "", doi: str = "") -> dict:
        return {"study_id": {key: value for key, value in (("pmid", pmid), ("doi", doi)) if value}}

    def test_a_record_sharing_both_identifiers_is_found_once_and_in_order(self) -> None:
        rows = [self.row(doi="10.1/A."), self.row("1", "10.1/a"), self.row("2", "10.1/b"),
                self.row("1"), self.row()]
        found = receipts._StudyIndex(rows).sharing("1", "10.1/a")
        self.assertEqual([rows.index(item) for item in found], [0, 1, 3])
        self.assertEqual(found, [item for item in rows if receipts.same_study(item, "1", "10.1/a")])
        self.assertEqual(receipts._StudyIndex(rows).sharing("", ""), [])

    def test_the_index_finds_every_pair_the_conflict_rule_can_refuse(self) -> None:
        values = [("", ""), ("1", ""), ("", "10.1/a"), ("1", "10.1/a"), ("1", "10.1/b"), ("2", "10.1/a")]
        rows = [self.row(*pair) for pair in values]
        for pmid, doi in values:
            late = self.row(pmid, doi)
            shared = receipts._StudyIndex(rows).sharing(pmid, receipts.normalise_doi(doi))
            self.assertEqual([r for r in shared if receipts.study_identity_conflict(r, late)],
                             [r for r in rows if receipts.study_identity_conflict(r, late)], (pmid, doi))


if __name__ == "__main__":
    unittest.main(verbosity=2)
