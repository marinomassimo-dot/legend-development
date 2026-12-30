#!/usr/bin/env python3
"""Validate, append and query LEGEND FULLTEXT_READ_RECEIPT JSONL ledgers.

The ledger is *append-only*, and that word is enforced, not asserted:

* every persisted event carries ``ledger_prev_hash``, the SHA-256 of the canonical
  serialization of the event before it, so rewriting or deleting any historical line
  breaks the chain of every line after it;
* the tail is anchored in the state manifest (event count + head digest), because a
  hash chain alone cannot detect *truncation* — lopping off the last events leaves a
  chain that is still internally consistent.

Together those two make silent history loss detectable. The residual, honest limit: an
editor who rewrites the ledger *and* the manifest anchor in the same breath is not caught
by arithmetic. That is a reviewable diff in a separate file, which is the point — the
integrity claim degrades to "visible in review", never to "invisible".
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))

import corpus_firewall as firewall  # noqa: E402

try:
    import fcntl
except ImportError:  # pragma: no cover - POSIX is required for fail-closed append locking
    fcntl = None


DEPTHS = {
    "retrieved_not_read": 0,
    "queried_not_full_read": 1,
    "abstract_only": 2,
    "partial_fulltext_read": 3,
    "complete_fulltext_read": 4,
}
COVERAGE_KEYS = {
    "abstract",
    "introduction",
    "methods",
    "results",
    "figures",
    "tables",
    "discussion",
    "limitations",
    "supplementary",
}
# Optional because the nine required keys are already anchored in 27 persisted events and an
# append-only ledger cannot be retro-fitted. `references` is added as a ratchet instead: new
# reads may declare it, and the self-eval reports its absence rather than rewriting history.
# It exists because the reference list is where multi-hop expansion starts, and on 2026-07-26
# a read declared `complete_fulltext_read` without ever enumerating it — losing the
# neuron-specific GSK3B isoform (PMID 20067585) that qualified its own inferences.
OPTIONAL_COVERAGE_KEYS = {"references"}
# `captions_only` is not a synonym for `read`. On 2026-07-26 the single most valuable finding
# of a deep dive — a supplementary figure whose panels contradict its own caption — was
# invisible at caption level and visible only in the raster image. A coverage vocabulary that
# cannot tell those two apart cannot distinguish a read that would have caught it.
COVERAGE_STATES = {"read", "captions_only", "not_present", "unavailable", "not_read", "unknown_legacy"}
REREAD_REASONS = {
    "first_read",
    "new_version_or_supplement",
    "inadequate_prior_coverage",
    "contradiction_or_retraction",
    "new_question_outside_prior_coverage",
    "adversarial_reanalysis",
    "explicit_operator_request",
    "receipt_correction",
    "receipt_invalidation",
    "identity_correction",
}
# The four kinds of row this ledger admits. Two record a reading; two are administrative and
# record something about a reading already written. Kept as a constant because the set was
# previously spelled inline inside `validate_receipt`, where adding a kind meant finding a
# literal rather than editing a vocabulary.
RECORD_KINDS = {
    "contemporaneous_receipt",
    "legacy_reconstruction",
    "receipt_invalidation",
    "identity_correction",
}
REQUIRED = {
    "event_id",
    "record_kind",
    "study_id",
    "event_at",
    "analysis_at",
    "workflow",
    "evidence_depth",
    "source_locator",
    "source_fingerprint",
    "coverage",
    "outputs",
    "evidence_basis",
    "prior_receipt",
    "reread_reason",
}
OPTIONAL_AUTHORED = {
    "source_kind", "analysis_time_precision", "invalidates_receipt", "invalidation_reason",
    "corrects_receipt", "correction_reason", "corrected_record_kind",
}
# The reading facts an `identity_correction` may not touch. `study_id` is deliberately absent —
# it is the one field the record exists to change — and `record_kind` is absent because the
# correcting row is itself of a different kind; the kind of the reading it stands in for is
# preserved verbatim in `corrected_record_kind`, so no consumer has to infer it.
#
# 🔴 Compared with `.get()` on BOTH sides, not with `in`. A prior that omits
# `analysis_time_precision` and a correction that supplies one would otherwise pass while
# adding a reading fact to a record that read nothing.
IDENTITY_CORRECTION_FROZEN_FIELDS = (
    "analysis_at",
    "evidence_depth",
    "source_locator",
    "source_fingerprint",
    "source_kind",
    "analysis_time_precision",
    "coverage",
)
SOURCE_KINDS = {"fulltext_local", "fulltext_remote", "abstract", "metadata", "corpus_export"}
ANALYSIS_TIME_PRECISIONS = {"second", "minute", "date_only", "unknown"}
# Stamped by the ledger writer, never authored by hand: an author describes a reading
# event, the ledger describes its own history. Keeping it out of REQUIRED means a skill
# or agent emits exactly the receipt documented in the protocol, with no integrity
# bookkeeping to get wrong.
CHAIN_FIELD = "ledger_prev_hash"
LEDGER_MANAGED = {CHAIN_FIELD}
# A locator with a path separator that is neither a URL nor a bare DOI is a local artifact.
# 🔴 A bibliographic export is not a document. The refusal must live HERE, in the writer, not
# only in a regression test: a test that is not run blocks nothing, and `record` appends and
# re-anchors the chain before any suite has a chance to object. Reviewed 2026-08-05, where a
# hand-built receipt naming `files/corpus/*.jsonl` as the document it read passed
# `validate_receipt()` with no complaint at all.
#
# Reviewed again 2026-08-06: recognising a corpus by NAME is a guard against accidents, not
# against the failure mode. `cp files/corpus/wwox.jsonl files/fulltext/paper.jsonl` defeats it
# completely, and nothing about the copy is unusual — it is what someone does when a check
# refuses them. So the definition now lives in `corpus_firewall`, which also asks what the
# file on disk actually IS. A rename does not turn abstracts into a paper.
CORPUS_ARTEFACT = firewall.CORPUS_ARTEFACT
ABSTRACT_ONLY_LOCATOR = re.compile(
    r"(?:https?://)?(?:www\.)?pubmed\.ncbi\.nlm\.nih\.gov/|"
    r"(?:https?://)?eutils\.ncbi\.nlm\.nih\.gov/entrez/eutils/|"
    r"(?:^|/)abstract(?:[/?#]|$)",
    re.IGNORECASE,
)

URL_LOCATOR = re.compile(r"^[a-z][a-z0-9+.-]*://", re.I)
DOI_LOCATOR = re.compile(r"^(?:https?://doi\.org/)?10\.\d{4,9}/\S+$", re.I)
LOCAL_ARTIFACT_SUFFIXES = {
    ".pdf", ".html", ".htm", ".txt", ".xml", ".json", ".md", ".docx"
}


def normalise_doi(value: Optional[str]) -> str:
    return (value or "").strip().lower().removeprefix("https://doi.org/").rstrip(".")


def default_ledger_path(root: Path, disease: str) -> Path:
    return root / "disease-models" / disease / "registries" / "fulltext_read_receipts.jsonl"


def canonical_line(receipt: dict[str, Any]) -> str:
    """The exact byte sequence a receipt occupies on disk."""
    return json.dumps(receipt, ensure_ascii=False, sort_keys=True)


def receipt_digest(receipt: dict[str, Any]) -> str:
    """SHA-256 over the whole persisted record, ``ledger_prev_hash`` included.

    Including the chain field is what makes the chain a chain: tampering with one link
    invalidates every link downstream of it, not merely the record that was edited.
    """
    return hashlib.sha256(canonical_line(receipt).encode("utf-8")).hexdigest()


def is_local_artifact(locator: str) -> bool:
    candidate = (locator or "").strip()
    if not candidate or DOI_LOCATOR.match(candidate):
        return False
    if candidate.lower().startswith("file://"):
        return True
    if URL_LOCATOR.match(candidate):
        return False
    return bool(
        "/" in candidate
        or "\\" in candidate
        or Path(candidate).suffix.lower() in LOCAL_ARTIFACT_SUFFIXES
    )


def ledger_head(receipts: list[dict[str, Any]]) -> Optional[str]:
    return receipt_digest(receipts[-1]) if receipts else None


def validate_ledger_chain(receipts: list[dict[str, Any]]) -> list[str]:
    """Verify that persisted history has only ever been appended to."""
    errors: list[str] = []
    expected: Optional[str] = None
    for number, receipt in enumerate(receipts, 1):
        if CHAIN_FIELD not in receipt:
            errors.append(f"line {number}: missing {CHAIN_FIELD}: the ledger is not chained")
        elif receipt[CHAIN_FIELD] != expected:
            errors.append(
                f"line {number}: broken hash chain: earlier history was rewritten or removed"
            )
        expected = receipt_digest(receipt)
    return errors


def _parse_lines(text: str, *, require_chain: bool = True) -> list[dict[str, Any]]:
    receipts: list[dict[str, Any]] = []
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            value = json.loads(line)
        except json.JSONDecodeError as error:
            raise ValueError(f"line {number}: invalid JSON: {error.msg}") from error
        if not isinstance(value, dict):
            raise ValueError(f"line {number}: receipt must be a JSON object")
        receipts.append(value)
    # Chain first, deliberately. Any in-place edit both breaks the chain *and* tends to
    # produce a receipt that fails field validation, and the two diagnoses are not equally
    # serious: "this record is malformed" is a defect, "the recorded past changed" is a
    # state you cannot reason from. Reporting the milder one first would let a history
    # rewrite be mistaken for a formatting slip and repaired in place.
    if require_chain:
        chain_errors = validate_ledger_chain(receipts)
        if chain_errors:
            raise ValueError("; ".join(chain_errors))
    for number, value in enumerate(receipts, 1):
        errors = validate_receipt(value)
        if errors:
            raise ValueError(f"line {number}: {'; '.join(errors)}")
    sequence_errors = validate_ledger_sequence(receipts)
    if sequence_errors:
        raise ValueError("; ".join(sequence_errors))
    return receipts


def load_ledger(
    path: Path, *, allow_missing: bool = False, require_chain: bool = True
) -> list[dict[str, Any]]:
    if not path.exists():
        if allow_missing:
            return []
        raise ValueError(f"ledger does not exist: {path}")
    return _parse_lines(path.read_text(encoding="utf-8"), require_chain=require_chain)


def _valid_datetime(value: Any) -> bool:
    if not isinstance(value, str) or not value.strip():
        return False
    candidate = value.strip()
    if candidate.endswith("Z"):
        candidate = candidate[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(candidate)
    except ValueError:
        return False
    return parsed.tzinfo is not None


def _parse_datetime(value: str) -> datetime:
    candidate = value.strip()
    if candidate.endswith("Z"):
        candidate = candidate[:-1] + "+00:00"
    return datetime.fromisoformat(candidate)


# Roots that never ship in the public edition (the ledger ships; these do not). A receipt whose `outputs` name a path under one of them promises a file
# a fresh clone does not have, and `scripts/test_fulltext_trace_contract.py` refuses it (it imports this constant: one rule, one place). `record` refuses it
# at write time since 2026-11-18, when 14 receipts naming /tmp scratch files reached main and turned the release battery red hours later.
UNSHIPPABLE_OUTPUT_ROOTS = ("staging/", "files/", "backup/", "tmp/", "overlay/", "_qa/")


def private_output_errors(receipt: Any) -> list[str]:
    outputs = receipt.get("outputs") if isinstance(receipt, dict) else None
    bad = [o for o in (outputs or []) if isinstance(o, str) and any(root in o for root in UNSHIPPABLE_OUTPUT_ROOTS)]
    if not bad:
        return []
    return ["outputs name a path under a root that never ships (" + ", ".join(UNSHIPPABLE_OUTPUT_ROOTS) + "): " + "; ".join(bad[:3])
            + (f" (+{len(bad) - 3} more)" if len(bad) > 3 else "")
            + ". Name the committed file the reading landed in, or pass --allow-private-output for a named exception"]


def validate_new_receipt(receipt: Any, allow_private_output: bool = False) -> list[str]:
    """Rules applied to a receipt being WRITTEN, never to one already in the ledger.

    History is grandfathered on purpose. `validate_receipt` runs over every line whenever the
    ledger is loaded, so tightening it retroactively would not correct the past — it would
    halt the system on records that can no longer be edited. Same shape as the two ratchets in
    the state manifest: the backlog stays visible, and only new work meets the tighter rule.

    New records carry an explicit source kind and timestamp precision. Exact-midnight string
    matching was intentionally removed: it rejected a real midnight, missed equivalent
    offsets and rewarded changing a fabricated value by one second. The authoritative writer
    stamps ``event_at`` itself; ``analysis_at`` keeps the worker's declared precision.
    """
    if not isinstance(receipt, dict):
        return []
    errors: list[str] = [] if allow_private_output else private_output_errors(receipt)
    workflow = receipt.get("workflow")
    if isinstance(workflow, str) and SELF_NEGATING_WORKFLOW.search(workflow):
        errors.append(
            "workflow says this event is not in the ledger, and appending it makes that "
            "sentence false forever: describe the preparation in the past tense (\"was not "
            "appended at preparation time\"), never the ledger's present contents")
    if receipt.get("record_kind") == "contemporaneous_receipt":
        source_kind = receipt.get("source_kind")
        if source_kind not in SOURCE_KINDS:
            errors.append(f"source_kind is required for new receipts: one of {sorted(SOURCE_KINDS)}")
        precision = receipt.get("analysis_time_precision")
        if precision not in ANALYSIS_TIME_PRECISIONS:
            errors.append(
                "analysis_time_precision is required for new contemporaneous receipts: "
                f"one of {sorted(ANALYSIS_TIME_PRECISIONS)}")
        if receipt.get("evidence_depth") in {"partial_fulltext_read", "complete_fulltext_read"}:
            if source_kind not in {"fulltext_local", "fulltext_remote"}:
                errors.append(
                    "partial/complete full-text evidence requires a fulltext source_kind")
            if ABSTRACT_ONLY_LOCATOR.search(str(receipt.get("source_locator") or "")):
                errors.append(
                    "an abstract or PubMed record URL cannot support partial/complete "
                    "full-text evidence")
    return errors


# A prepared receipt often travels as a JSON file for somebody else to append, and its
# `workflow` prose has twice said so in the PRESENT TENSE — "this event is explicitly NOT in
# the ledger". True while it is a file; false the instant it is appended, and then durable,
# because the ledger is append-only and hash-chained and a `receipt_correction` is scoped to
# "where the output went, never what was read" (§7.1), which a narrative tense is not. Both
# times a later reader took the sentence at face value and a canonical record landed saying an
# event already in the ledger was still owed (Mirror, BATCH_20260928_002 FINDING 1, and again
# on BATCH_20260928_003). The durable fix is refusing the sentence at the one moment it turns
# false, which is here: a note in an operating memory or a report appendix is not read by the
# next actor, and `active_lessons/` is not yet materialised. Proposed by Mirror as the only
# remedy that makes the class unreachable; the describing-the-preparation form is fine.
SELF_NEGATING_WORKFLOW = re.compile(
    r"\b(?:is|are)\s+(?:explicitly\s+)?not\s+(?:yet\s+)?in\s+the\s+ledger\b"
    r"|\bnot\s+recorded\s+in\s+the\s+ledger\b"
    r"|\bthis\s+event\s+is\s+not\s+(?:yet\s+)?appended\b",
    re.IGNORECASE)


def validate_receipt(receipt: Any, root: Optional[Path] = None) -> list[str]:
    if not isinstance(receipt, dict):
        return ["receipt must be a JSON object"]
    errors: list[str] = []
    depth = receipt.get("evidence_depth")
    reading = depth in {"partial_fulltext_read", "complete_fulltext_read"}
    # 🔴 The content half of the firewall resolved the locator against the process CWD,
    # because no root was threaded here — `deepdive_manifest.validate` passes one, this did
    # not. Running the CLI from anywhere but the repository root therefore disabled it
    # silently: a renamed 706-record abstract export was accepted as a `partial_fulltext_read`
    # from `/`, and refused from the repo. Worse than fail-open, it was fail-open at WRITE and
    # fail-closed at READ — once persisted, `verify` and the LINT both report BLOCK_SYSTEM
    # forever, and the only edit that would clear it breaks the hash chain.
    for field in ("source_locator", "workflow"):
        value = str(receipt.get(field) or "")
        # `source_locator` must be a locator; `workflow` is a label, and prose that merely
        # mentions the corpus is honest documentation of a permitted use.
        checkable = reading and (field == "source_locator" or firewall.path_like(value))
        objection = firewall.corpus_objection(value, root) if checkable else ""
        if objection:
            errors.append(
                f"{field} {objection}. An export of abstracts is not a full-text document — "
                "see CLAUDE.md rule 8. Name the paper's own artefact, or record the depth "
                "honestly as `abstract_only`.")
    for item in receipt.get("evidence_basis") or []:
        if reading and firewall.path_like(str(item)) \
                and firewall.corpus_objection(str(item), root):
            errors.append(
                "evidence_basis cites a bibliographic corpus as the basis of a reading")
            break
    missing = REQUIRED - set(receipt)
    extra = set(receipt) - REQUIRED - OPTIONAL_AUTHORED - LEDGER_MANAGED
    chain = receipt.get(CHAIN_FIELD)
    if chain is not None and not re.fullmatch(r"[a-f0-9]{64}", str(chain)):
        errors.append(f"{CHAIN_FIELD} must be lowercase SHA-256 or null")
    if missing:
        errors.append(f"missing fields: {sorted(missing)}")
    if extra:
        errors.append(f"unknown fields: {sorted(extra)}")
    if missing:
        return errors

    event_id = receipt["event_id"]
    if not isinstance(event_id, str) or not re.fullmatch(
        r"FTR-[0-9]{8}-[A-Za-z0-9._-]+-[0-9]{2}", event_id
    ):
        errors.append("invalid event_id")
    study = receipt["study_id"]
    if not isinstance(study, dict):
        errors.append("study_id must be an object")
    elif set(study) - {"pmid", "doi"}:
        errors.append("study_id contains unknown fields")
    elif not (study.get("pmid") or study.get("doi")):
        errors.append("study_id needs PMID or DOI")
    else:
        if study.get("pmid") and not re.fullmatch(r"[0-9]{1,8}", str(study["pmid"])):
            errors.append("invalid PMID")
        doi = normalise_doi(study.get("doi"))
        if study.get("doi") and not re.fullmatch(r"10\.\d{4,9}/\S+", doi):
            errors.append("invalid DOI")
    if not _valid_datetime(receipt["event_at"]):
        errors.append("invalid event_at: timezone-aware ISO-8601 required")
    if receipt["evidence_depth"] not in DEPTHS:
        errors.append("invalid evidence_depth")
    source_kind = receipt.get("source_kind")
    if source_kind is not None and source_kind not in SOURCE_KINDS:
        errors.append("invalid source_kind")
    precision = receipt.get("analysis_time_precision")
    if precision is not None and precision not in ANALYSIS_TIME_PRECISIONS:
        errors.append("invalid analysis_time_precision")
    if receipt["record_kind"] not in RECORD_KINDS:
        errors.append("invalid record_kind")
    elif receipt["record_kind"] == "contemporaneous_receipt" and receipt["analysis_at"] is None:
        errors.append("contemporaneous receipt requires analysis_at")
    elif receipt["record_kind"] == "legacy_reconstruction" and not receipt["evidence_basis"]:
        errors.append("legacy reconstruction requires evidence_basis")
    elif receipt["record_kind"] == "receipt_invalidation":
        if receipt.get("reread_reason") != "receipt_invalidation":
            errors.append("receipt_invalidation record requires matching reread_reason")
        if receipt.get("invalidates_receipt") != receipt.get("prior_receipt"):
            errors.append("receipt_invalidation must invalidate its direct prior_receipt")
        reason = receipt.get("invalidation_reason")
        if not isinstance(reason, str) or len(reason.strip()) < 40:
            errors.append("receipt_invalidation requires a substantive invalidation_reason")
        # 🔴 Withdrawing a reading must cost what admitting you have not read it costs.
        # Appending a `complete_fulltext_read` demands a fingerprinted artifact, a schema-v2
        # work manifest and verbatim locators; withdrawing one demanded forty characters. The
        # asymmetry runs the wrong way for a system whose stated threat model is that a false
        # negative is the compounding loss — three genuine complete reads were withdrawn in
        # one command each, with every gate still green. So an invalidation that removes a
        # complete read has to put the paper back on the books: reading debt made explicit is
        # legitimate work in progress, and silence is exactly what this refuses.
        if str(receipt.get("evidence_depth")) == "complete_fulltext_read" and not any(
                "full_text_queue_current" in str(output)
                for output in (receipt.get("outputs") or [])):
            errors.append(
                "an invalidation that withdraws a complete_fulltext_read must name a "
                "full_text_queue_current.md entry in `outputs`: removing the receipt "
                "re-opens the reading debt, and a debt nobody declared is indistinguishable "
                "from a paper nobody needed to read")
    elif receipt["record_kind"] == "identity_correction":
        # An identity correction says one thing and must be unable to say anything else: the
        # reading stands exactly as written, and the label on it was wrong. Everything below
        # is that sentence made mechanical.
        if receipt.get("reread_reason") != "identity_correction":
            errors.append("identity_correction record requires matching reread_reason")
        if receipt.get("corrects_receipt") != receipt.get("prior_receipt"):
            errors.append("identity_correction must correct its direct prior_receipt")
        if receipt.get("prior_receipt") is None:
            errors.append("identity_correction requires prior_receipt")
        reason = receipt.get("correction_reason")
        if not isinstance(reason, str) or len(reason.strip()) < 40:
            errors.append(
                "identity_correction requires a substantive correction_reason naming the "
                "artefact evidence for the corrected identifier: a record that changes what a "
                "reading is ABOUT and argues nothing is a relabelling, not a correction")
        # The reading kind is carried forward rather than inferred. Without it the standing
        # record for a corrected legacy reconstruction would read as neither legacy nor
        # contemporaneous, and every tally over `record_kind` would quietly stop summing.
        if receipt.get("corrected_record_kind") not in {
                "contemporaneous_receipt", "legacy_reconstruction"}:
            errors.append(
                "identity_correction requires corrected_record_kind equal to the record_kind "
                "of the reading it stands in for")
        # 🔴 An identity correction may not be a reading. Nothing here re-reads anything, so
        # the strict write-time gates that bind a new complete read — a fingerprinted local
        # artifact, a schema-v2 work manifest — are checked against the CORRECTED identity in
        # `require_work_manifest`, not skipped. See that function.
    if receipt["analysis_at"] is not None and not _valid_datetime(receipt["analysis_at"]):
        errors.append("invalid analysis_at: timezone-aware ISO-8601 required")
    elif (
        receipt["analysis_at"] is not None
        and _valid_datetime(receipt["event_at"])
        and _parse_datetime(receipt["analysis_at"]) > _parse_datetime(receipt["event_at"])
    ):
        errors.append("analysis_at cannot be later than event_at")
    if not isinstance(receipt["workflow"], str) or not receipt["workflow"].strip():
        errors.append("workflow must be non-empty")
    if not isinstance(receipt["source_locator"], str) or not receipt["source_locator"].strip():
        errors.append("source_locator must be non-empty")
    coverage = receipt["coverage"]
    if not isinstance(coverage, dict) or not (
        COVERAGE_KEYS <= set(coverage) <= COVERAGE_KEYS | OPTIONAL_COVERAGE_KEYS
    ):
        errors.append(
            "coverage must contain the nine required sections, plus optionally "
            + ", ".join(sorted(OPTIONAL_COVERAGE_KEYS))
        )
    elif not set(coverage.values()) <= COVERAGE_STATES:
        errors.append("invalid coverage state")
    else:
        values = set(coverage.values())
        if ("unknown_legacy" in values
                and receipt["record_kind"] not in {"legacy_reconstruction",
                                                    "receipt_invalidation",
                                                    "identity_correction"}):
            errors.append("unknown_legacy coverage is allowed only for legacy history")
        if receipt["evidence_depth"] == "complete_fulltext_read":
            if {"not_read", "unknown_legacy"} & values:
                errors.append("complete_fulltext_read cannot leave a section not_read or unknown_legacy")
            if "captions_only" in values:
                errors.append(
                    "complete_fulltext_read cannot rest on captions_only — a caption is "
                    "authored prose, the figure is the data (see D-14). Declare "
                    "partial_fulltext_read, or inspect the images"
                )
            if "read" not in values:
                errors.append("complete_fulltext_read requires at least one read section")
        if (
            receipt["evidence_depth"] == "partial_fulltext_read"
            and receipt["record_kind"] == "contemporaneous_receipt"
            and "read" not in values
        ):
            errors.append("contemporaneous partial_fulltext_read requires at least one read section")
    if receipt["reread_reason"] not in REREAD_REASONS:
        errors.append("invalid reread_reason")
    elif receipt["reread_reason"] != "first_read" and receipt["prior_receipt"] is None:
        errors.append("continued or repeated work requires prior_receipt")
    # `first_read` naming a prior_receipt USED to be refused here, context-free. It is now
    # decided in `validate_ledger_sequence`, where the earlier events for the study are
    # visible, because whether it is a lie depends entirely on what those events are. See
    # the block headed "first contact with the text, after a reconstruction of a reading"
    # there. A context-free check cannot tell a first contact from a false one, and the
    # version that tried made an honest reading unrepresentable.
    if not receipt["outputs"] or not isinstance(receipt["outputs"], list) or not all(
        isinstance(item, str) and item.strip() for item in receipt["outputs"]
    ):
        errors.append("outputs must be a non-empty list of non-empty strings")
    if not receipt["evidence_basis"] or not isinstance(receipt["evidence_basis"], list) or not all(
        isinstance(item, str) and item.strip() for item in receipt["evidence_basis"]
    ):
        errors.append("evidence_basis must be a non-empty list of non-empty strings")
    fingerprint = receipt["source_fingerprint"]
    if fingerprint is not None and not re.fullmatch(r"[a-f0-9]{64}", str(fingerprint)):
        errors.append("source_fingerprint must be lowercase SHA-256 or null")
    # A receipt naming a local file claims "I read *this* artifact". Without a digest that
    # claim is unfalsifiable: the file can be replaced, truncated or regenerated and the
    # receipt keeps vouching for it. Remote locators legitimately have nothing to hash, and
    # a legacy reconstruction by definition cannot re-hash what it did not witness.
    if (
        receipt["record_kind"] == "contemporaneous_receipt"
        and fingerprint is None
        and isinstance(receipt["source_locator"], str)
        and is_local_artifact(receipt["source_locator"])
    ):
        errors.append(
            "contemporaneous receipt over a local artifact requires source_fingerprint"
        )
    prior = receipt["prior_receipt"]
    if prior is not None and (
        not isinstance(prior, str)
        or not re.fullmatch(r"FTR-[0-9]{8}-[A-Za-z0-9._-]+-[0-9]{2}", prior)
    ):
        errors.append("invalid prior_receipt")
    return errors


def _authoritative_context(path: Path) -> Optional[tuple[Path, str]]:
    """Infer the workspace and disease only for the canonical receipt sink shape."""
    resolved = path.resolve()
    parts = resolved.parts
    try:
        position = len(parts) - 4
        if (
            position >= 0
            and parts[position] == "disease-models"
            and parts[position + 2] == "registries"
            and parts[position + 3] == "fulltext_read_receipts.jsonl"
        ):
            root = Path(*parts[:position])
            if not root.is_absolute():
                root = Path(resolved.anchor, *parts[1:position])
            return root, parts[position + 1]
    except (IndexError, ValueError):
        pass
    return None


# 🔴 SOURCE SANITY (ADV-041, 2026-11-18). A receipt's fingerprint proves that the recorded bytes are
# the bytes on disk, not that they are the paper: ADV-030 found a "full text" that was an error
# body, by size and first line, after the receipt existed. A source that begins like an HTTP error,
# a bot-challenge or an access-denied page is refused; one under SMALL_SOURCE_BYTES is warned about
# loudly. `--allow-small-source` is for a legitimately tiny source that was read and is the real text.
SMALL_SOURCE_BYTES = 2048
ERROR_PAGE_MAX_BYTES = 20000     # an error or challenge page is small; a real paper that quotes such a phrase is not
ERROR_SIGNATURES = re.compile(
    r"internal server error|just a moment|access denied|attention required|recaptcha|are you a robot|"
    r"verify you are human|403 forbidden|404 not found|502 bad gateway|503 service unavailable|"
    r"service temporarily unavailable|request blocked|enable javascript and cookies",
    re.IGNORECASE)
HTTP_ERROR_JSON = re.compile(
    r'^\s*\{\s*"(?:status|statusCode|status_code|code|error|errors|message)"\s*:\s*'
    r'(?:"?[45][0-9]{2}\b|"[^"]*(?:error|denied|forbidden|not found|unavailable)[^"]*")',
    re.IGNORECASE)


def source_sanity(data: bytes) -> tuple[list[str], list[str]]:
    """(errors, warnings) for the bytes of a source artifact: error-page signatures and tiny size."""
    head = data[:1500].decode("utf-8", errors="replace")
    errors: list[str] = []
    if len(data) < ERROR_PAGE_MAX_BYTES:
        found = ERROR_SIGNATURES.search(head)
        if found:
            errors.append(f"the source begins like an error, challenge or access-denied page ({found.group(0)!r}); "
                          "it is not the paper")
        elif HTTP_ERROR_JSON.match(head):
            errors.append("the source is an HTTP-status or error JSON body, not the paper")
    warnings = ([f"the source is only {len(data)} bytes (under {SMALL_SOURCE_BYTES}): check it is the real text"]
                if len(data) < SMALL_SOURCE_BYTES else [])
    return errors, warnings


def _strict_local_source(receipt: dict[str, Any], root: Path, allow_small_source: bool = False) -> list[str]:
    """Bind a new complete read to a real local full-text artifact at write time."""
    if receipt.get("record_kind") != "contemporaneous_receipt":
        return []
    if receipt.get("evidence_depth") != "complete_fulltext_read":
        return []
    if receipt.get("reread_reason") == "receipt_correction":
        return []
    errors: list[str] = []
    if receipt.get("source_kind") != "fulltext_local":
        errors.append(
            "new complete reads require source_kind `fulltext_local`; snapshot a lawful "
            "full-text PDF/XML/HTML before recording")
        return errors
    locator = str(receipt.get("source_locator") or "")
    if not locator or locator != locator.strip() or " (" in locator:
        errors.append(
            "source_locator for a new complete read must be the exact repository-relative "
            "artifact path, without annotations")
        return errors
    candidate = (root / locator).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError:
        errors.append("source_locator escapes the workspace")
        return errors
    if not candidate.is_file():
        errors.append(f"source full-text artifact does not exist: {locator}")
        return errors
    expected = str(receipt.get("source_fingerprint") or "")
    data = candidate.read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    if expected != actual:
        errors.append("source_fingerprint does not match the full-text artifact")
    sanity_errors, sanity_warnings = source_sanity(data)
    if not allow_small_source:
        errors.extend(f"source sanity: {message}; if it really is the source, pass --allow-small-source"
                      for message in sanity_errors)
        for message in sanity_warnings:
            print(f"WARNING: {message}", file=sys.stderr)
    return errors


def same_study(receipt: dict[str, Any], pmid: str, doi: str) -> bool:
    study = receipt["study_id"]
    return bool(
        (pmid and str(study.get("pmid") or "") == pmid)
        or (doi and normalise_doi(study.get("doi")) == doi)
    )


def study_identity_conflict(first: dict[str, Any], second: dict[str, Any]) -> bool:
    first_study = first["study_id"]
    second_study = second["study_id"]
    first_pmid = str(first_study.get("pmid") or "")
    second_pmid = str(second_study.get("pmid") or "")
    first_doi = normalise_doi(first_study.get("doi"))
    second_doi = normalise_doi(second_study.get("doi"))
    shares_identifier = bool(
        (first_pmid and first_pmid == second_pmid)
        or (first_doi and first_doi == second_doi)
    )
    contradicts_identifier = bool(
        (first_pmid and second_pmid and first_pmid != second_pmid)
        or (first_doi and second_doi and first_doi != second_doi)
    )
    return shares_identifier and contradicts_identifier


def identity_correction_errors(
    receipt: dict[str, Any], prior: dict[str, Any], number: int
) -> list[str]:
    """What an `identity_correction` must be, checked against the record it corrects.

    Three refusals, each answering a different way the record could be abused:

    * a frozen reading field differs — a re-read wearing a correction's clothes;
    * `study_id` is unchanged — a no-op that adds a row and an argument to the ledger while
      correcting nothing, and that would let the substantive `correction_reason` be spent on
      a record that changed nothing;
    * no identifier survives the correction — the record would be moving a reading from one
      paper to a completely different one, which is what `receipt_invalidation` is for. A
      correction has to keep at least one anchor, because the anchor is the whole reason to
      believe it is the SAME study misnamed rather than another study relabelled.
    """
    errors: list[str] = []
    changed = [field for field in IDENTITY_CORRECTION_FROZEN_FIELDS
               if receipt.get(field) != prior.get(field)]
    if changed:
        errors.append(
            f"line {number}: identity_correction changed reading fields: "
            + ", ".join(changed)
            + ". It may change study_id and nothing else")
    if receipt.get("corrected_record_kind") != prior.get("record_kind"):
        errors.append(
            f"line {number}: identity_correction declares corrected_record_kind "
            f"{receipt.get('corrected_record_kind')!r} but corrects a "
            f"{prior.get('record_kind')!r} record")
    before, after = prior["study_id"], receipt["study_id"]
    before_pmid, after_pmid = str(before.get("pmid") or ""), str(after.get("pmid") or "")
    before_doi, after_doi = normalise_doi(before.get("doi")), normalise_doi(after.get("doi"))
    if before_pmid == after_pmid and before_doi == after_doi:
        errors.append(
            f"line {number}: identity_correction leaves study_id unchanged; there is nothing "
            "to correct")
    elif not ((before_pmid and before_pmid == after_pmid)
              or (before_doi and before_doi == after_doi)):
        errors.append(
            f"line {number}: identity_correction must keep at least one identifier of the "
            "record it corrects. Replacing every identifier moves the reading to a different "
            "study, which is receipt_invalidation, not a correction")
    return errors


def _analysis_instant(receipt: dict[str, Any]) -> datetime | None:
    value = receipt.get("analysis_at")
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        moment = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return moment if moment.tzinfo is not None else None


def strictly_earliest_reading(receipt: dict[str, Any], others: list[dict[str, Any]]) -> bool:
    """True only when `receipt` was analysed strictly before every other receipt of its study.

    A missing, unparsable or timezone-less `analysis_at` on either side is not evidence of
    order, so it answers False: the admission is for a provable earlier reading, never a guess.
    """
    mine = _analysis_instant(receipt)
    if mine is None or not others:
        return False
    for other in others:
        theirs = _analysis_instant(other)
        if theirs is None or not mine < theirs:
            return False
    return True


class _StudyIndex:
    """Receipts findable by PMID and by normalised DOI, in the order they were added.

    `same_study` and `study_identity_conflict` can only answer True for two records that share
    one of those two values, so these are the only records worth asking about. Walking every
    earlier line for each line made one load of the ledger take 7.0 s at 2,765 receipts,
    0.23 s with this index (measured 2026-11-25), and every consumer loads the ledger.

    In CI (first two runs holding it, #2416 and #2417): the regression step divided by the same
    job's release-gate step was 7.7 and 8.4, against 10.2 to 11.1 on the runs just before, about
    10 to 17 minutes less per run. Confound: all runs compared were red for one other cause.
    """

    def __init__(self, receipts: list[dict[str, Any]] = ()) -> None:
        self.items: list[dict[str, Any]] = []
        self.by_pmid: dict[str, list[int]] = {}
        self.by_doi: dict[str, list[int]] = {}
        for receipt in receipts:
            self.add(receipt)

    def add(self, receipt: dict[str, Any]) -> None:
        position = len(self.items)
        self.items.append(receipt)
        study = receipt["study_id"]
        pmid, doi = str(study.get("pmid") or ""), normalise_doi(study.get("doi"))
        if pmid:
            self.by_pmid.setdefault(pmid, []).append(position)
        if doi:
            self.by_doi.setdefault(doi, []).append(position)

    def sharing(self, pmid: str, doi: str) -> list[dict[str, Any]]:
        """Every record that shares the PMID or the DOI, once each, in the order added."""
        positions = set(self.by_pmid.get(pmid, ())) if pmid else set()
        if doi:
            positions.update(self.by_doi.get(doi, ()))
        return [self.items[position] for position in sorted(positions)]


def validate_ledger_sequence(receipts: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    seen: list[dict[str, Any]] = []
    seen_studies = _StudyIndex()
    all_studies = _StudyIndex(receipts)
    event_ids: set[str] = set()
    # 🔴 Computed over the WHOLE file, before the walk, because supersession is a property of
    # the ledger and not of a prefix of it. A corrected record's old identifier stops being a
    # claim the moment the correction exists; walking left to right and only retiring it from
    # that line onward would leave the pre-correction lines contradicting each other forever —
    # and `validate_ledger_sequence` runs on every load, so that contradiction would make the
    # ledger permanently unreadable for every consumer, not merely fail one append.
    superseded = identity_corrected_event_ids(receipts)
    by_event_id = {str(item.get("event_id")): item for item in receipts}
    for number, receipt in enumerate(receipts, 1):
        event_id = receipt["event_id"]
        if event_id in event_ids:
            errors.append(f"line {number}: duplicate event_id: {event_id}")
            continue
        event_ids.add(event_id)
        pmid = str(receipt["study_id"].get("pmid") or "")
        doi = normalise_doi(receipt["study_id"].get("doi"))
        if event_id not in superseded:
            for earlier in seen_studies.sharing(pmid, doi):
                if earlier["event_id"] in superseded:
                    continue
                if study_identity_conflict(earlier, receipt):
                    errors.append(f"line {number}: conflicting identifiers for the same study")
        # 🔴 Superseded events are NOT filtered out here, and the first draft of this change
        # filtered them — the live ledger refused to load on the very first append. An
        # identity correction retires an event's IDENTITY CLAIM; it does not unmake the event,
        # and every receipt written before the correction existed legitimately names it as the
        # reading it built on. Dropping it from the lineage lookup made an already-persisted
        # record retroactively invalid ("line 133: prior_receipt is not an earlier event for
        # this study") — retroactively reinterpreting a past reading, which is the one thing
        # this schema change is forbidden to do. Supersession narrows what a record ASSERTS
        # about identity, never what it was.
        prior_for_study = seen_studies.sharing(pmid, doi)
        prior_id = receipt["prior_receipt"]
        # 🔴 MEMBERSHIP, not recency, and the change is the point rather than a relaxation.
        #
        # This rule used to demand that a repeated reading link the LATEST earlier receipt for
        # its study. That is a positional proxy for a question about lineage, and it holds only
        # while history is linear. It is not linear any more and will not be again: on
        # 2026-08-10 two actors read PMID 42422765 in parallel, at 10:17 and 12:19, and BOTH
        # legitimately continued `FTR-20260810-42422765-01`. Neither had seen the other. After
        # the merge the older rule demanded that the 12:19 reading link the 10:17 one — which
        # would have made the ledger assert that one reader built on a reading they never saw.
        #
        # Writing a known falsehood into canonical state to satisfy a positional invariant is
        # the trade this repository refused earlier the same day over an enum that had no true
        # value. Same shape, different contract: **when no admitted arrangement is true, the
        # defect is the rule.**
        #
        # So `prior_receipt` means what it says — the reading THIS one builds on — and two
        # independent readings of one study may share a parent. That is the normal case under
        # parallel branches, not an exception. What the old rule was really protecting, "does
        # a reader know this paper was already read and what that reading covered", is not a
        # property of any single event and cannot be: an event records what its author knew,
        # and A could not name a receipt that did not exist in A's world. It belongs to a view
        # over all of them — `reading_state.py`, derived and committed — which is also the only
        # place a FORK can be reported instead of silently linearised.
        # 🔴 First contact with the text, after a reconstruction of a reading.
        #
        # A `legacy_reconstruction` is not a reading. It is a record ABOUT a reading, built
        # from a registry line rather than from the article, and the protocol's duplicate-work
        # gate says so: "A prior legacy_reconstruction means the article itself has never been
        # opened: that is first_read." Two rules then made that sentence unwritable — a
        # context-free "first_read cannot name prior_receipt" and the sequence rule below,
        # which refuses a null parent when the study already has events. An actor hit both in
        # one append on 2026-09-09 and could record neither the truth nor a defensible
        # falsehood.
        #
        # When no admitted arrangement is true, the defect is the rule — the same conclusion
        # this validator already reached above about positional lineage. So `first_read` may
        # name a prior receipt, and MUST, when every earlier event for the study is a
        # reconstruction: the lineage the sequence rule exists to protect is kept, and the
        # depth claim stays honest. What is still refused is `first_read` after a real
        # reading, which is the case where the phrase would be a falsehood.
        priors_are_all_legacy = bool(prior_for_study) and all(
            item.get("record_kind") == "legacy_reconstruction" for item in prior_for_study
        )
        if receipt["reread_reason"] == "first_read":
            if not prior_for_study and prior_id is not None:
                errors.append(
                    f"line {number}: first_read names a prior_receipt but this study has no "
                    f"earlier event")
            elif priors_are_all_legacy and prior_id is None:
                errors.append(
                    f"line {number}: first contact with the text after a legacy_reconstruction "
                    f"is first_read AND must name the reconstruction it supersedes in "
                    f"prior_receipt - the reading is first, the record of it is not")
        # SCOPE, DELIBERATELY NOT WIDENED. A first draft of this change also refused
        # `first_read` when a study already carried a reading of the ARTICLE - which is a
        # defensible rule, since the phrase is then false - and it turned seven existing
        # tests red, four of them about `rechain` semantics that have nothing to do with
        # this defect. The reported defect is the legacy case and only that. The wider rule
        # is a separate decision with its own evidence, and is recorded rather than smuggled
        # in behind a bug fix.
        # 🔴 AN EARLIER INDEPENDENT READING HAS NO PARENT TO NAME (G4.2, 2026-09-26). Two
        # readings made on diverged histories meet here in file order, not in time order: the VPS
        # read PMIDs 27869163 and 39868255 in full on 2026-09-13, `main` read them in part on
        # 2026-09-21 and 2026-09-23, and a rechain puts the earlier reading AFTER the later one.
        # Its only candidate parent is a reading that did not exist when it was made, so naming
        # it would be the falsehood this validator already refuses above. A null parent is
        # therefore admitted ONLY when the event's analysis_at is STRICTLY earlier than the
        # analysis_at of every other receipt of the same study in the whole ledger; equal,
        # later, missing or unparsable stays refused. The event itself is never altered.
        earlier_independent = prior_id is None and strictly_earliest_reading(
            receipt, [item for item in all_studies.sharing(pmid, doi) if item is not receipt])
        if prior_for_study and prior_id is None and not earlier_independent and not (
            receipt["reread_reason"] == "first_read" and priors_are_all_legacy
        ):
            errors.append(
                f"line {number}: prior_receipt is null and this study already has "
                f"{len(prior_for_study)} receipt(s), so a further reading must say which one "
                f"it builds on. Sharing a parent with a parallel reading is allowed; "
                f"declaring no parent at all is not"
            )
        if prior_id is not None and receipt["record_kind"] == "identity_correction":
            # Resolved by event_id, not by study key. The record exists precisely because the
            # prior's study key is wrong, so requiring the two to match would make every
            # correction that matters — the ones where the wrong field is the only identifier
            # a lookup could use — unrepresentable.
            prior = by_event_id.get(str(prior_id))
            if prior is None or str(prior_id) not in {item["event_id"] for item in seen}:
                errors.append(
                    f"line {number}: identity_correction names a prior_receipt that is not an "
                    "earlier event in this ledger")
            else:
                errors.extend(identity_correction_errors(receipt, prior, number))
        elif prior_id is not None:
            matching_prior = [item for item in prior_for_study if item["event_id"] == prior_id]
            if not matching_prior:
                errors.append(f"line {number}: prior_receipt is not an earlier event for this study")
            elif receipt["reread_reason"] in {"receipt_correction", "receipt_invalidation"}:
                prior = matching_prior[0]
                immutable_fields = (
                    "study_id", "analysis_at", "evidence_depth",
                    "source_locator", "source_fingerprint", "coverage",
                )
                changed = [field for field in immutable_fields if receipt[field] != prior[field]]
                if changed:
                    errors.append(
                        f"line {number}: {receipt['reread_reason']} changed substantive fields: "
                        + ", ".join(changed)
                    )
                if (receipt["reread_reason"] == "receipt_correction"
                        and receipt["record_kind"] != prior["record_kind"]):
                    errors.append(
                        f"line {number}: receipt_correction changed substantive fields: "
                        "record_kind")
        seen.append(receipt)
        seen_studies.add(receipt)
    return errors


def identity_corrected_event_ids(events: list[dict[str, Any]]) -> set[str]:
    """The `event_id`s whose study identity a later `identity_correction` has superseded.

    Separate from `invalidated_event_ids` because the two answer different questions and one
    of them is not a withdrawal. An invalidation says the reading evidence belongs to another
    study and removes it. A correction says the reading stands and its label was wrong: the
    correcting row carries that reading verbatim under the right identifier and takes its
    place, so exactly one record — never zero, never two — is active for the paper.
    """
    return {str(event["corrects_receipt"]) for event in events
            if event.get("record_kind") == "identity_correction"
            and event.get("corrects_receipt")}


def invalidated_event_ids(events: list[dict[str, Any]]) -> set[str]:
    """The `event_id`s a `receipt_invalidation` has withdrawn.

    An invalidation names ONE event — `validate_receipt` refuses it otherwise. Every consumer
    of the ledger must subtract exactly that event and nothing else.
    """
    return {str(event["invalidates_receipt"]) for event in events
            if event.get("record_kind") == "receipt_invalidation"
            and event.get("invalidates_receipt")}


def active_receipts(events: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Reading events that still stand: neither invalidations nor invalidated.

    Exported because "which receipts still count" was being answered independently in three
    places, and one of them answered it wrong.
    """
    withdrawn = invalidated_event_ids(events) | identity_corrected_event_ids(events)
    return [event for event in events
            if event.get("record_kind") != "receipt_invalidation"
            and str(event.get("event_id")) not in withdrawn]


def receipt_depth_index(path: Path) -> dict[str, dict[str, Any]]:
    """Deepest surviving receipt per identifier.

    🔴 This used to drop the whole *study key* when it met an invalidation:
    `index.pop(f"pmid:{pmid}")`. An invalidation names one event, so withdrawing a July
    `partial_fulltext_read` also erased a June `complete_fulltext_read` for the same paper —
    a correction aimed at one receipt silently deleted the reading history around it. In a
    system where a false negative is a compounding loss, that is the worst direction to fail:
    a paper genuinely read in full reappears as unread, re-enters the debt, and gets read
    again. Reproduced 2026-08-06 with two receipts and one invalidation; the index came back
    empty. Only the named event is subtracted now.
    """
    index: dict[str, dict[str, Any]] = {}
    for receipt in active_receipts(load_ledger(path)):
        study = receipt["study_id"]
        keys = []
        if study.get("pmid"):
            keys.append(f"pmid:{study['pmid']}")
        if study.get("doi"):
            keys.append(f"doi:{normalise_doi(study['doi'])}")
        for key in keys:
            current = index.get(key)
            if current is None or DEPTHS[receipt["evidence_depth"]] >= DEPTHS[current["evidence_depth"]]:
                index[key] = receipt
    return index


def append_receipt(
    path: Path, receipt: dict[str, Any], *, manifest: Optional[Path] = None,
    artifact_root: Optional[Path] = None, dry_run: bool = False,
    allow_small_source: bool = False, allow_private_output: bool = False,
) -> dict[str, Any]:
    """Append one event under an exclusive lock and return the persisted record.

    The whole existing history is re-read and chain-verified *inside* the lock, so an
    append onto a ledger whose past was rewritten fails closed instead of extending a
    corrupted history with a fresh, honest-looking link.

    Passing ``manifest`` also checks the tail anchor first, and that is not optional
    ceremony. A chain binds each event to its predecessor, which leaves the **last** event
    bound by nothing: edit it, append on top, let the append re-anchor, and the tamper is
    laundered into verified history forever. Checking the anchor before extending is what
    makes the head as protected as the body.
    """
    if fcntl is None:
        raise RuntimeError("POSIX file locking unavailable; refusing unlocked receipt append")
    record = {key: value for key, value in receipt.items() if key not in LEDGER_MANAGED}
    authoritative = _authoritative_context(path)
    if authoritative is not None:
        root, disease = authoritative
        expected_manifest = default_manifest_path(root).resolve()
        if manifest is None:
            manifest = expected_manifest
        elif manifest.resolve() != expected_manifest:
            raise ValueError(
                "the authoritative receipt sink must use its repository state manifest")
        # `event_at` is persistence time, not a value a worker guesses. `analysis_at` remains
        # the worker's statement and carries its own explicit precision.
        if record.get("record_kind") == "contemporaneous_receipt":
            record["event_at"] = datetime.now(timezone.utc).isoformat(
                timespec="seconds").replace("+00:00", "Z")
        evidence_root = artifact_root.resolve() if artifact_root is not None else root
        require_work_manifest(
            record, root, disease, strict=True, artifact_root=evidence_root
        )
        strict_errors = _strict_local_source(record, evidence_root, allow_small_source)
    else:
        root, strict_errors = None, []
    foreign = foreign_manifest_error(path, manifest)
    if foreign:
        raise ValueError(foreign)
    # `root` matters: without it the corpus content check resolves against the process CWD.
    errors = validate_receipt(record, root) + validate_new_receipt(record, allow_private_output) + strict_errors
    if errors:
        raise ValueError("; ".join(errors))
    if dry_run and not path.is_file():
        raise ValueError(f"ledger does not exist: {path}")
    if not dry_run:
        path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("r" if dry_run else "a+", encoding="utf-8") as handle:
        fcntl.flock(handle.fileno(), fcntl.LOCK_SH if dry_run else fcntl.LOCK_EX)
        try:
            handle.seek(0)
            existing = _parse_lines(handle.read())
            if manifest is not None:
                if not manifest.is_file():
                    raise ValueError(f"state manifest does not exist: {manifest}")
                manifest_text = manifest.read_text(encoding="utf-8")
                anchor_errors = validate_state_anchor(manifest_text, existing)
                if anchor_errors:
                    raise ValueError(
                        "refusing to append onto unverified history: "
                        + "; ".join(anchor_errors)
                    )
            record[CHAIN_FIELD] = ledger_head(existing)
            sequence_errors = validate_ledger_sequence(existing + [record])
            if sequence_errors:
                raise ValueError("; ".join(sequence_errors))
            if dry_run:
                return record  # every check above ran; nothing below writes
            handle.seek(0, os.SEEK_END)
            original_size = handle.tell()
            handle.write(canonical_line(record) + "\n")
            handle.flush()
            os.fsync(handle.fileno())
            if manifest is not None:
                try:
                    if not write_state_anchor(manifest, existing + [record]):
                        raise ValueError(
                            f"{manifest} declares no unique full-text ledger anchor"
                        )
                except Exception:
                    handle.seek(original_size)
                    handle.truncate()
                    handle.flush()
                    os.fsync(handle.fileno())
                    raise
        finally:
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
    return record


def event_body(receipt: dict[str, Any]) -> dict[str, Any]:
    """The event minus its position in history.

    `ledger_prev_hash` records WHERE an event sits, not WHAT it says. Two ledgers that
    recorded the same reading and then diverged hold events with identical bodies and
    different chain fields — so the body is the identity a rechain must preserve, and the
    chain field is the only thing it is allowed to touch.
    """
    return {key: value for key, value in receipt.items() if key != CHAIN_FIELD}


def common_prefix_length(base: list[dict[str, Any]], incoming: list[dict[str, Any]]) -> int:
    """How many leading events the two ledgers agree on, compared by body.

    Deliberately not by line or by digest: a digest commits to `ledger_prev_hash`, so the
    first re-chained event would make every later comparison false and the whole ledger would
    read as divergent. The `append_only_prefix` freeze policy asks the same question of a
    single file over time — is my prefix still my prefix — and this asks it of two files at
    one moment. Same vocabulary, different object; the freeze verifies a prefix, it does not
    rebuild a suffix, so there was nothing here to adopt beyond the wording.
    """
    length = 0
    for left, right in zip(base, incoming):
        if event_body(left) != event_body(right):
            break
        length += 1
    return length


RENAMEABLE = ("event_id", "prior_receipt")


def _renamed(event: dict[str, Any], renames: dict[str, str]) -> dict[str, Any]:
    """Apply a rename map to one event's identity fields, SIMULTANEOUSLY.

    🔴 Simultaneous, not sequential, and that is the whole hazard. The real case is a slide —
    `-02`→`-03`, `-03`→`-04`, `-04`→`-05` — and applying those one after another walks every
    event into the slot the next rename is about to vacate, so `-02` ends up as `-05` and
    three events share a name. One pass over the ORIGINAL value is the only correct order,
    because there isn't one.

    `prior_receipt` is renamed too. An event whose predecessor was renamed and whose pointer
    was not is a provenance link to an identifier that no longer exists — the same defect the
    rename exists to remove, moved one field to the left.
    """
    if not renames:
        return event
    for field in RENAMEABLE:
        value = event.get(field)
        if isinstance(value, str) and value in renames:
            event[field] = renames[value]
    return event


def _rename_errors(renames: dict[str, str], base: list[dict[str, Any]],
                   incoming: list[dict[str, Any]], shared: int) -> list[str]:
    """Every way a declared rename can be wrong, before anything is written."""
    errors: list[str] = []
    suffix_ids = {event.get("event_id") for event in incoming[shared:]}
    prefix_ids = {event.get("event_id") for event in incoming[:shared]}
    base_ids = {event.get("event_id") for event in base}
    for old, new in renames.items():
        if old not in suffix_ids:
            # A rename naming nothing is a typo, and silently succeeding would leave the
            # collision it was meant to resolve while reporting that it was resolved.
            where = (" — it is in the SHARED prefix, which this rechain does not move and "
                     "must not touch" if old in prefix_ids else "")
            errors.append(
                f"--rename {old}={new}: no event {old} among the {len(suffix_ids)} being "
                f"moved{where}")
        if new in base_ids:
            errors.append(
                f"--rename {old}={new}: {new} already exists in the base ledger; a rename "
                "that lands on an occupied identifier creates the collision it is resolving")
        if new in suffix_ids and new not in renames:
            errors.append(
                f"--rename {old}={new}: {new} is already used by another event being moved "
                "and is not itself being renamed; declare the whole slide, not one step of it")
    return errors


def manifests_naming(renames: dict[str, str], root: Path, disease: str) -> dict[Path, str]:
    """Work manifests whose `receipt` field names an identifier this rename is about to move.

    🔴 A rename repairs the ledger and re-points, in silence, every reference held outside it.
    `RENAMEABLE` is deliberately two ledger-internal fields, which makes the ledger correct and
    says nothing about the manifests that cite it. Measured on 2026-08-11: after a legitimate
    `02→03→04→05` renumbering on `PMID 42422765`, the ledger was right and
    `PMID42422765.json` still said `receipt: ...-04` — an identifier that exists and belongs to
    a different reading. Not dangling, which is why nothing caught it: a pointer that has
    quietly changed meaning is worse than one that broke.

    This lives beside the CLI rather than inside `rechain` on purpose. `rechain` is pure over
    two lists and stays that way; the filesystem question needs a root and a disease, and the
    CLI is the only place both exist.
    """
    directory = root / f"disease-models/{disease}/research/deepdive_manifests"
    if not directory.is_dir():
        return {}
    hits: dict[Path, str] = {}
    for path in sorted(directory.glob("PMID*.json")):
        try:
            declared = json.loads(path.read_text(encoding="utf-8")).get("receipt")
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(declared, str) and declared in renames:
            hits[path] = declared
    return hits


def repoint_manifests(hits: dict[Path, str], renames: dict[str, str]) -> list[str]:
    """Rewrite only the `receipt` field, in place, preserving everything else byte-for-byte."""
    touched: list[str] = []
    for path, old in sorted(hits.items()):
        text = path.read_text(encoding="utf-8")
        needle = f'"receipt": "{old}"'
        if text.count(needle) != 1:
            raise ValueError(
                f"{path.name}: expected exactly one {needle}, found {text.count(needle)}; "
                "refusing to guess which occurrence names the reading")
        path.write_text(text.replace(needle, f'"receipt": "{renames[old]}"'), encoding="utf-8")
        touched.append(f"{path.name}: {old} -> {renames[old]}")
    return touched


def already_merged(base: list[dict[str, Any]], incoming: list[dict[str, Any]],
                   shared: int, renames: dict[str, str] | None = None,
                   ) -> list[dict[str, Any]]:
    """Divergent events the base already holds, identically — history merged once before.

    🔴 A branch whose earlier work was already integrated carries those events again, and they
    are not a collision to renumber: they are one reading, recorded once. Two branches holding
    `FTR-...-38182577-01` byte-for-byte apart from its chain link describe the same act of
    reading, and appending it a second time would record it twice.

    Measured 2026-08-11 merging `lettore-b`: 7 divergent events, 4 already in the base and
    identical, 3 genuinely new. Without this the sequence validator refused the whole rebase
    for `duplicate event_id`, so the 3 new ones — including the only attestation of a
    25-locator manifest — could not land at all. The refusal was right about the file and
    wrong about the situation.

    Narrow on purpose. Identity is judged modulo `ledger_prev_hash`, the one field a rebase is
    allowed to change; a shared identifier over DIFFERENT bodies is still a collision and still
    refused, which is what `--rename` exists for. And an event named in `renames` is never
    skipped: declaring a rename for something about to be dropped means the operator and the
    tool disagree about what is happening, and the tool must not win that silently.
    """
    renames = renames or {}
    known = {event.get("event_id"): event_body(event) for event in base}
    return [
        event for event in incoming[shared:]
        if event.get("event_id") not in renames
        and known.get(event.get("event_id")) == event_body(event)
        and event.get("event_id") in known
    ]


def parallel_roots(base, incoming):
    """Advisory only. The sequence validator decides chronology and legacy exceptions."""
    shared = common_prefix_length(base, incoming)
    roots = _StudyIndex([r for r in base[shared:] if r["prior_receipt"] is None])
    for row in incoming[shared:]:
        if row["prior_receipt"] is not None:
            continue
        study = row["study_id"]
        for prior in roots.sharing(str(study.get("pmid") or ""), normalise_doi(study.get("doi"))):
            if event_body(prior) != event_body(row):
                yield prior["event_id"], row["event_id"]


def rechain(
    base: list[dict[str, Any]], incoming: list[dict[str, Any]],
    renames: dict[str, str] | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], int]:
    """Rebase `incoming`'s divergent suffix onto `base`, touching only the chain field.

    Returns ``(merged ledger, the events that moved, common prefix length)``.

    🔴 **A hash chain refuses two parents, and that refusal is the design working.** When two
    branches append different events onto the same predecessor, neither line is wrong and the
    concatenation of both is: the second event's `ledger_prev_hash` names a predecessor that
    is no longer its predecessor. There is no way to keep both by editing the file, and that
    is the point — so the only lawful resolution is to move one line to the end of the other
    and recompute nothing but its position.

    Every refusal below exists because the alternative is silent:

    - the base's own chain must verify, or a rebase would extend a corrupted history with
      fresh, honest-looking links — the same reason `append_receipt` re-reads inside its lock;
    - the incoming chain must verify, or the events being moved were already untrustworthy;
    - the moved events must differ from their originals in `ledger_prev_hash` **and nothing
      else**, checked after the fact rather than promised. A rechain that also rewrote a
      coverage map or a fingerprint would be a rewrite wearing a merge's clothes;
    - `validate_ledger_sequence` runs over the merged whole, because ordering is not the only
      thing a merge can break: two branches can mint the same `event_id`, or record
      conflicting identities for one study, and both are invisible until the lines are in one
      file.

    🔴 `renames` is the ONE declared exception to "moves an event, does not modify it", and it
    exists because the sequence check above is unsatisfiable without it. When two branches
    mint the same `event_id` on different work, no ordering resolves them — one has to be
    renumbered, and the only lawful place for that is here, declared on the command line and
    checked, rather than in an editor where nothing would check it at all. The exception is
    narrow by construction: only `event_id` and `prior_receipt` may change, only in the events
    being MOVED, only to identifiers nobody holds, and the body guard below still runs over
    every other field.
    """
    errors = validate_ledger_chain(base)
    if errors:
        raise ValueError("base ledger is not chained; refusing to rebase onto it: "
                         + "; ".join(errors))
    errors = validate_ledger_chain(incoming)
    if errors:
        raise ValueError("incoming ledger is not chained; refusing to move its events: "
                         + "; ".join(errors))

    shared = common_prefix_length(base, incoming)
    renames = dict(renames or {})
    rename_errors = _rename_errors(renames, base, incoming, shared)
    if rename_errors:
        raise ValueError("; ".join(rename_errors))
    # 🔴 A branch that already had part of its history merged carries those events again, and
    # they are not a collision to renumber — they are the same reading, recorded once. Two
    # branches that both hold `FTR-...-38182577-01` byte-for-byte apart from its chain link
    # describe one act of reading, and appending it a second time would record it twice.
    #
    # Measured 2026-08-11 merging `lettore-b`: 7 divergent events, 4 of them already in the
    # base and identical, 3 genuinely new. Without this the sequence validator refused the
    # whole rebase for "duplicate event_id" and the 3 new ones — including the only attestation
    # of a 25-locator manifest — could not land at all.
    #
    # Narrow on purpose: identical modulo `ledger_prev_hash`, which is the one field a rebase
    # is allowed to change. A shared identifier over DIFFERENT bodies is still a collision and
    # still refused; `--rename` is what that case is for. And an event named in `renames` is
    # never skipped: declaring a rename for something about to be dropped means the operator
    # and the tool disagree about what is happening, and the tool must not win silently.
    already = already_merged(base, incoming, shared, renames)
    identifiers = {id(event) for event in already}
    fresh = [event for event in incoming[shared:] if id(event) not in identifiers]
    incoming = incoming[:shared] + fresh
    suffix = [_renamed(copy.deepcopy(event), renames) for event in fresh]

    # Deep-copied, and the base is re-compared at the end. Sharing references with the caller
    # would make `rechain` able to alter the history it is rebasing onto without any of the
    # checks below noticing: a mutation applied before the digest is taken produces a chain
    # that verifies against the mutated event. Found by mutation-testing this function rather
    # than by reading it — the body guard only watches the events that MOVE, and the base was
    # the half nothing was watching.
    base_bodies = [event_body(event) for event in base]
    merged = [copy.deepcopy(event) for event in base]
    moved: list[dict[str, Any]] = []
    for original, event in zip(incoming[shared:], suffix):
        event[CHAIN_FIELD] = ledger_head(merged)
        # 🔴 The guard does NOT go through `_renamed`. Comparing the renamed event against a
        # renamed copy of the original was the obvious shape and it is worthless: any bug
        # inside `_renamed` is applied to both sides and cancels, so the check certifies the
        # code it is supposed to be checking. Caught by mutation-testing it — a deliberate
        # corruption injected into `_renamed` passed clean.
        #
        # So the expectation is recomputed from the DECLARED map here, and every other field
        # is compared untouched. A rename cannot be cover for an edit, and a broken rename
        # cannot hide behind being applied twice.
        expected = {}
        for field in RENAMEABLE:
            value = original.get(field)
            expected[field] = renames.get(value, value) if isinstance(value, str) else value
        left = {k: v for k, v in event_body(event).items() if k not in RENAMEABLE}
        right = {k: v for k, v in event_body(original).items() if k not in RENAMEABLE}
        if left != right or any(event.get(f) != expected[f] for f in RENAMEABLE):
            raise ValueError(
                f"rechain altered {original.get('event_id')} beyond {CHAIN_FIELD}"
                + (" and the declared renames" if renames else "")
                + "; a rechain moves an event in history, it does not modify it")
        merged.append(event)
        moved.append(event)

    if [event_body(event) for event in merged[:len(base)]] != base_bodies:
        raise ValueError(
            "rechain altered the base history it was rebasing onto; a rebase adds to a "
            "history, it does not touch it")
    chain_errors = validate_ledger_chain(merged)
    if chain_errors:
        raise ValueError("rechained ledger does not verify: " + "; ".join(chain_errors))
    sequence_errors = validate_ledger_sequence(merged)
    if sequence_errors:
        raise ValueError(
            "rechained ledger breaks a sequence rule — the events are individually valid and "
            "cannot coexist in one history: " + "; ".join(sequence_errors))
    return merged, moved, shared


ANCHOR_EVENTS = re.compile(r"(?m)^(fulltext_ledger_events:\s*)(\S+)\s*$")
ANCHOR_HEAD = re.compile(r"(?m)^(fulltext_ledger_head:\s*)(\S+)\s*$")


def read_state_anchor(manifest_text: str) -> Optional[tuple[int, Optional[str]]]:
    """Extract the declared (event count, head digest) tail anchor, if the manifest has one."""
    events = list(ANCHOR_EVENTS.finditer(manifest_text))
    heads = list(ANCHOR_HEAD.finditer(manifest_text))
    if len(events) != 1 or len(heads) != 1:
        return None
    try:
        count = int(events[0].group(2))
    except ValueError:
        return None
    declared = heads[0].group(2).strip().strip('"')
    return count, (None if declared in {"null", "none", ""} else declared)


def validate_state_anchor(
    manifest_text: str, receipts: list[dict[str, Any]]
) -> list[str]:
    """A hash chain proves nothing about events that were removed from the *end*.

    Truncating the tail leaves the surviving prefix perfectly self-consistent. Only an
    external anchor — held in the one file LEGEND allows to be written outside a
    BATCH_COMMIT — makes that loss visible.
    """
    event_fields = list(ANCHOR_EVENTS.finditer(manifest_text))
    head_fields = list(ANCHOR_HEAD.finditer(manifest_text))
    if len(event_fields) != 1 or len(head_fields) != 1:
        return [
            "state manifest must declare exactly one fulltext_ledger_events and "
            "one fulltext_ledger_head field"
        ]
    anchor = read_state_anchor(manifest_text)
    if anchor is None:
        return ["state manifest fulltext ledger tail anchor is malformed"]
    count, head = anchor
    errors: list[str] = []
    if count != len(receipts):
        errors.append(
            f"ledger holds {len(receipts)} event(s); the state manifest anchors {count}: "
            "events were truncated, or the anchor was not updated after an append"
        )
    actual = ledger_head(receipts)
    if head != actual:
        errors.append(
            f"ledger head digest {actual} does not match the anchored {head}"
        )
    return errors


def anchor_patterns(prefix: str) -> tuple[re.Pattern[str], re.Pattern[str]]:
    """The `(events, head)` anchor field patterns for a ledger family.

    A second append-only ledger needs the same external tail anchor for the same reason the
    first one does — a hash chain cannot see truncation — and it needs the same atomic,
    fsynced, mode-preserving write. Parameterising the field prefix is what stops that from
    becoming a second implementation of both. `PATTERN_ALREADY_SOLVED_GATE`.
    """
    return (
        re.compile(rf"(?m)^({re.escape(prefix)}_events:\s*)(\S+)\s*$"),
        re.compile(rf"(?m)^({re.escape(prefix)}_head:\s*)(\S+)\s*$"),
    )


def write_state_anchor(
    manifest_path: Path, receipts: list[dict[str, Any]], *,
    events_pattern: Optional[re.Pattern[str]] = None,
    head_pattern: Optional[re.Pattern[str]] = None,
) -> bool:
    """Atomically re-anchor the manifest; refuse missing or ambiguous anchor fields.

    The patterns default to this module's own ledger, so every existing caller is unchanged;
    another ledger family passes its own from `anchor_patterns`.
    """
    events_pattern = events_pattern or ANCHOR_EVENTS
    head_pattern = head_pattern or ANCHOR_HEAD
    text = manifest_path.read_text(encoding="utf-8")
    if len(events_pattern.findall(text)) != 1 or len(head_pattern.findall(text)) != 1:
        return False
    head = ledger_head(receipts)
    text = events_pattern.sub(lambda m: f"{m.group(1)}{len(receipts)}", text, count=1)
    text = head_pattern.sub(lambda m: f"{m.group(1)}{head or 'null'}", text, count=1)
    mode = stat.S_IMODE(manifest_path.stat().st_mode)
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=f".{manifest_path.name}.", dir=manifest_path.parent
    )
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temporary_name, mode)
        os.replace(temporary_name, manifest_path)
        directory = os.open(manifest_path.parent, os.O_RDONLY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
    except Exception:
        try:
            os.unlink(temporary_name)
        except FileNotFoundError:
            pass
        raise
    return True


def write_rechained_ledger(
    path: Path, merged: list[dict[str, Any]], *, manifest: Optional[Path] = None
) -> None:
    """Replace the ledger with a rebased history, under the same lock `append_receipt` uses.

    This is the one writer in this module that does not append, and it says so in its name.
    It is still not a hand edit: every line it writes came out of `rechain`, which refused to
    change anything but the chain field, and the whole file is re-verified from disk after the
    write. If that re-read disagrees, the original bytes go back.
    """
    if fcntl is None:
        raise RuntimeError("POSIX file locking unavailable; refusing unlocked ledger rewrite")
    foreign = foreign_manifest_error(path, manifest)
    if foreign:
        raise ValueError(foreign)
    payload = "".join(canonical_line(event) + "\n" for event in merged)
    with path.open("r+", encoding="utf-8") as handle:
        fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        try:
            handle.seek(0)
            original = handle.read()
            handle.seek(0)
            handle.write(payload)
            handle.truncate()
            handle.flush()
            os.fsync(handle.fileno())
            try:
                persisted = load_ledger(path)
                if [event_body(item) for item in persisted] != [
                        event_body(item) for item in merged]:
                    raise ValueError("the ledger on disk is not what rechain produced")
                if manifest is not None and not write_state_anchor(manifest, persisted):
                    raise ValueError(
                        f"{manifest} declares no unique full-text ledger anchor")
            except Exception:
                handle.seek(0)
                handle.write(original)
                handle.truncate()
                handle.flush()
                os.fsync(handle.fileno())
                raise
        finally:
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def default_manifest_path(root: Path) -> Path:
    return root / "framework" / "state" / "state_manifest_current.md"


def foreign_manifest_error(ledger: Path, manifest: Optional[Path]) -> Optional[str]:
    """Refuse to anchor a ledger in a repository state manifest that is not its own.

    N1 of PLAN-HARNESS-FROM-METABOLIC-BATCH-20261020: a trial `record` against a scratch
    copy of the ledger, run from the shared checkout, defaulted `--manifest` to that
    checkout's state manifest. The copy agreed with the anchor, so the append passed the
    check and re-anchored the REAL manifest to the scratch tail (543 against a ledger of
    542); LINT and every landing were blocked until the operator authorised a restore. A
    repository state manifest is written only together with that repository's own sink.
    """
    if manifest is None:
        return None
    resolved = manifest.resolve()
    if resolved.parts[-3:] != ("framework", "state", "state_manifest_current.md"):
        return None  # a scratch manifest (tests, trials) is the caller's own business
    repository = resolved.parents[2]
    context = _authoritative_context(ledger)
    if context is not None and context[0].resolve() == repository:
        return None
    return (f"refusing to anchor {ledger} in {manifest}: that state manifest belongs to "
            f"{repository}, whose receipt sink is not this ledger. A trial against a "
            "scratch ledger anchors in a scratch manifest (`--manifest <copy>`), or runs "
            "`record --dry-run`, which writes nothing")


def require_work_manifest(
    receipt: Any, root: Path, disease: str, *, strict: bool = True,
    artifact_root: Path | None = None,
) -> None:
    """Refuse the strongest claim until the work behind it exists.

    `complete_fulltext_read` is the only depth that clears reading debt, so it is the only
    one worth over-claiming. Verifying it after the fact cannot help: by then the receipt is
    chained and immutable. Gating it here makes the claim unavailable rather than merely
    auditable — the difference between reducing the gap and closing it.

    Deliberately narrow: retrieval, partial reads and legacy reconstructions are untouched.
    New complete reads fail closed when the validator or any required artifact is absent.
    """
    if not isinstance(receipt, dict):
        return
    if receipt.get("evidence_depth") != "complete_fulltext_read":
        return
    kind = receipt.get("record_kind")
    # 🔴 An identity correction is checked against the CORRECTED identity, not waived.
    # It stands in for the reading it names, so after it lands the ledger asserts a complete
    # read of the new study_id — and the work manifest is filed under `PMID<pmid>.json`. Skip
    # this and a correction that moves a complete read onto a PMID with no manifest at all
    # would land silently, which is exactly the over-claim `require_work_manifest` exists to
    # make unavailable rather than merely auditable.
    if kind == "identity_correction":
        if receipt.get("corrected_record_kind") != "contemporaneous_receipt":
            return
    elif kind != "contemporaneous_receipt":
        return
    if receipt.get("reread_reason") == "receipt_correction":
        return
    pmid = (receipt.get("study_id") or {}).get("pmid")
    if not pmid:
        return
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        import deepdive_manifest
    except ImportError as exc:  # pragma: no cover - validator absent
        raise ValueError(
            "complete_fulltext_read refused — deepdive_manifest validator unavailable"
        ) from exc
    errors, incomplete = deepdive_manifest.load_and_validate(
        root.resolve(), disease, str(pmid),
        artifact_root=(artifact_root.resolve() if artifact_root is not None else None),
        verify_artifacts=strict,
        require_current_schema=strict,
    )
    for item in incomplete:
        print(f"  [DECLARED GAP] {item}", file=sys.stderr)
    if strict and incomplete:
        errors.extend(f"declared gap: {item}" for item in incomplete)

    manifest_file = deepdive_manifest.manifest_path(root.resolve(), disease, str(pmid))
    if not errors and strict:
        try:
            work = json.loads(manifest_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"cannot read work manifest for source binding: {exc}")
        else:
            for line in figure_coverage_lines(work):
                print(f"  {line}", file=sys.stderr)
            source = str(receipt.get("source_locator") or "")
            digest = str(receipt.get("source_fingerprint") or "")
            declared = {
                str(item.get("path")): str(item.get("sha256"))
                for item in work.get("source_artifacts", [])
                if isinstance(item, dict)
            }
            if declared.get(source) != digest:
                errors.append(
                    "receipt source_locator/source_fingerprint is not the same fingerprinted "
                    "article artifact declared by the work manifest")
    if errors:
        raise ValueError(
            "complete_fulltext_read refused — "
            + "; ".join(errors)
            + ". Record the depth you can evidence, or complete the manifest."
        )


#: Generated surfaces that stamp the length of the ledger and that the FOLLOW-UP below does not name. A key of
#: `candidate_tree_freshness.GENERATORS`; the check and the regeneration command are read from there, once.
LEDGER_STAMPED_GENERATORS = (
    "disease-models/{disease}/research/drug_repurposing/ranking_it8_p9_20261029/ranking_it8.py",
)
STAMP_CHECK_TIMEOUT = 120.0


def figure_coverage(work: dict) -> tuple[int, int, list[str]]:
    """(figure artifacts fingerprinted, those a locator entry names, the paths of the rest) for one work manifest.

    ADV-799, 2026-12-21: a receipt's prose said "24 of 24 panels inspected" while four of the nine fingerprinted
    figures were named by no locator, and the decisive panel sat in one of the five. Panels are not enumerated
    anywhere in the schema, so a panel count has no denominator in the record and nothing can verify it; the
    figure artifact IS enumerated, so this much is derivable without judging whether anyone looked at a picture.
    """
    figures = [str(item.get("path")) for item in (work.get("source_artifacts") or [])
               if isinstance(item, dict) and item.get("kind") == "figure"]
    entries = (work.get("verbatim_locators") or {}).get("entries") or []
    named = {str(entry.get("artifact")) for entry in entries if isinstance(entry, dict)}
    unnamed = [path for path in figures if path not in named]
    return len(figures), len(figures) - len(unnamed), unnamed


def figure_coverage_lines(work: dict) -> list[str]:
    """What the record prints beside any prose claim of coverage: the derived figure count, never a refusal.

    A fingerprinted figure that no locator names is not an error — it may bear on nothing — so this reports and
    does not refuse. What it removes is the silence: the number that IS derivable is printed every time, next to
    the declaration that is not. A manifest with no figure artifact says nothing.
    """
    declared, named, unnamed = figure_coverage(work)
    if not declared:
        return []
    lines = [f"[FIGURE COVERAGE, derived] {named} of {declared} fingerprinted figure artifact(s) are named by a "
             "locator entry. Panels are not enumerated by this schema: a panel count in prose is a declaration "
             "and nothing here verifies it."]
    if unnamed:
        lines.append("[FIGURE COVERAGE, derived] named by no locator: " + ", ".join(Path(p).name for p in unnamed))
    return lines


_BASIS_ARTIFACT = re.compile(r"(files/[^\s|]+) sha256 ([a-f0-9]{64})")


def source_bytes_lines(matches: list[dict[str, Any]], roots: list[Path]) -> list[str]:
    """Whether the bytes each receipt fingerprinted are at the path it names. Print only, refuses nothing.

    ADV-808, 2026-12-22: a complete read named a PDF and a supplement and neither path existed. `files/` is
    gitignored, so no branch carries it, and nothing said so when the receipt was consulted. A missing file is
    not an error here: it may be archived, or saved under another name, which only a SHA-256 search settles.
    Covers `source_fingerprint` and any `files/... sha256 <hex>` in `evidence_basis`.
    """
    lines: list[str] = []
    seen: set[str] = set()
    for item in matches:
        named = []
        locator = str(item.get("source_locator") or "")
        digest = str(item.get("source_fingerprint") or "").removeprefix("sha256:")
        if digest:
            found = re.search(r"files/[^\s|]+", locator)
            named.append((found.group(0) if found else "", digest))
        else:
            lines.append(f"[SOURCE BYTES, derived] {item['event_id']}: no fingerprint, nothing to compare")
        for text in item.get("evidence_basis") or []:
            named.extend(_BASIS_ARTIFACT.findall(str(text)))
        for path, digest in named:
            if digest in seen:
                continue
            seen.add(digest)
            present = [root / path for root in roots if path and (root / path).is_file()]
            if not path:
                state = "the receipt names no files/ path, so no file is compared"
            elif any(hashlib.sha256(file.read_bytes()).hexdigest() == digest for file in present):
                state = f"held at {path}"
            elif present:
                state = f"OTHER BYTES at {path}"
            else:
                state = f"NOT at {path}; search files/ by SHA-256 before calling it lost"
            lines.append(f"[SOURCE BYTES, derived] {item['event_id']} {digest[:12]}: {state}")
    return lines


def evidence_roots(root: Path, artifact_workspace: str) -> list[Path]:
    """Where `files/` may be: the named artifact workspace, else this tree and the shared checkout behind it."""
    if artifact_workspace:
        return [Path(artifact_workspace).resolve()]
    roots = [root.resolve()]
    done = subprocess.run(["git", "-C", str(root), "rev-parse", "--path-format=absolute", "--git-common-dir"],
                          capture_output=True, text=True)
    if done.returncode == 0:
        roots.append(Path(done.stdout.strip()).parent)
    return roots


def stale_stamped_surfaces(root: Path, disease: str, *, generators: Optional[dict] = None,
                           timeout: float = STAMP_CHECK_TIMEOUT) -> list[str]:
    """Lines naming each ledger-stamped surface the record just staled, with the command; nothing is regenerated.

    HE63, 2026-11-15: ranking.json stamps `receipt_ledger_lines`, and a receipt recorded by hand reached main with
    the stamp one behind (release run #817 on 5e19a748b, the second time after IT's receipts of 12:39Z): this path
    is the one `legend_commit.sh` and `task_close.py` do not cover. It runs the same declared check on the working
    tree and says what it found; a check that cannot run or exceeds `timeout` is reported as not checked, with the
    command, never as fresh.
    """
    import candidate_tree_freshness as freshness
    table = freshness.GENERATORS if generators is None else generators
    lines: list[str] = []
    for key in LEDGER_STAMPED_GENERATORS:
        generator = table.get(key)
        if generator is None or generator.check is None:
            continue
        script = key.format(disease=disease)
        for surface in generator.surfaces:
            surface = surface.format(disease=disease)
            command = generator.regenerate.format(surface=surface, disease=disease)
            if not (root / script).is_file():
                continue
            status, detail, seconds = freshness.run_check(root, surface, script, generator, timeout)
            if status == freshness.FRESH:
                continue
            what = "STALE" if status == freshness.STALE else f"NOT CHECKED ({detail})"
            lines.append(f"{what}: {surface} (checked in {seconds:.0f}s). This receipt moved the ledger length it "
                         f"stamps; regenerate it and commit it with the receipt:\n  {command}")
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="status options: --pmid/--doi; record option: --receipt",
    )
    parser.add_argument("--ledger", default="", help="append-only receipt JSONL; defaults to the disease workspace sink")
    parser.add_argument("--root", default=".", help="repository root used for the default sink")
    parser.add_argument(
        "--artifact-workspace",
        default="",
        help=(
            "optional persistent workspace root used only for source-artifact and strict "
            "work-manifest verification"
        ),
    )
    parser.add_argument("--disease", default="wwox", help="disease model used for the default sink")
    parser.add_argument(
        "--manifest",
        default="",
        help="state manifest holding the ledger tail anchor; defaults to the repository manifest",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("validate", help="parse and chain-verify the ledger")
    subparsers.add_parser(
        "verify", help="validate, then check the tail anchor in the state manifest"
    )
    subparsers.add_parser(
        "anchor", help="re-anchor the state manifest to the current ledger tail"
    )
    status = subparsers.add_parser("status")
    status.add_argument("--pmid", default="")
    status.add_argument("--doi", default="")
    record = subparsers.add_parser("record")
    record.add_argument("--receipt", required=True, help="one receipt JSON file")
    record.add_argument(
        "--allow-small-source", action="store_true",
        help=("accept a source artifact that looks like an error page or is under 2 KB, for a "
              "legitimately tiny source that you have read and that is the real text"))
    record.add_argument(
        "--allow-private-output", action="store_true",
        help=("accept `outputs` that name a path under a root that never ships (staging/, files/, backup/, tmp/, overlay/, _qa/); "
              "for a named exception only: the release battery refuses such outputs on main"))
    record.add_argument(
        "--dry-run", action="store_true",
        help=("run every check `record` runs (validators, work manifest, chain, anchor, "
              "sequence) and write nothing - neither the ledger nor the state manifest"))
    rechain_cmd = subparsers.add_parser(
        "rechain",
        help="rebase this ledger's divergent events onto another ledger's history")
    rechain_cmd.add_argument(
        "--onto", required=True,
        help="the base ledger to rebase onto — e.g. `git show main:<ledger> > base.jsonl`")
    rechain_cmd.add_argument(
        "--rename", action="append", default=[], metavar="OLD=NEW",
        help=("renumber an event being moved, e.g. FTR-...-02=FTR-...-03. Repeatable, and a "
              "slide must be declared whole: all renames apply at once"))
    rechain_cmd.add_argument(
        "--repoint-manifests", action="store_true",
        help=("also rewrite the `receipt` field of every work manifest citing a renamed "
              "identifier. Without it a rename that would orphan such a citation is refused"))
    rechain_cmd.add_argument(
        "--dry-run", action="store_true",
        help="report the plan and write nothing")
    args = parser.parse_args()
    ledger = (
        Path(args.ledger)
        if args.ledger
        else default_ledger_path(Path(args.root), args.disease)
    )
    if args.manifest:
        manifest: Optional[Path] = Path(args.manifest)
    elif not args.ledger:
        manifest = default_manifest_path(Path(args.root))
    else:
        # The default manifest follows the LEDGER, never the working directory: a canonical
        # sink in another checkout anchors in that checkout's manifest, and a scratch ledger
        # has no default manifest at all (N1, see `foreign_manifest_error`).
        context = _authoritative_context(ledger)
        manifest = default_manifest_path(context[0]) if context is not None else None

    try:
        if args.command == "validate":
            receipts = load_ledger(ledger)
            print(f"OK: {len(receipts)} valid receipt(s)")
            return 0
        if args.command in ("verify", "anchor") and manifest is None:
            raise ValueError(
                f"{ledger} is not a repository receipt sink, so it has no default state "
                "manifest; pass --manifest <file> explicitly")
        if args.command == "verify":
            receipts = load_ledger(ledger)
            if not manifest.is_file():
                raise ValueError(f"state manifest does not exist: {manifest}")
            anchor_errors = validate_state_anchor(
                manifest.read_text(encoding="utf-8"), receipts
            )
            if anchor_errors:
                raise ValueError("; ".join(anchor_errors))
            print(f"OK: {len(receipts)} chained receipt(s), tail anchored in {manifest}")
            return 0
        if args.command == "anchor":
            receipts = load_ledger(ledger)
            foreign = foreign_manifest_error(ledger, manifest)
            if foreign:
                raise ValueError(foreign)
            if not write_state_anchor(manifest, receipts):
                raise ValueError(
                    f"{manifest} declares no fulltext_ledger_events/fulltext_ledger_head anchor"
                )
            print(f"ANCHORED: {len(receipts)} event(s), head {ledger_head(receipts)}")
            return 0
        if args.command == "record":
            receipt = json.loads(Path(args.receipt).read_text(encoding="utf-8"))
            persisted = append_receipt(
                ledger,
                receipt,
                manifest=manifest,
                artifact_root=(Path(args.artifact_workspace) if args.artifact_workspace else None),
                dry_run=args.dry_run,
                allow_small_source=args.allow_small_source,
                allow_private_output=args.allow_private_output,
            )
            if args.dry_run:
                print(f"DRY RUN OK: {persisted['event_id']} would be appended to {ledger} "
                      f"after {persisted.get(CHAIN_FIELD) or 'an empty ledger'}; "
                      "nothing written")
                return 0
            print(f"RECORDED: {persisted['event_id']}")
            # H0 (2026-09-24): a receipt landed alone left reading_state.md and
            # coverage_report.md stale until the next batch commit. The ledger is their input;
            # land them in the same commit. legend_commit.sh and task_close.py refuse a
            # candidate that leaves them stale (candidate_tree_freshness.py).
            registries = ledger.parent
            reason = "the dirty ledger is this receipt, committed with the surface"
            print("FOLLOW-UP: this append stales the surfaces derived from the ledger. On a "
                  "task branch, do nothing: task_close.py regenerates them on main after "
                  "landing. On main, `candidate_tree_freshness.py --regenerate` after the "
                  "commit, or regenerate and commit them with it (the reason below is true only while "
                  f"`git status --porcelain {registries}` lists nothing but the ledger):\n"
                  f"  python3 framework/scripts/reading_state.py --disease {args.disease} "
                  f"--out {registries / 'reading_state.md'} --inputs-dirty-because \"{reason}\"\n"
                  f"  python3 framework/scripts/coverage_report.py --disease {args.disease} "
                  f"--out {registries / 'coverage_report.md'} --inputs-dirty-because \"{reason}\"\n"
                  f"  python3 framework/scripts/candidate_tree_freshness.py --paths {ledger} "
                  f"{manifest} {registries / 'reading_state.md'} "
                  f"{registries / 'coverage_report.md'}   # what else the commit stales")
            context = _authoritative_context(ledger)
            if context is not None:
                # ADV-808: the write-time check above is satisfied by a copy under the recording tree, which may
                # be a linked worktree. Say what the shared checkout holds; the receipt stands either way.
                shared = evidence_roots(context[0], args.artifact_workspace)[-1]
                lines = source_bytes_lines([persisted], [shared])
                if any("NOT at " in line or "OTHER BYTES" in line for line in lines):
                    print(f"SOURCE NOT IN THE SHARED CHECKOUT ({shared}): copy it there; "
                          "a worktree's files/ is deleted with the worktree.", *lines, sep="\n", file=sys.stderr)
                try:
                    for line in stale_stamped_surfaces(context[0], context[1]):
                        print(line)
                except Exception as exc:  # the receipt is recorded; a failed check must not turn that into an error
                    print(f"NOT CHECKED: the ledger-stamped surfaces ({type(exc).__name__}: {exc})")
            return 0
        if args.command == "rechain":
            base_path = Path(args.onto)
            if not base_path.is_file():
                raise ValueError(f"base ledger does not exist: {base_path}")
            base = load_ledger(base_path)
            incoming = load_ledger(ledger)
            renames: dict[str, str] = {}
            for pair in args.rename:
                if pair.count("=") != 1 or not all(part.strip() for part in pair.split("=")):
                    raise ValueError(f"--rename expects OLD=NEW, got {pair!r}")
                old, new = (part.strip() for part in pair.split("="))
                if old in renames:
                    raise ValueError(f"--rename {old} declared twice")
                renames[old] = new
            # Fail closed BEFORE the ledger is touched: a rename that leaves a manifest
            # citing the vacated identifier is the defect this check exists for, and
            # discovering it after the write means two commits for one change.
            outside = manifests_naming(renames, Path(args.root), args.disease)
            if outside and not args.repoint_manifests:
                listing = "; ".join(f"{path.name} cites {old}"
                                    for path, old in sorted(outside.items()))
                raise ValueError(
                    f"--rename would move {len(outside)} identifier(s) that work manifests "
                    f"still cite: {listing}. A rename repairs the ledger and re-points every "
                    "reference held outside it in silence. Re-run with --repoint-manifests to "
                    "move both in one operation, so the ledger and the manifests land in the "
                    "same commit.")
            for first, second in parallel_roots(base, incoming):
                print(f"Review parallel null parents {first} and {second}. "
                      "Check chronology and preserve both bodies. Never infer a parent.", file=sys.stderr)
            merged, moved, shared = rechain(base, incoming, renames)
            print(f"BASE:     {len(base)} event(s) from {base_path}")
            print(f"INCOMING: {len(incoming)} event(s) from {ledger}")
            print(f"SHARED:   {shared} event(s) — the two histories agree up to here")
            for event in already_merged(base, incoming, shared, renames):
                print(f"  ALREADY {event.get('event_id')}  identical in the base — merged "
                      f"once before, not appended again")
            if not moved:
                print("NOTHING TO REBASE: this ledger adds no event the base does not have")
                return 0
            reverse = {new: old for old, new in renames.items()}
            for event in moved:
                identifier = event.get("event_id")
                was = reverse.get(str(identifier))
                print(f"  MOVE {identifier}"
                      + (f"  (was {was})" if was else "")
                      + f"  {event.get('evidence_depth', '?')}  "
                      f"pmid {event.get('study_id', {}).get('pmid', '?')}")
            for path, old in sorted(outside.items()):
                print(f"  REPOINT {path.name}  {old} -> {renames[old]}")
            if args.dry_run:
                print(f"DRY RUN: {len(moved)} event(s) would move; "
                      f"the ledger would hold {len(merged)}. Nothing written.")
                return 0
            write_rechained_ledger(ledger, merged, manifest=manifest)
            # After the ledger, never before: if the write fails, the manifests still cite
            # identifiers that still exist, which is a state someone can re-run from.
            for line in repoint_manifests(outside, renames):
                print(f"REPOINTED: {line}")
            print(f"REBASED: {len(moved)} event(s) moved onto {len(base)}; "
                  f"{len(merged)} chained, head {ledger_head(merged)}")
            print(f"ANCHORED: {manifest}")
            return 0

        pmid = args.pmid.strip()
        doi = normalise_doi(args.doi)
        if not pmid and not doi:
            raise ValueError("status needs --pmid or --doi")
        # `status` is the command the protocol tells an agent to trust before re-reading a
        # paper, so it must answer with the receipts that still STAND. Filtering the raw
        # ledger reported a withdrawn complete read as a complete read — and counted the
        # invalidation event beside it, showing two where there should be zero.
        matches = [item for item in active_receipts(load_ledger(ledger))
                   if same_study(item, pmid, doi)]
        matches.sort(key=lambda item: DEPTHS[item["evidence_depth"]], reverse=True)
        print(json.dumps(matches, indent=2, ensure_ascii=False))
        # stderr, so the JSON on stdout stays parseable.
        for line in source_bytes_lines(matches, evidence_roots(Path(args.root), args.artifact_workspace)):
            print(line, file=sys.stderr)
        return 0 if any(item["evidence_depth"] == "complete_fulltext_read" for item in matches) else 1
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
