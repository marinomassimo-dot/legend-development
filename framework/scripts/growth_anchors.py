#!/usr/bin/env python3
"""Self-anchoring growth constraints — no number a human must remember to update.

LEGEND never stops growing, so every constant that encodes "how big the system is right now"
is a defect waiting for a quiet birthday. Four such constants existed on 2026-08-06:
``EXPECTED_COUNTS`` in the canonical-structure test, the two grandfathering baselines in the
state manifest, and the DisMech ``scope_sha256`` values. Each required a person to remember,
after doing the work, to also update a number.

**The criterion this module implements is sharper than "automate it": updating a constraint
must cost at least as much as complying with it.** ``fulltext_receipts.py`` is healthy not
because it is automatic but because re-anchoring the ledger requires having produced a valid
append. When updating is cheaper than conforming, the guard is already lost — someone bumps
the number to make the suite green, which is exactly the gesture the check existed to prevent.
That happened here on 2026-08-06, with a diligent explanatory comment attached, and it went
unnoticed until the operator asked whether the design assumed growth.

Two policies, because the constants come in two shapes:

``declared_growth``
    Structural cardinality — canonical claims, integrated papers, corpus placeholders,
    literature records. These *should* grow. A batch may only move them by declaring the
    delta it made, and the recorder recomputes the registries and refuses a declaration that
    does not match. You cannot bump the number without stating a change you actually made,
    so the dishonest path is not merely expensive, it is closed.

``non_increasing``
    Grandfathered debt — registry-only full-text declarations, unread premises. These may
    only fall. An increase blocks; a decrease is re-anchored **by this tool**, because
    tightening a ratchet is always safe and asking a human to lower a number is precisely
    how the number stops being lowered. There is no value here for anyone to type.

The ledger is append-only and hash-chained, and its tail is anchored in the state manifest,
mirroring ``fulltext_receipts.py`` exactly — a proven idiom in this repository rather than a
new one. The two legacy manifest fields are kept in sync rather than moved, because
``legend_lint.py`` and ``session_self_eval.py`` already read them; that asymmetry is
deliberate and is recorded here so the next reader does not take it for an oversight.

Scale assumption, stated out loud as the growth principle requires: this module measures the
whole registry set on every invocation. At the present scale that is milliseconds. It stays
linear in registry size, so it remains cheap into the millions of records; if measurement ever
dominates a batch, cache the measurement, never the anchor.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
LEDGER_REL = "framework/state/growth_anchors.jsonl"
MANIFEST_REL = "framework/state/state_manifest_current.md"
# The manifest's cold half: earlier batch scopes live here, and the backlog reads both.
HISTORY_REL = "framework/state/state_history.md"

CHAIN_FIELD = "anchor_prev_hash"

ANCHOR_EVENTS = re.compile(r"(?m)^(growth_anchor_events:\s*)(\S+)\s*$")
ANCHOR_HEAD = re.compile(r"(?m)^(growth_anchor_head:\s*)(\S+)\s*$")
RATCHET_BASELINE = re.compile(
    r"(?m)^(registry_only_fulltext_declarations_baseline:\s*)(\d+)\s*$")
RATCHET_IDS = re.compile(r"(?m)^(registry_only_fulltext_declaration_ids:\s*)(\[[^\n]*\])\s*$")
UNREAD_BASELINE = re.compile(r"(?m)^(unread_premise_baseline:\s*)(\d+)\s*$")
# The same two-field shape as the ratchet above, and for the same reason: the count alone is
# a number a human can edit, the ID list is a claim the tool re-derives. Lowering the baseline
# by hand means naming which manifest left the set, and `evaluate` goes and looks.
PANEL_LEGACY_BASELINE = re.compile(
    r"(?m)^(panel_relation_legacy_baseline:\s*)(\d+)\s*$")
PANEL_LEGACY_IDS = re.compile(r"(?m)^(panel_relation_legacy_ids:\s*)(\[[^\n]*\])\s*$")
# 🔴 The single definition of which measurements are ratchets. It exists because adding the
# third one found the same tuple written out in FOUR places — `evaluate`, `cmd_record`,
# `cmd_tighten` and a message that said "both ratchets" — so a key added to one and forgotten
# in another would anchor in `check` and never anchor in `record`, and the ratchet would
# report the same violation forever while looking like it was being maintained. That is the
# uneven-application failure this repository keeps finding in itself; here it is again, in the
# module that exists to prevent it.
RATCHET_KEYS: tuple[tuple[str, str], ...] = (
    ("registry_only_fulltext", "registry-only full-text declarations"),
    ("unread_premises", "unread premises"),
    ("panel_relation_legacy", "manifests without a panel/text relation"),
)
UNREAD_MEASURED = re.compile(r"(?m)^(unread_premise_measured_on:\s*)(\S+)\s*$")

STRUCTURAL_KEYS = ("claims", "papers", "corpus", "literature")

REGISTRIES = {
    "claims": "disease-models/{disease}/registries/claim_registry_current.md",
    "papers": "disease-models/{disease}/registries/paper_registry_current.md",
    "literature": "disease-models/{disease}/registries/literature_tracking_log_current.md",
}

# --- third policy: `scale_trigger` -------------------------------------------------------
#
# The two policies above answer "is the anchored number still true?". Neither answers "is
# this surface still a workable shape?", and that is a different question with a different
# failure mode: nothing is corrupt, the registry simply outgrows the thing it is.
#
# 🔴 THE TRIGGER WAS A BYTE SIZE UNTIL 2026-10-20, AND MEASURING CHANGED IT.
# `REGISTRY_SIZE_TRIGGER_BYTES = 1 MiB` fired at a size nobody could tie to a harm, and the
# paper registry then crossed it and was deferred twice. The decision packet written for the
# third deferral measured what size actually costs
# (`governance/design_records/registry_scale_decision_packet_20261020.md`): session context 0
# bytes at every profile below FULL, a record lookup 0.83 s, a record-scoped edit 0.17 s, a
# depth screen 0.62 s, LINT 7.85 s over the whole repository. Nothing the metabolic batch of
# 2026-10-19 paid was attributable to file size. The one structural pain it paid repeatedly —
# an append conflict at the end of one file between parallel branches — is not cured by
# sharding by record range, since every new record lands in the last shard. Against that, any
# split costs about 20 tools, 26 tests and 370 linking documents, paid once, to buy nothing
# that was measured. A trigger that fires where no harm is measurable spends operator turns on
# a non-question, so the Orchestrator's decision of 2026-10-20 (on the operator's delegation)
# re-founded it on COST: ORCHESTRATOR DECISION 2026-10-20 — adopt A, plus the discovery-ledger
# change-log move; B (shard by record range), C (shard by year) and D (event store) rejected;
# E (cold/hot history split per record) deferred to this trigger rather than to a date.
#
# WHAT IS MEASURED, and why these two numbers and not a third. Both are the cost that a split
# would actually change, and both are paid per surface:
#
#   record_access_seconds   read the surface and split it into records, then take one whole
#                           record out — what every `registry_records.py get` pays before it
#                           can answer, and the only part of that cost which grows with the
#                           file.
#   record_rewrite_seconds  re-serialise every record — what a record-scoped edit and a
#                           BATCH_COMMIT propagation pay per operation.
#
# LINT's 7.85 s is deliberately NOT an axis here: it is repo-wide, cannot be attributed to one
# surface, and measuring it would mean running from inside the module `legend_lint.py` itself
# imports. Context cost is not an axis either, for the plainest reason: it is zero and
# structurally so — no profile below FULL preloads a registry, and record-level access is how
# every session reads them.
#
# Measured, never declared, on every invocation; the best of three runs is kept, because a
# trigger that fires when the host was briefly busy teaches sessions to ignore it.
SCALE_MEASUREMENT_RUNS = 3

# The thresholds, each with its rationale, as the growth principle requires of any number that
# decides something. They are budgets per surface, not sizes, and they carry about an order of
# magnitude of headroom on purpose: the question is whether reading and editing a surface has
# become slow enough to change behaviour, and the answer today is no.
SCALE_COST_BUDGETS: dict[str, tuple[float, str]] = {
    # The cross-surface lookup a Scientist actually runs measured 0.83 s end to end with the
    # largest surface's split inside it at 0.009 s (this tool's own measurement, 2026-10-20,
    # papers: 1,541,499 bytes, 813 records). At 0.25 s for one surface that lookup has
    # passed roughly 1.5-2 s — the latency at which the measured behaviour changed before
    # record-level access existed: sessions stopped reading records and grepped instead
    # (zero `Read` calls on either large registry across four transcripts, 24 ad-hoc greps,
    # `framework/scripts/README.md`). That is the harm, and it is a reader's harm.
    "record_access_seconds": (0.25, "a session's record lookup stays under ~2 s end to end"),
    # A record-scoped edit measured 0.17 s end to end on the largest registry, of which the
    # re-serialisation is 0.001 s. A batch applies tens of operations, so 0.25 s per operation
    # is where one BATCH_COMMIT's propagation passes a minute of pure re-serialisation.
    "record_rewrite_seconds": (0.25, "one batch's propagation stays under ~1 min of rewriting"),
}

# Which surfaces are watched. The three canonical registries, plus the discovery ledger, which
# had NO scale anchor at all until this decision although it was the third-largest surface in
# the repository (798 KB on 2026-10-20) and grows with every wave's leads.
SCALE_SURFACES = {
    **REGISTRIES,
    "discovery": "disease-models/{disease}/research/discovery_ledger_current.md",
}

# An acknowledgement is how "we looked, and we are deferring" is recorded. It binds to the
# cost measured when it was made and **expires** once that cost grows a further quarter,
# mirroring the freeze contract's drift acknowledgements: without expiry, `resolved` decays
# into `ignored once, ignored forever`, which is the state this whole module exists to
# prevent. Deferring again is cheap; deferring silently and permanently is not available.
# (Events before 2026-10-20 carry size-bound `scale_ack` values under the old byte policy.
# They are history and are never rewritten; the cost policy reads `scale_cost_ack` only, so a
# stale byte acknowledgement can neither silence nor fire this trigger.)
SCALE_ACK_MARGIN = 0.25

# 🔴 Never auto-renewed. An agent may record the first two deferrals of a surface, with the
# reasoning that is the whole value of the record. From the THIRD, `acknowledge-scale` refuses
# unless `--operator-decision` names the instruction it is acting on — the escalation this
# module declared as a known gap when the byte trigger was written, and the condition Mirror
# review A7 set on 2026-10-20 ("a third renewal should be refused until the operator has
# decided"). Nothing about it is an approval queue: the report stays visible either way, and
# what is refused is an agent silencing it a third time on its own authority.
SCALE_ACK_AGENT_RENEWALS = 2

# The splitter the cost measurement uses. It is deliberately NOT `HEADINGS`: that dict is the
# repository's definition of a canonical RECORD, and the registries, the discovery ledger and
# anything watched later each name records differently (`## PAPER n`, `### DL-MECH-nnn`). What
# is being timed is the parse a reader pays before it can hand back one block, so splitting on
# every second- or third-level heading is the right shape and a fair upper bound of it. No
# consumer takes identity from this pattern, so it cannot drift into a second definition of
# what a record is — the failure `heading_re` exists to prevent.
ANY_RECORD_HEAD = re.compile(r"(?m)^#{2,3}[ \t]+\S.*$")

# These four patterns ARE the definition of "a canonical record" for the whole repository.
# They were lifted verbatim from `scripts/test_canonical_structure.py`, which owned the
# cardinality before this module existed, and that test now imports them from here instead of
# keeping a second copy. The reason is the one this module exists to serve: a first draft of
# these patterns used `^## LIT-\d+` and silently missed the six `LIT-EX-NNN` records, which
# would have re-anchored the literature count six lower than the check it replaced. Two
# implementations of "what counts" drift, and the drift is invisible until they disagree about
# a real record.
#
# 🔴 That drift was found in production on 2026-08-08, and it was not a counting error.
# `coverage_report.py` carried a fifth copy that knew `PAPER n` and `CORPUS Pn` but not
# `CORPUS-STUB-n`. An unrecognised heading does not merely go uncounted — **it does not split
# the record**, so 168 stub bodies were absorbed into whichever record preceded them, and the
# repeated `**Key:**` lines overwrote that record's own fields. `PAPER 032`, the sole primary
# source of `CLAIM 026`, was therefore read as `PMID 23446842` — a different, retracted
# paper — with its `Status` flipped from `claim_linked` to `not_processed`. Receipt matching
# keys off exactly that field, so the record resolved against another study's reading history.
# A parser that silently mis-attributes is worse than one that silently under-counts, and the
# two failures have the same single cause: a record convention known to some consumers and not
# others.
#
# 🔴 The scope of that consequence, stated exactly — an incident narrative embedded in the
# definition everyone imports must not itself overshoot, which is the whole discipline this
# repository runs on. The mis-resolution reached `coverage_report.py` and, through it, the
# LINT registry-declaration ratchet, which imports that parser. The ratchet's **verdict was
# unchanged**: `PAPER 032` classifies `full_text` under both parses and is grandfathered
# either way, so no gate fired and none should have. What was wrong was the attribution, not
# a block that was missed. An earlier draft of this comment claimed the ratchet read it that
# way with consequence; a blind review refuted that, and the correction is kept visible here
# rather than quietly rewritten.
#
# So the alternation fragments live here, once, and every consumer composes them. Adding a
# record convention is a one-line change in this dict; forgetting to tell a consumer about it
# is no longer possible.
RECORD_PATTERNS = {
    "claims": r"CLAIM\s+\d+",
    "papers": r"PAPER\s+\d+",
    # 🔴 THREE FORMS, ONE CONVENTION. `CORPUS-STUB-n` and `CORPUS Pn` are the two forms of the
    # 2026-08-06 harvest index: n is the corpus-paper number, stubs hold 1-179 and P records
    # 182-400. `CORPUS PMID n` is the POST-HARVEST form, added 2026-09-20 for the first corpus
    # source discovered after that snapshot. It carries no corpus-paper number because it has
    # none — inventing one would claim a position in a harvest the paper was never in, and the
    # 31 gaps inside 182-400 are other papers' numbers — so its identity is the PMID, which is
    # primary, stable and already how every receipt and manifest names a study. No second
    # numbering, no allocator, no migration: the historical ids are untouched and keep working.
    "corpus": r"CORPUS\s+PMID\s+\d+|CORPUS(?:-STUB-|\s+P)\d+",
    "literature": r"LIT-(?!\[)[A-Z0-9-]+",
}


def heading_re(*keys: str) -> re.Pattern[str]:
    """A `^## <id>$` matcher over one or more record conventions, capturing the identifier.

    Consumers that split a registry into records must pass **every** convention that file
    uses. Passing a subset is the defect described above: the omitted records are not just
    missed, their bodies contaminate their neighbours.
    """
    unknown = [key for key in keys if key not in RECORD_PATTERNS]
    if unknown:
        raise KeyError(f"unknown record convention(s): {', '.join(unknown)}")
    if not keys:
        raise KeyError("at least one record convention is required")
    # Each fragment is isolated in a non-capturing group before it is joined, and the result
    # is asserted to expose exactly one group. Without this, the docstring's promise that
    # "adding a convention is a one-line change in this dict" is a trap: a fragment written
    # with a capturing group — `r"NOTE-(\d+)"` is the obvious way to write one — silently
    # flips `findall` from returning identifiers to returning tuples, in every consumer at
    # once. `structural_identifiers`, the growth-anchor cardinality that depends on it, and
    # `parse_corpus_ids` would all break in different and confusing ways.
    body = "|".join(f"(?:{RECORD_PATTERNS[key]})" for key in keys)
    pattern = re.compile(r"(?m)^##\s+(" + body + r")\s*$")
    if pattern.groups != 1:
        raise ValueError(
            f"record patterns {keys} expose {pattern.groups} capture groups; each fragment "
            f"must use non-capturing groups only, so findall keeps returning identifiers"
        )
    return pattern


HEADINGS = {key: heading_re(key) for key in RECORD_PATTERNS}

# The paper registry interleaves all three of its conventions in one file, so anything that
# splits it into records must use this, never a subset.
#
# Known and currently inert: `coverage_report.py` imports this module at module level while
# `measure_registry_only()` imports `coverage_report` lazily, so running THIS file as a script
# loads `growth_anchors` twice — once as `__main__`, once as itself. Every shared value here
# is an immutable pattern, so the duplicate is harmless today. It is recorded because the
# design's invariant is object *identity*, and that invariant is false inside this module's
# own entrypoint. Do not hoist the lazy import in `measure_registry_only()` to module scope:
# that turns a latent duplicate into a real circular import.
PAPER_REGISTRY_RECORD = heading_re("papers", "corpus")


# --------------------------------------------------------------------------- measurement

def measure_structural(root: Path, disease: str) -> dict[str, int]:
    """Count canonical records straight from the registries.

    Deliberately re-derived on every call rather than cached. A cached cardinality is the
    same defect as a hardcoded one, one indirection further away.
    """
    papers_text = (root / REGISTRIES["papers"].format(disease=disease)).read_text(
        encoding="utf-8")
    claims_text = (root / REGISTRIES["claims"].format(disease=disease)).read_text(
        encoding="utf-8")
    literature_text = (root / REGISTRIES["literature"].format(disease=disease)).read_text(
        encoding="utf-8")
    return {key: len(identifiers) for key, identifiers in
            structural_identifiers(claims_text, papers_text, literature_text).items()}


def measure_registry_bytes(root: Path, disease: str) -> dict[str, int]:
    """Size of each canonical registry on disk, measured, never declared.

    A size a human types is a size a human maintains, and this module exists because that
    arrangement fails quietly.
    """
    return {name: (root / template.format(disease=disease)).stat().st_size
            for name, template in sorted(REGISTRIES.items())}


def measure_surface_cost(root: Path, disease: str) -> dict[str, dict[str, float]]:
    """Per surface: its size, its record count, and the two costs the trigger watches.

    Measured, never declared, and the best of `SCALE_MEASUREMENT_RUNS` runs is kept so a busy
    host cannot fire the trigger. A surface the checkout does not have is reported absent
    rather than silently skipped — a missing measurement is not a clean one.
    """
    out: dict[str, dict[str, float]] = {}
    for name, template in sorted(SCALE_SURFACES.items()):
        path = root / template.format(disease=disease)
        if not path.is_file():
            out[name] = {"absent": True}
            continue
        access: list[float] = []
        rewrite: list[float] = []
        records = 0
        for _ in range(SCALE_MEASUREMENT_RUNS):
            started = time.perf_counter()
            text = path.read_text(encoding="utf-8")
            heads = list(ANY_RECORD_HEAD.finditer(text))
            bounds = [(heads[index].start(),
                       heads[index + 1].start() if index + 1 < len(heads) else len(text))
                      for index in range(len(heads))]
            if bounds:
                middle = bounds[len(bounds) // 2]
                _one_whole_record = text[middle[0]:middle[1]]
            access.append(time.perf_counter() - started)
            records = len(bounds)
            started = time.perf_counter()
            _reserialised = "".join(text[start:end] for start, end in bounds)
            rewrite.append(time.perf_counter() - started)
        out[name] = {
            "bytes": float(path.stat().st_size),
            "records": float(records),
            "record_access_seconds": round(min(access), 4),
            "record_rewrite_seconds": round(min(rewrite), 4),
        }
    return out


def render_surface_cost(costs: dict[str, Any]) -> str:
    """One line per watched surface: measured value beside the budget that judged it."""
    lines = []
    for name, row in sorted(costs.items()):
        if not isinstance(row, dict) or row.get("absent"):
            lines.append(f"  scale: {name:<11} ABSENT from this checkout — not measured")
            continue
        axes = " · ".join(
            f"{axis.replace('_seconds', '')} {float(row.get(axis) or 0.0):.3f}/{budget:.2f}s"
            for axis, (budget, _why) in sorted(SCALE_COST_BUDGETS.items()))
        lines.append(f"  scale: {name:<11} {row.get('bytes', 0) / 1024:7.0f} KB · "
                     f"{int(row.get('records') or 0):4d} records · {axes}")
    return "\n".join(lines) if lines else "  scale: no watched surface measured"


def scale_triggers(live: dict[str, Any], state: dict[str, Any]) -> list[str]:
    """Surfaces over a measured-cost budget whose deferral is missing or has expired.

    Returns human-readable lines, each naming the MEASURED value beside the budget it was
    judged against, so the next reader sees why it did or did not fire. This never reports a
    violation: nothing here is wrong, something here is *due*.
    """
    acknowledged = (state or {}).get("scale_cost_ack") or {}
    lines: list[str] = []
    for name, costs in sorted((live.get("surface_cost") or {}).items()):
        if not isinstance(costs, dict) or costs.get("absent"):
            continue
        for axis, (budget, rationale) in sorted(SCALE_COST_BUDGETS.items()):
            measured = float(costs.get(axis) or 0.0)
            if measured <= budget:
                continue
            at = (acknowledged.get(name) or {}).get(axis)
            where = (f"{name}: {axis} measured {measured:.3f} s against a {budget:.3f} s "
                     f"budget ({rationale})")
            if at is None:
                lines.append(
                    f"SCALE_TRIGGER: {where}. The storage decision is due — see "
                    f"`governance/design_records/registry_scale_decision_packet_20261020.md` "
                    f"for the options and the costs. Record the outcome with "
                    f"`growth_anchors.py acknowledge-scale --note '<decision>'`.")
            elif measured > at * (1 + SCALE_ACK_MARGIN):
                lines.append(
                    f"SCALE_TRIGGER: {where}, a further {(measured / at - 1) * 100:.0f}% "
                    f"beyond the {at:.3f} s at which the deferral was acknowledged. The "
                    f"acknowledgement has expired; decide again.")
    return lines


# --------------------------------------------------------- the commit-candidate backlog
#
# 🔴 The mirror of the unread-premise ratchet, and it was missing for the same reason that one
# was: leaning on a paper writes nothing anywhere, and neither does *finishing a reading and
# not promoting it*. The system measured what had not been READ and never what had been read
# and not PROPAGATED.
#
# Measured 2026-08-10, and the defect turned out to be one level earlier than "nobody counts
# them". `staging/` held 12 `commit_candidate_*.md`, of which most were long since propagated
# — three in BATCH_20260726_001, five in BATCH_20260806_002, four in the batches of that
# morning. Only 5 of the 12 carried a `Status:` line at all, and in every case it was a claim
# or paper status copied into the body, never the candidate's own lifecycle. So the population
# a counter would count HAD NO STATE, and a "≥ 5 candidates" trigger reading that directory
# would have fired permanently and meant nothing — an alarm nobody looks at, which is the one
# thing the growth section asks us not to build.
#
# The state is therefore DERIVED, not added. A `candidate_status:` field would be a value
# someone must remember to flip, and flipping it costs less than propagating — so on the day
# the queue is inconvenient, the field moves instead of the work. Updating a constraint must
# cost at least as much as complying with it. The signal already exists, written for another
# purpose: every `batch_*_scope` in the state manifest or its history names the candidates
# that batch propagated. Consumed = named in a scope. Pending = on disk and named nowhere. The only way
# to lower the number is to actually propagate, because the scope is what records it.
# 🔴 Revised 2026-09-13 (`ORCH-GROWTH-ANCHORS-CC-DISCOVERY-20260913`). The queue directory below
# holds `CC-*.md` files and nothing else under the historical stem, so this filter measured a
# live queue of 27 pending candidates as an empty backlog. Both stems are candidates; anything
# else in the directory (`PROPOSAL-*`, notes) is not.
CANDIDATE_STEM = re.compile(r"^(?:commit[_-]candidate[_-]|CC-)(.+)$", re.I)
# A disposition is the integrator's append-only `## BATCH DISPOSITION` block in the candidate
# itself (prompt_batch_commit.md Phase 7), read at its LAST heading, because later batches
# append and never rewrite. A mention of the words in prose is not a heading.
DISPOSITION_HEADING = re.compile(r"(?m)^#{1,6}\s*BATCH DISPOSITION\b")
# 🔴 The status is the thing that CLOSES a candidate, and the pattern that read it required one
# exact spelling: `**Status:**` with the colon inside the bold and the value outside it. Both
# candidates BATCH_20260928_001 propagated wrote
#     **Nothing above this line was rewritten.** **Status: `PROPAGATED`** — all 19 operations
# i.e. the colon and the backticked value inside one bold span. No match, so no closing status was
# found and both stayed in the backlog: the counter said 30 where the real backlog was 28, and the
# batch that wrote them never learned its close had not counted. Everything after `**Status` up to
# the first letter is now punctuation to skip — colon, closing asterisks, backtick, spaces, in any
# order — because which of those a writer used is not a statement about the candidate.
#
# 🔴 AND THE FIELD IS CALLED `Verdict` MORE OFTEN THAN IT IS CALLED `Status`. Measured over the 30
# candidates the counter listed: 26 disposition blocks write `**Verdict: `PROPAGATED`.**` and only
# the two 2026-09-28 ones write `Status`. The parser knew one of the two names, so 16 candidates
# that declare a plain closing verdict were counted as open — the same defect as the punctuation,
# one field name over, and much larger. Both names are the same act and both are read.
DISPOSITION_STATUS = re.compile(r"\*\*(?:Status|Verdict)\b[^A-Za-z]*([A-Z][A-Z ]*[A-Z])")
# A disposition block whose status is unreadable is a CHECK_ERROR — except for the ones already on
# disk when the check was written, which are named here rather than absorbed into a number. A
# candidate is append-only and is not edited to satisfy a tool: this list is the declared debt, and
# ANY OTHER unreadable block fails `check`, so the next one is loud at write time. Never add to it
# to make a run pass; fix the line instead.
KNOWN_UNREADABLE_DISPOSITIONS = frozenset({
    # `**Status confirmed: `PROPAGATED IN PART`**` — a fourth spelling, with a word between the
    # field name and its value. Its verdict is IN PART either way, so the backlog count is
    # unaffected; what is affected is that a close-shaped line cannot be read, which is exactly
    # what this check exists to say out loud.
    "CC-20260922-CLAIM025-SIGN-INVARIANCE-01",
})
DISPOSITION_CLOSING = ("PROPAGATED", "INTEGRATED", "SUPERSEDED", "CLOSED", "NOT INTEGRATED")
HEADER_STATUS = re.compile(r"(?m)^\*\*Status:?\*\*:?\s*(.+)$")
CANDIDATE_ID_LINE = re.compile(r"(?m)^\*\*Candidate ID:\*\*\s*(\S+)")
CANDIDATE_BACKLOG_TRIGGER = 5


def candidate_key(value: str) -> str:
    """Fold a candidate identifier to what two spellings of it have in common.

    The corpus holds `CC-2026-07-05-001` and `CC-20260726-001` — the same scheme punctuated
    two ways — and file names that carry neither prefix nor dashes
    (`commit_candidate_20260810_42422765_S8.md` for `CC-20260810-42422765-S8`). Comparing raw
    strings would report every candidate as pending, which is worse than not counting: a
    number that is always wrong in the alarming direction trains people to ignore it.
    """
    return re.sub(r"[^0-9A-Z]", "", value.upper())


def candidate_identity(path: Path) -> str:
    """The candidate's own ID where it declares one, else derived from the file name.

    Preferring the declared line matters: the file name is a convention and the ID is what the
    batch scope will name. Where a candidate declares neither, the derivation is still
    deterministic, and `candidate_key` makes the two spellings meet.
    """
    try:
        declared = CANDIDATE_ID_LINE.search(path.read_text(encoding="utf-8"))
    except OSError:
        declared = None
    if declared:
        return declared.group(1).strip()
    stem = CANDIDATE_STEM.match(path.stem)
    return "CC-" + (stem.group(1) if stem else path.stem).replace("_", "-").upper()


def candidate_disposition(text: str) -> str | None:
    """`closed`, `pending`, `unreadable`, or None when the candidate carries no lifecycle record.

    The protocol keeps a DEFERRED candidate in the queue, and a candidate applied IN PART still
    owes its remaining sections, so neither closes it. A pre-2026-09-09 candidate records its
    lifecycle only in its header `Status`, naming the batch that committed it.

    🔴 `unreadable` exists because widening the pattern is the SMALLER half of the fix. A batch
    writes a disposition block, moves on, and the counter disagrees in silence — which is how two
    closed candidates spent a day being counted as open. A disposition block whose status this
    parser cannot read is therefore a distinct, reported state: it still counts as pending, so the
    count fails closed, and `check` names the file so the AUTHOR learns instead of the next reader
    guessing. Same choice `candidate_tree_freshness` made for an undeclared generated surface: an
    input the tool cannot read is CHECK_ERROR by design, never a quiet zero.
    """
    headings = [match.start() for match in DISPOSITION_HEADING.finditer(text)]
    if headings:
        status = DISPOSITION_STATUS.search(text, headings[-1])
        if status is None:
            return "unreadable"
        label = status.group(1).strip()
        closing = label.startswith(DISPOSITION_CLOSING) and "IN PART" not in label
        return "closed" if closing else "pending"
    header = HEADER_STATUS.search(text)
    if header and re.search(r"committed|INTEGRATED|already propagated", header.group(1), re.I) \
            and re.search(r"BATCH_\d", header.group(1)):
        return "closed"
    return None


def candidate_directories(root: Path, disease: str) -> list[Path]:
    return [
        root / "staging",
        root / "disease-models" / disease / "research" / "commit_candidates",
    ]


# 🔴 NAMING A CANDIDATE IN A SCOPE CLOSES IT, WHATEVER THE SENTENCE AROUND THE ID SAYS.
#
# `Consumed = named in a scope` is read by `key in blob` over the WHOLE folded text of the manifest
# and its history: there is no reading of the sentence the id sits in, and there cannot be one — a
# scope is a paragraph of prose, not a grammar. Measured 2026-09-28 and it has already happened
# twice:
#
#  · `batch_20260928_005_scope` on `main` names `CC-20260928-GRAPH-HYGIENE-01` inside the words
#    "NOT IN SCOPE and still queued", and CLOSED it. The candidate is on disk, carries no
#    disposition, was never propagated, and the backlog counts 15 where it is 16.
#  · `BATCH_20260928_006`'s first draft scope named one candidate inside "QUEUED AND DELIBERATELY
#    NOT PROPAGATED HERE" and a PEER's candidate inside "ROUTED ELSEWHERE, NOT TOUCHED", closing
#    both — dropping the backlog 15 → 14 and closing another actor's candidate with no disposition
#    written by its author. A human reading the backlog list caught it; no check saw it.
#
# WHY THIS IS WORSE THAN AN ORDINARY WRONG NUMBER, and why it is reported rather than triaged:
# the backlog is a TRIGGER — `CANDIDATE_BACKLOG_TRIGGER` is what fires the next BATCH_COMMIT — so
# the error is silent by construction, and it damages the candidate's AUTHOR, who is not the actor
# who wrote the scope. Nothing the author can run would have told them.
#
# THE FIX IS AN ASYMMETRY, NOT A GRAMMAR. Retrofitting a declared `propagated_ids:` field would
# require editing two dozen historical scopes in `state_history.md`, which is a history rewrite
# (§21d RESERVED) — and a scope that declares its own ids is still prose about itself. What is
# checkable without touching history is the asymmetry the defect always has: a candidate closed by
# a MENTION alone, with no `## BATCH DISPOSITION` block of its own. A mention is what one actor
# wrote ABOUT a candidate; a disposition block is what the propagation wrote ON it. Only the second
# is an attestation, and `prompt_batch_commit.md` Phase 7 already requires it of every candidate a
# batch propagates. So a mention-only close means either the batch skipped Phase 7, or the scope
# named an id it did not propagate — and both are worth one loud line.
#
# WHERE IDS ARE SAFE. Only `state_manifest_current.md` and `state_history.md` are folded here, so
# an id named anywhere else closes nothing: a batch report, `capability_scout_log.md` (verified —
# it is neither file and is not read by this module), a candidate's own text, `analysis/`,
# `governance/`, a commit message. A scope that must discuss a candidate it did not propagate says
# so in its report, not in the manifest.
#
# Each entry is DECLARED with what it is, never absorbed into a number — the same choice
# `KNOWN_UNREADABLE_DISPOSITIONS` makes one field over. `closed` means the mention records a real
# propagation that predates Phase 7 disposition blocks; `queued` means the mention is prose and the
# candidate is still owed, so it counts as PENDING and the backlog stops being one short. Never add
# an entry to make a run pass: write the disposition block, or de-name the id.
#
# 🔴 EMPTY ON PURPOSE since 2026-10-03, and that is the intended end state. The four entries this
# list carried — `CC-20260826-SEIZURE-RECONCILIATION-01`, `CC-20260920-EIGHT-RECORD-CLASSIFICATION-01`,
# `CC-20260920-REGISTRY-LEDGER-DEPTH-01` (all three `closed`, propagated before Phase 7 existed) and
# `CC-20260928-GRAPH-HYGIENE-01` (`queued`: named inside *«NOT IN SCOPE and still queued»* and never
# propagated) — were retired by `BATCH_20261003_001`, which wrote each candidate's own
# `## BATCH DISPOSITION` block instead. A declaration is a promise to pay a debt, not a place to keep
# it: once the author's own record exists, the entry is dead weight and the `[STALE]` line above says
# so. The mechanism is exercised by `test_growth_anchors.py` against synthetic ids, so it stays tested
# with the list empty.
DECLARED_MENTION_CLOSURES: dict[str, tuple[str, str]] = {}


def measure_candidate_backlog(root: Path, disease: str) -> list[str]:
    """Candidate files present on disk that no disposition record or batch scope closes."""
    return survey_candidates(root, disease)[0]


def measure_mention_only_closures(root: Path, disease: str) -> list[str]:
    """Candidates a manifest/history MENTION closes, with no disposition block of their own.

    Separate from the backlog and from `unreadable_dispositions` because it is a third statement:
    not "work is due" and not "the author's close cannot be parsed", but "nothing the candidate's
    own author wrote says this was propagated, and a sentence somebody else wrote closed it".
    """
    return survey_candidates(root, disease)[2]


def measure_unreadable_dispositions(root: Path, disease: str) -> list[str]:
    """Candidates whose `## BATCH DISPOSITION` block carries a status this parser cannot read.

    Separate from the backlog because it is a different statement: the backlog says work is DUE,
    this says the tool and the author disagree about whether work is DONE — and the second is a
    defect in the record, not a decision for the next batch.
    """
    return survey_candidates(root, disease)[1]


def state_mentions(root: Path, identity: str) -> bool:
    """Is this identifier named anywhere in the state manifest or its cold history?

    The same fold `survey_candidates` applies, so "is it mentioned" and "does the mention close
    it" can never disagree. Used to decide whether a `DECLARED_MENTION_CLOSURES` entry is still
    about anything: in a fixture root that names nobody, no entry is stale — it is simply absent.
    """
    key = candidate_key(identity)
    return any(key in candidate_key(path.read_text(encoding="utf-8"))
               for path in (root / MANIFEST_REL, root / HISTORY_REL) if path.is_file())


def survey_candidates(root: Path, disease: str) -> tuple[list[str], list[str], list[str]]:
    """(pending, unreadable-disposition, mention-only-closure) over every candidate, in one pass.

    Discovery, classification and disposition are three steps: a file is a candidate by its
    stem, its identity comes from its declared ID or its name, and its state comes from its own
    last `## BATCH DISPOSITION` heading or header `Status` before any scope mention.

    Discovery, classification and disposition are three steps: a file is a candidate by its
    stem, its identity comes from its declared ID or its name, and its state comes from its own
    last `## BATCH DISPOSITION` heading or header `Status` before any scope mention.

    `staging/` is gitignored, so it exists in one checkout and not in the worktrees — the same
    condition the surface census handles by skipping rather than failing. An absent directory
    contributes nothing here and is not an error: a backlog that cannot be seen from this
    checkout is not a backlog of zero, and the caller is told which directories were readable.
    """
    # Batch scopes are history: they live in the manifest's cold half, and a reader of the hot
    # half alone would report every propagated candidate as pending. Each file is folded on
    # its own, so no identifier is assembled across the boundary between them.
    consumed_blobs = [
        candidate_key(path.read_text(encoding="utf-8"))
        for path in (root / MANIFEST_REL, root / HISTORY_REL) if path.is_file()
    ]

    pending: dict[str, str] = {}
    closed: set[str] = set()
    unreadable: list[str] = []
    mention_only: list[str] = []
    for directory in candidate_directories(root, disease):
        if not directory.is_dir():
            continue
        for path in sorted(directory.glob("*.md")):
            if not CANDIDATE_STEM.match(path.stem):          # discovery
                continue
            identity = candidate_identity(path)              # classification
            key = candidate_key(identity)
            try:
                text = path.read_text(encoding="utf-8")
            except OSError:
                text = ""
            state = candidate_disposition(text)              # disposition, own record first
            if state == "unreadable":
                # Fail closed AND say so: the candidate stays in the backlog, and the author is
                # told by name that its close did not count.
                unreadable.append(identity)
                state = "pending"
            if state is None:
                # 🔴 The mention rule, and the asymmetry it hides. A candidate with NO lifecycle
                # record of its own is closed by being named anywhere in the manifest or its
                # history — which is the only path by which a sentence somebody else wrote decides
                # a candidate's state. Every such close is reported by name, and a declaration of
                # `queued` says the mention is prose, so the candidate stays pending.
                if any(key in blob for blob in consumed_blobs):
                    mention_only.append(identity)
                    verdict = DECLARED_MENTION_CLOSURES.get(identity, ("closed", ""))[0]
                    state = "pending" if verdict == "queued" else "closed"
                else:
                    state = "pending"
            if state == "closed":
                closed.add(key)
                pending.pop(key, None)
            elif key not in closed:
                pending.setdefault(key, identity)
    return sorted(pending.values()), sorted(unreadable), sorted(mention_only)


def candidate_backlog_trigger(live: dict[str, Any]) -> list[str]:
    """The backlog past its trigger. Like `scale_triggers`, this never reports a violation.

    🔴 A trigger and deliberately **not** a ratchet. A ratchet says the population may only
    fall, which would make accumulating candidates between batches an offence — and it is not,
    it is the normal state of a system that reads faster than it propagates. What must not
    happen is that it accumulates *silently*. So: above the trigger, the next batch either
    propagates or says why not.
    """
    pending = live.get("candidate_backlog") or []
    if len(pending) < CANDIDATE_BACKLOG_TRIGGER:
        return []
    return [
        f"CANDIDATE_BACKLOG: {len(pending)} commit candidate(s) on disk that neither their own "
        f"disposition record nor a batch scope closes, at or past the trigger of "
        f"{CANDIDATE_BACKLOG_TRIGGER}: "
        f"{', '.join(pending)}. The next BATCH_COMMIT propagates them or records why not."
    ]


def structural_identifiers(claims_text: str, papers_text: str,
                           literature_text: str) -> dict[str, list[str]]:
    """The record identifiers themselves, so callers can check uniqueness as well as count."""
    return {
        "claims": HEADINGS["claims"].findall(claims_text),
        "papers": HEADINGS["papers"].findall(papers_text),
        "corpus": HEADINGS["corpus"].findall(papers_text),
        "literature": HEADINGS["literature"].findall(literature_text),
    }


def measure_registry_only(root: Path, disease: str) -> list[str]:
    """Registry records declaring a full-text review with no persisted complete receipt.

    Reuses the shared registry parser and receipt index rather than re-implementing either:
    a second implementation of "what counts as a full-text declaration" would drift from the
    first, and the drift would be invisible until the two disagreed about a real record.
    """
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import coverage_report  # noqa: PLC0415
    import fulltext_receipts as engine  # noqa: PLC0415

    papers_path = root / REGISTRIES["papers"].format(disease=disease)
    entries = coverage_report.parse_entries(papers_path.read_text(encoding="utf-8"))
    index = engine.receipt_depth_index(engine.default_ledger_path(root, disease))
    owners = coverage_report.receipt_owners(entries, index)
    return sorted(
        entry["_id"]
        for entry in entries
        if coverage_report.classify_depth(entry) == "full_text"
        and (
            owners.get(entry["_id"]) is None
            or owners[entry["_id"]]["evidence_depth"] != "complete_fulltext_read"
        )
    )


def measure_unread_premises(root: Path, disease: str) -> list[str]:
    """PMIDs the reasoning layer leans on with no receipt, declaration or queue entry."""
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import fulltext_receipts as engine  # noqa: PLC0415
    import session_self_eval  # noqa: PLC0415

    ledger = engine.default_ledger_path(root, disease)
    receipts = session_self_eval.load_receipts(ledger)
    return sorted(session_self_eval.unread_premises(root, disease, receipts))


def unread_premise_wording(root: Path, disease: str) -> tuple[dict[str, list[str]], str]:
    """(identifier -> citing files, the clearing note) for the message only; ({}, "") on failure.

    `measure_unread_premises` keeps the identifiers (that is the ratchet's state and must stay
    a sorted list). The files were thrown away, so a violation named PMIDs and the reader
    searched for where they were cited. This is called only when a violation is being worded,
    never for a measurement, and a failure here must not turn a violation into a traceback.
    """
    try:
        if str(HERE) not in sys.path:
            sys.path.insert(0, str(HERE))
        import fulltext_receipts as engine  # noqa: PLC0415
        import session_self_eval  # noqa: PLC0415

        receipts = session_self_eval.load_receipts(engine.default_ledger_path(root, disease))
        return (session_self_eval.unread_premises(root, disease, receipts),
                session_self_eval.RECEIPT_CLEARS_NOTE)
    except Exception:  # noqa: BLE001 - wording aid only
        return {}, ""


def measure_panel_relation_legacy(root: Path, disease: str) -> list[str]:
    """Manifests with at least one locator that does not say how panel and text stand.

    🔴 This is the coverage half of `panel_text_relation`, and it lives here rather than in
    `deepdive_manifest.validate` for one reason: whether a manifest is *allowed* to omit the
    field is a fact about the corpus, not about the manifest. The validator sees one file and
    cannot know which readings predate the field. This function sees all of them, and the
    ratchet in `evaluate` does the rest — a manifest already in the anchored set is
    grandfathered, a manifest that is NOT is a `RATCHET_VIOLATION`, which is exactly "the
    validator refuses new work without it" expressed where the information actually is.

    Membership is per manifest and triggered by a single bare entry, deliberately. A reading
    that classified nineteen locators and left one unclassified has an unclassified locator,
    and the honest way to leave the set is to finish, not to average.
    """
    directory = root / "disease-models" / disease / "research" / "deepdive_manifests"
    if not directory.is_dir():
        return []
    legacy: list[str] = []
    for path in sorted(directory.glob("PMID*.json")):
        try:
            manifest = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            legacy.append(path.stem)  # unreadable is not clean; it is unknown
            continue
        locators = manifest.get("verbatim_locators")
        entries = locators.get("entries") if isinstance(locators, dict) else None
        if not isinstance(entries, list) or not entries:
            continue  # a waived or empty locator block owes nothing; the waiver is checked elsewhere
        if any(not isinstance(entry, dict) or entry.get("panel_text_relation") is None
               for entry in entries):
            legacy.append(path.stem)
    return legacy


def measure_all(root: Path, disease: str) -> dict[str, Any]:
    return {
        "structural": measure_structural(root, disease),
        "registry_only_fulltext": measure_registry_only(root, disease),
        "unread_premises": measure_unread_premises(root, disease),
        "panel_relation_legacy": measure_panel_relation_legacy(root, disease),
        # Measured like `registry_bytes` and, like it, deliberately NOT anchored: a backlog
        # is supposed to move in both directions, so anchoring it would manufacture a
        # violation on every batch and train sessions to ignore this module.
        "candidate_backlog": measure_candidate_backlog(root, disease),
        # Not a population and not anchored: a defect in the RECORD. A disposition block whose
        # status the parser cannot read means the author's close did not count and nothing said
        # so, which is how two PROPAGATED candidates were counted as open for a day.
        "unreadable_dispositions": measure_unreadable_dispositions(root, disease),
        # Also a defect in the RECORD and not a population: a candidate whose only close is a
        # sentence in somebody else's batch scope. See DECLARED_MENTION_CLOSURES.
        "mention_only_closures": measure_mention_only_closures(root, disease),
        # Measured on every call like everything else here, and deliberately *not* an
        # anchored value: sizes are expected to move constantly, so anchoring them would
        # produce a violation on every batch. Only the acknowledgement is anchored.
        "registry_bytes": measure_registry_bytes(root, disease),
        # The scale trigger's own measurement, and like the sizes above it is NOT anchored:
        # it moves with every batch and with the host. Only a deferral is anchored.
        "surface_cost": measure_surface_cost(root, disease),
    }


# --------------------------------------------------------------------------- ledger

def canonical_line(event: dict[str, Any]) -> str:
    return json.dumps(event, ensure_ascii=False, sort_keys=True)


def event_digest(event: dict[str, Any]) -> str:
    """SHA-256 over the whole persisted record, chain field included.

    Including the chain field is what makes the chain a chain: tampering with one link
    invalidates every link after it, not only the record that was edited.
    """
    return hashlib.sha256(canonical_line(event).encode("utf-8")).hexdigest()


def load_ledger(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    events = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError as error:
            raise ValueError(f"{path}:{number} is not valid JSON: {error.msg}") from error
    return events


def verify_chain(events: list[dict[str, Any]]) -> list[str]:
    errors = []
    previous = None
    for position, event in enumerate(events, 1):
        if event.get(CHAIN_FIELD) != previous:
            errors.append(
                f"event {position} ({event.get('event_id', '?')}) breaks the chain: "
                f"declares {event.get(CHAIN_FIELD)!r}, expected {previous!r}")
        previous = event_digest(event)
    return errors


def ledger_head(events: list[dict[str, Any]]) -> str | None:
    return event_digest(events[-1]) if events else None


def tail_state(events: list[dict[str, Any]]) -> dict[str, Any] | None:
    """The last recorded value of every anchor, which is what `check` compares against."""
    if not events:
        return None
    state: dict[str, Any] = {}
    for event in events:
        for key, value in (event.get("anchors") or {}).items():
            state[key] = value
    return state


def append_event(root: Path, disease: str, kind: str, anchors: dict[str, Any],
                 note: str, batch: str | None = None) -> dict[str, Any]:
    path = root / LEDGER_REL
    events = load_ledger(path)
    chain_errors = verify_chain(events)
    if chain_errors:
        raise ValueError("refusing to append to a broken chain: " + "; ".join(chain_errors))
    event = {
        "event_id": f"GA-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}-{kind}",
        "recorded_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "kind": kind,
        "disease": disease,
        "batch": batch,
        "anchors": anchors,
        "note": note,
        CHAIN_FIELD: ledger_head(events),
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(canonical_line(event) + "\n")
    return event


# --------------------------------------------------------------------------- manifest

def reanchor_manifest(root: Path, disease: str) -> list[str]:
    """Rewrite every manifest field this module owns. Never called with a human-typed value."""
    path = root / MANIFEST_REL
    text = path.read_text(encoding="utf-8")
    events = load_ledger(root / LEDGER_REL)
    state = tail_state(events) or {}
    changed = []

    if len(ANCHOR_EVENTS.findall(text)) != 1 or len(ANCHOR_HEAD.findall(text)) != 1:
        raise ValueError(
            "state manifest must declare exactly one growth_anchor_events and one "
            "growth_anchor_head field")
    text = ANCHOR_EVENTS.sub(lambda m: f"{m.group(1)}{len(events)}", text, count=1)
    text = ANCHOR_HEAD.sub(lambda m: f"{m.group(1)}{ledger_head(events) or 'null'}", text,
                           count=1)
    changed.append(f"growth_anchor_events={len(events)}")

    registry_only = state.get("registry_only_fulltext")
    if registry_only is not None and RATCHET_BASELINE.search(text):
        text = RATCHET_BASELINE.sub(lambda m: f"{m.group(1)}{len(registry_only)}", text,
                                    count=1)
        serialised = json.dumps(sorted(registry_only), ensure_ascii=False)
        text = RATCHET_IDS.sub(lambda m: f"{m.group(1)}{serialised}", text, count=1)
        changed.append(f"registry_only_fulltext_declarations_baseline={len(registry_only)}")

    unread = state.get("unread_premises")
    if unread is not None and UNREAD_BASELINE.search(text):
        text = UNREAD_BASELINE.sub(lambda m: f"{m.group(1)}{len(unread)}", text, count=1)
        if UNREAD_MEASURED.search(text):
            today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            text = UNREAD_MEASURED.sub(lambda m: f"{m.group(1)}{today}", text, count=1)
        changed.append(f"unread_premise_baseline={len(unread)}")

    panel_legacy = state.get("panel_relation_legacy")
    if panel_legacy is not None and PANEL_LEGACY_BASELINE.search(text):
        text = PANEL_LEGACY_BASELINE.sub(lambda m: f"{m.group(1)}{len(panel_legacy)}", text,
                                         count=1)
        serialised = json.dumps(sorted(panel_legacy), ensure_ascii=False)
        text = PANEL_LEGACY_IDS.sub(lambda m: f"{m.group(1)}{serialised}", text, count=1)
        changed.append(f"panel_relation_legacy_baseline={len(panel_legacy)}")

    path.write_text(text, encoding="utf-8")
    return changed


# --------------------------------------------------------------------------- policies

def evaluate(root: Path, disease: str) -> tuple[list[str], list[str], dict[str, Any]]:
    """Return (violations, improvements, live measurement)."""
    live = measure_all(root, disease)
    events = load_ledger(root / LEDGER_REL)
    chain_errors = verify_chain(events)
    if chain_errors:
        return ([f"LEDGER_CHAIN_BROKEN: {error}" for error in chain_errors], [], live)

    # The chain alone cannot catch tampering with the *last* event, because no successor
    # commits to its digest — and at bootstrap the last event is the only event. Rewriting
    # history to agree with a false live measurement would otherwise pass `check` silently.
    # The manifest tail anchor closes it, so `check` must consult it rather than leaving that
    # to a separate command nobody runs in the same breath. Found by mutation-testing this
    # module: the tamper test passed against the first implementation.
    anchor_errors = tail_anchor_errors(root, events)
    if anchor_errors:
        return ([f"LEDGER_TAIL_ANCHOR: {error}" for error in anchor_errors], [], live)

    state = tail_state(events)
    if state is None:
        return (["NO_ANCHOR: growth anchors have never been recorded; run `record --bootstrap`"],
                [], live)

    violations: list[str] = []
    improvements: list[str] = []

    anchored = state.get("structural") or {}
    for key in STRUCTURAL_KEYS:
        live_value = live["structural"][key]
        anchored_value = anchored.get(key)
        if anchored_value is None:
            violations.append(f"STRUCTURAL_UNANCHORED: {key} has never been recorded")
        elif live_value != anchored_value:
            direction = "grew" if live_value > anchored_value else "shrank"
            violations.append(
                f"STRUCTURAL_DRIFT: {key} {direction} {anchored_value} -> {live_value} with no "
                f"declared delta. A batch must record what it changed: "
                f"`growth_anchors.py record --batch <ID> --{key} "
                f"{live_value - anchored_value:+d}`")

    for key, label in RATCHET_KEYS:
        live_set = set(live[key])
        # 🔴 Introducing a ratchet is not the same event as breaching one, and until this
        # existed the tool could not tell them apart: `state.get(key) or []` read a key that
        # had NEVER been anchored as a baseline of zero, so a new ratchet's whole legacy
        # backlog arrived as a violation — and there was no way out. `tighten` refuses on a
        # violation, `record` refuses when a ratchet grew, `--bootstrap` refuses once any
        # anchor exists. A ratchet that cannot be introduced is a ratchet nobody adds.
        #
        # This is not a loophole, and the reason is structural rather than promised: the
        # ledger is hash-chained and append-only, so a key that has EVER been anchored is in
        # force forever — it cannot be removed from history to reset a baseline, only appended
        # over, and an append that dropped it would be a visible event. So the question
        # "has this key ever been anchored?" is asked of the whole ledger, not of the tail.
        ever_anchored = any(key in event.get("anchors", {}) for event in events)
        anchored_set = set(state.get(key) or [])
        new = live_set - anchored_set
        if not ever_anchored:
            improvements.append(
                f"RATCHET_INTRODUCED: {label} measured for the first time at {len(live_set)}; "
                f"run `growth_anchors.py tighten` to set the baseline")
            continue
        if new:
            named = ", ".join(sorted(new))
            note = ""
            if key == "unread_premises":
                files, clears = unread_premise_wording(root, disease)
                named = ", ".join(
                    f"{pmid} (cited in {', '.join(files[pmid])})" if files.get(pmid) else pmid
                    for pmid in sorted(new))
                note = f" {clears}" if clears else ""
            violations.append(
                f"RATCHET_VIOLATION: {len(new)} new {label} ({named}). "
                f"This ratchet may only fall.{note}")
        elif live_set < anchored_set:
            improvements.append(
                f"RATCHET_IMPROVED: {label} fell {len(anchored_set)} -> {len(live_set)}; "
                f"run `growth_anchors.py tighten` to re-anchor")

    return violations, improvements, live


# --------------------------------------------------------------------------- commands

def cmd_measure(root: Path, disease: str, _args) -> int:
    live = measure_all(root, disease)
    print(json.dumps(live, indent=2, ensure_ascii=False, sort_keys=True))
    return 0


def cmd_check(root: Path, disease: str, _args) -> int:
    violations, improvements, live = evaluate(root, disease)
    counts = live["structural"]
    print(f"structural: " + " · ".join(f"{k}={counts[k]}" for k in STRUCTURAL_KEYS)
          + f" | registry_only={len(live['registry_only_fulltext'])}"
          + f" | unread_premises={len(live['unread_premises'])}")
    for item in improvements:
        print(f"  [IMPROVED] {item}")
    for item in violations:
        print(f"  [BLOCK] {item}")
    # Reported here, enforced in `record`. A scale trigger is not a disagreement between the
    # anchors and the model — nothing is wrong — so failing `check` on it would block a suite
    # over an architectural question and teach everyone to pass `--no-scale`. It bites where
    # the cost is real: the next batch that tries to anchor further growth.
    triggers = scale_triggers(live, tail_state(load_ledger(root / LEDGER_REL)) or {})
    for item in triggers:
        print(f"  [SCALE] {item}")
    # Printed whether or not anything fired: a threshold whose measured value is invisible is
    # a number nobody can judge, and "it did not fire" must be readable as a measurement
    # rather than taken on trust.
    print(render_surface_cost(live.get("surface_cost") or {}))
    # Same contract, different question: `SCALE` asks whether the model has outgrown its
    # storage, `BACKLOG` asks whether reading has outrun propagation. Both report something
    # DUE rather than something wrong, so neither fails `check`.
    backlog = candidate_backlog_trigger(live)
    for item in backlog:
        print(f"  [BACKLOG] {item}")
    # 🔴 NOT a trigger and NOT a backlog: this one FAILS. A disposition block the parser cannot
    # read means the tool and the author disagree about whether the work is DONE, and the author
    # is the only one who can fix it — so it must be loud at write time, not discovered by the
    # reader of a wrong headline a day later. Reporting it as a decision that is "due" would put
    # it in the same bucket as an ordinary backlog and it would be read as ordinary.
    unreadable = live.get("unreadable_dispositions") or []
    undeclared = [item for item in unreadable if item not in KNOWN_UNREADABLE_DISPOSITIONS]
    for item in unreadable:
        known = " (declared, pre-existing)" if item not in undeclared else ""
        print(f"  [CHECK_ERROR] UNREADABLE_DISPOSITION{known}: {item} carries a "
              "`## BATCH DISPOSITION` block whose Status/Verdict this tool cannot read, so its "
              "close does not count and it is still in the backlog. Write it as "
              "`**Verdict:** PROPAGATED` — the value in CAPS, nothing between the field name and "
              "its value: a close nothing can parse is not a close.")
    # 🔴 Also FAILS, and for the same reason one field over: a candidate closed by a MENTION in
    # somebody else's batch scope, with no disposition block of its own. The backlog is a TRIGGER,
    # so a candidate wrongly closed is a silent wrong number in the thing that fires the next
    # BATCH_COMMIT — and it damages the candidate's author, who would never see it. Declared
    # entries are named, never absorbed (DECLARED_MENTION_CLOSURES).
    mention_only = live.get("mention_only_closures") or []
    unnamed = [item for item in mention_only if item not in DECLARED_MENTION_CLOSURES]
    for item in mention_only:
        verdict, why = DECLARED_MENTION_CLOSURES.get(item, ("", ""))
        print(f"  [CHECK_ERROR] SCOPE_CLOSED_NO_DISPOSITION: {item} is closed only by being NAMED "
              f"in the state manifest or its history; it carries no `## BATCH DISPOSITION` block, "
              f"so nothing its own author wrote says it was propagated. A mention is not an "
              f"attestation: the sentence around the id is not read, so 'queued and deliberately "
              f"not propagated here' closes a candidate exactly as 'PROPAGATED' does."
              + (f" DECLARED {verdict}: {why}." if verdict
                 else " Write the Phase 7 disposition block on the candidate, or de-name the id in"
                      " the scope and give its disposition in the batch report — a batch report,"
                      " `capability_scout_log.md` and the candidate's own text close nothing."))
    # A declaration that no longer applies is declared debt nobody owes: once the candidate
    # carries its own disposition block, the entry is dead and should go, or the list becomes the
    # permanent silence this module refuses elsewhere.
    for item in sorted(set(DECLARED_MENTION_CLOSURES) - set(mention_only)):
        if state_mentions(root, item):
            print(f"  [STALE] DECLARED_MENTION_CLOSURE: {item} is still named in the state but "
                  f"now carries its own lifecycle record; remove its entry from "
                  f"DECLARED_MENTION_CLOSURES.")
    if unnamed:
        print(f"VERDICT: CHECK_ERROR — {len(unnamed)} candidate(s) closed by a scope mention with "
              "no disposition of their own and no declaration; the backlog above is wrong by up "
              "to that many, in the direction that stops a BATCH_COMMIT from firing")
        return 1
    if undeclared:
        print(f"VERDICT: CHECK_ERROR — {len(undeclared)} disposition block(s) this tool cannot "
              "read and nobody declared; the backlog above is fail-closed and cannot be trusted "
              "to be minimal")
        return 1
    if violations:
        print("VERDICT: BLOCK — growth anchors disagree with the live model")
        return 1
    if triggers or backlog:
        print("VERDICT: PASS — anchors match; a decision is due (see above)")
        return 0
    print("VERDICT: PASS — every growth anchor matches what the tool measured")
    return 0


def cmd_record(root: Path, disease: str, args) -> int:
    live = measure_all(root, disease)
    events = load_ledger(root / LEDGER_REL)
    state = tail_state(events)

    if args.bootstrap:
        if state is not None:
            print("REFUSED: anchors already exist; --bootstrap is for the first record only")
            return 2
        # `registry_bytes` is measured, not anchored: it moves on every batch, so anchoring
        # it would manufacture a violation each time and train sessions to ignore the module.
        event = append_event(root, disease, "bootstrap",
                             {k: v for k, v in live.items() if k != "registry_bytes"},
                             args.note or "initial anchor of the live measurement", args.batch)
        changed = reanchor_manifest(root, disease)
        print(f"RECORDED: {event['event_id']}")
        print("ANCHORED: " + ", ".join(changed))
        return 0

    if state is None:
        print("REFUSED: no anchor exists yet; run with --bootstrap first")
        return 2

    anchored = state.get("structural") or {}
    declared = {key: getattr(args, key) for key in STRUCTURAL_KEYS}
    if all(value is None for value in declared.values()):
        print("REFUSED: declare the structural delta this batch made, e.g. --claims +4. "
              "A recorder that accepts silence is a recorder that anchors anything.")
        return 2

    mismatches = []
    for key in STRUCTURAL_KEYS:
        want = declared[key] or 0
        observed = live["structural"][key] - anchored.get(key, 0)
        if want != observed:
            mismatches.append(f"{key}: declared {want:+d}, registries show {observed:+d}")
    if mismatches:
        print("REFUSED: the declared delta does not match the registries.")
        for item in mismatches:
            print(f"  {item}")
        print("Fix the declaration or the registries — this recorder will not anchor a "
              "number nobody earned.")
        return 1

    if not args.batch:
        print("REFUSED: --batch is required; an anchor with no batch cannot be audited")
        return 2

    anchors = {"structural": live["structural"]}
    # Ratchets ride along so history stays complete, but only when they did not worsen;
    # a worsening ratchet is a violation and must not be laundered through a counts record.
    for key, _label in RATCHET_KEYS:
        if set(live[key]) - set(state.get(key) or []):
            print(f"REFUSED: {key} grew. Resolve the ratchet violation before recording "
                  f"structural growth — see `growth_anchors.py check`.")
            return 1
        anchors[key] = live[key]

    # Where the trigger bites. A batch may keep growing a registry that has passed the
    # trigger, but not while pretending nobody noticed: the deferral has to be on the record
    # and still current. Acknowledging costs one command and one sentence of reasoning —
    # cheaper than sharding, dearer than silence, which is the ordering this module wants.
    pending = scale_triggers(live, state)
    if pending:
        for item in pending:
            print(f"  [SCALE] {item}")
        print("REFUSED: this batch grows a surface whose scale decision is outstanding — the "
              "measured cost above is past its budget. Record the decision with "
              "`acknowledge-scale`, or change the storage, then record again.")
        return 1

    note = args.note or "structural growth declared by " + args.batch
    event = append_event(root, disease, "batch", anchors, note, args.batch)
    changed = reanchor_manifest(root, disease)
    print(f"RECORDED: {event['event_id']}")
    print("ANCHORED: " + ", ".join(changed))
    return 0


def cmd_acknowledge_scale(root: Path, disease: str, args) -> int:
    """Record that the storage decision was taken, and bind it to the cost it was taken at.

    There is deliberately no way to acknowledge a surface that has not crossed a budget:
    a pre-emptive acknowledgement would be a permanent silence bought before the question was
    asked, which is the failure mode `SCALE_ACK_MARGIN` exists to close from the other side.
    """
    live = measure_all(root, disease)
    events = load_ledger(root / LEDGER_REL)
    state = tail_state(events) or {}
    pending = scale_triggers(live, state)
    if not pending:
        print("NOTHING TO ACKNOWLEDGE: no surface is past a cost budget, or every deferral "
              "on record is still current")
        return 0
    if not args.note:
        print("REFUSED: --note is required. The value of this record is the reasoning, not "
              "the timestamp; an acknowledgement without one is a silence with a date on it.")
        return 2

    costs = live["surface_cost"]
    previous = state.get("scale_cost_ack") or {}
    over: dict[str, dict[str, float]] = {}
    for name, row in costs.items():
        if not isinstance(row, dict) or row.get("absent"):
            continue
        breached = {axis: float(row[axis]) for axis, (budget, _why) in SCALE_COST_BUDGETS.items()
                    if float(row.get(axis) or 0.0) > budget}
        if breached:
            over[name] = {**(previous.get(name) or {}), **breached}
    renewals = {name: int((state.get("scale_ack_renewals") or {}).get(name, 0)) + 1
                for name in over}
    capped = sorted(name for name, count in renewals.items()
                    if count > SCALE_ACK_AGENT_RENEWALS)
    if capped and not getattr(args, "operator_decision", ""):
        print(f"REFUSED: {', '.join(capped)} would be deferred for the "
              f"{renewals[capped[0]]}th time. From the "
              f"{SCALE_ACK_AGENT_RENEWALS + 1}th, a deferral is the operator's call, not an "
              f"agent's: pass --operator-decision '<the instruction you are acting on>'. "
              f"Nothing is blocked by this refusal except silencing the report again; "
              f"`check` keeps printing the measured value beside its budget.")
        return 2
    anchors = {"scale_cost_ack": {**previous, **over},
               "scale_ack_renewals": {**(state.get("scale_ack_renewals") or {}), **renewals}}
    if state.get("structural"):
        anchors["structural"] = state["structural"]
    for key in ("registry_only_fulltext", "unread_premises"):
        if state.get(key) is not None:
            anchors[key] = state[key]
    note = args.note
    if getattr(args, "operator_decision", ""):
        note = f"{note} [operator decision: {args.operator_decision}]"
    event = append_event(root, disease, "scale_ack", anchors, note, args.batch)
    changed = reanchor_manifest(root, disease)
    for name, axes in sorted(over.items()):
        for axis, measured in sorted(axes.items()):
            print(f"  [ACKNOWLEDGED] {name} {axis} at {measured:.3f} s (deferral "
                  f"{renewals[name]} for this surface); this record expires once it reaches "
                  f"{measured * (1 + SCALE_ACK_MARGIN):.3f} s")
    print(f"RECORDED: {event['event_id']}")
    print("ANCHORED: " + ", ".join(changed))
    return 0


def cmd_tighten(root: Path, disease: str, args) -> int:
    """Re-anchor a ratchet that fell. The only direction this tool moves without a declaration.

    Tightening is unconditionally safe: it makes the constraint stricter, so an attacker gains
    nothing and an honest session gains not having to remember a number. Loosening is
    impossible by construction — there is no command for it.
    """
    violations, improvements, live = evaluate(root, disease)
    blocking = [item for item in violations if item.startswith("RATCHET_VIOLATION")]
    if blocking:
        for item in blocking:
            print(f"  [BLOCK] {item}")
        print("REFUSED: a ratchet grew. Tightening cannot paper over a violation.")
        return 1
    if not improvements:
        print(f"NOTHING TO TIGHTEN: all {len(RATCHET_KEYS)} ratchets already match the live "
              "measurement")
        return 0
    events = load_ledger(root / LEDGER_REL)
    state = tail_state(events) or {}
    anchors = {key: live[key] for key, _label in RATCHET_KEYS}
    if state.get("structural"):
        anchors["structural"] = state["structural"]
    event = append_event(root, disease, "tighten", anchors,
                         args.note or "; ".join(improvements), args.batch)
    changed = reanchor_manifest(root, disease)
    for item in improvements:
        print(f"  [IMPROVED] {item}")
    print(f"RECORDED: {event['event_id']}")
    print("ANCHORED: " + ", ".join(changed))
    return 0


def tail_anchor_errors(root: Path, events: list[dict[str, Any]]) -> list[str]:
    """Compare the manifest's declared tail against the ledger's real one.

    A hash chain detects a rewritten *historical* event because every successor commits to it.
    It cannot detect a rewritten *last* event, and at bootstrap the last event is the only
    one. This is the check that closes that gap, and it belongs to both `check` and `verify`.
    """
    manifest_text = (root / MANIFEST_REL).read_text(encoding="utf-8")
    declared_events = ANCHOR_EVENTS.search(manifest_text)
    declared_head = ANCHOR_HEAD.search(manifest_text)
    errors: list[str] = []
    if not declared_events or not declared_head:
        return ["state manifest declares no growth_anchor_events/growth_anchor_head"]
    if declared_events.group(2) != str(len(events)):
        errors.append(
            f"manifest says {declared_events.group(2)} events, ledger holds {len(events)}")
    expected_head = ledger_head(events) or "null"
    if declared_head.group(2) != expected_head:
        errors.append(f"manifest head {declared_head.group(2)} != ledger head {expected_head}")
    return errors


def cmd_verify(root: Path, disease: str, _args) -> int:
    events = load_ledger(root / LEDGER_REL)
    errors = verify_chain(events) + [
        f"tail anchor: {item}" for item in tail_anchor_errors(root, events)]
    if errors:
        for error in errors:
            print(f"  [BLOCK] {error}")
        print("VERDICT: BLOCK")
        return 1
    print(f"OK: {len(events)} chained growth-anchor event(s), tail anchored in "
          f"{MANIFEST_REL}")
    return 0


def cmd_anchor(root: Path, disease: str, _args) -> int:
    changed = reanchor_manifest(root, disease)
    print("ANCHORED: " + ", ".join(changed))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", default=str(REPO_ROOT))
    parser.add_argument("--disease", default="wwox")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("measure", help="print the live measurement, write nothing")
    sub.add_parser("check", help="compare live against the anchors")
    sub.add_parser("verify", help="chain-verify the ledger and its manifest tail anchor")
    sub.add_parser("anchor", help="re-anchor the manifest to the ledger tail")

    record = sub.add_parser("record", help="anchor declared structural growth")
    record.add_argument("--batch", help="BATCH_COMMIT identifier")
    record.add_argument("--note")
    record.add_argument("--bootstrap", action="store_true",
                        help="first anchor only; adopts the live measurement")
    for key in STRUCTURAL_KEYS:
        record.add_argument(f"--{key}", type=int, default=None,
                            help=f"declared change in {key}, e.g. +4")

    tighten = sub.add_parser("tighten", help="re-anchor a ratchet that fell")
    tighten.add_argument("--batch")
    tighten.add_argument("--note")

    ack = sub.add_parser("acknowledge-scale",
                         help="record the sharding decision for a registry past the trigger")
    ack.add_argument("--batch")
    ack.add_argument("--note", help="the decision and its reasoning; required")
    ack.add_argument("--operator-decision", default="",
                     help=("required from the third deferral of the same surface: the operator "
                           "instruction this deferral acts on, recorded with the note"))
    return parser


COMMANDS = {
    "measure": cmd_measure,
    "check": cmd_check,
    "record": cmd_record,
    "tighten": cmd_tighten,
    "verify": cmd_verify,
    "anchor": cmd_anchor,
    "acknowledge-scale": cmd_acknowledge_scale,
}


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = Path(args.root).resolve()
    try:
        return COMMANDS[args.command](root, args.disease, args)
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
