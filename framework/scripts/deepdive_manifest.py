#!/usr/bin/env python3
"""Deep-dive work manifest — turning omissions into artifacts.

The problem this exists for:

A gate can only see what was written. `session_self_eval.py` verifies that declared
outputs resolve and that a completely-read paper lands somewhere — but it is blind to the
steps that were simply never taken. On 2026-07-26 the research group was never assessed,
field density never measured, multi-hop never attempted and the corpus never cross-queried.
Every check in the repository passed. The session graded itself green. Those omissions
surfaced only because the operator asked.

**An obligation that produces no artifact cannot be enforced.** So each obligation is given
a required slot here. A step is done and carries evidence, or it is explicitly waived with a
reason someone can disagree with. What is impossible is silence.

The second half of the design lives in `fulltext_receipts.py`: a `complete_fulltext_read`
receipt is refused unless a valid manifest exists. The strongest claim the system can make
about a paper becomes unavailable until the work behind it exists. That is the difference
between reducing the gap and closing it.

Residual limit, stated rather than hidden: a manifest can be filled with hollow but
well-formed content. This design does not make that impossible — it makes it *reviewable*
instead of invisible, and it makes the honest path cheaper than the dishonest one. Numeric
evidence and resolved identifiers are harder to fabricate than an unchecked checkbox.
"""
from __future__ import annotations

import datetime

import argparse
import hashlib
import html
import json
import os
import re
import sys
import unicodedata
import zipfile
from pathlib import Path
from typing import Any
from html.parser import HTMLParser
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parent))

import corpus_firewall as firewall  # noqa: E402
import manifest_queue_id_crosscheck as queue_ids  # noqa: E402
import text_surface_intrusion_check as intrusion_check  # noqa: E402
import locator_identifier_provenance as provenance  # noqa: E402
from screen_verdict import ScreenVerdict  # noqa: E402
import dependency_integrity as dependency_screen  # noqa: E402

MANIFEST_DIR = "disease-models/{disease}/research/deepdive_manifests"

# A waiver must be an argument, not a shrug. Short strings like "n/a" or "not relevant"
# are how a checklist dies.
MIN_WAIVER_CHARS = 40
MIN_REASON_CHARS = 20

SECTIONS = ("group_assessment", "field_density", "multihop", "corpus_crossquery",
            "retraction_check", "verbatim_locators")

# A quote shorter than this is not a locator, it is a gesture at one. The threshold is
# deliberately low: the cost of recording a real sentence during a reading is seconds,
# and the cost of recovering it afterwards is re-opening the PDF.
MIN_SNIPPET_CHARS = 30
CURRENT_SCHEMA_VERSION = 2
# 🔴 The refusal lives here, in the gate, not only in a regression test. Reviewed 2026-08-05:
# a locator whose anchor named `files/corpus/*.jsonl` passed `validate()` with zero errors,
# because the only check was a test nobody is obliged to run before writing.
# Reviewed 2026-08-06: by-name recognition survives no rename, and a copy out of
# `files/corpus/` is the obvious move for anyone the name check has just refused. The shared
# definition also asks what the file IS — see `corpus_firewall.looks_like_corpus`.
CORPUS_ARTEFACT = firewall.CORPUS_ARTEFACT
# Which surface a quote was taken from. Declared per locator, because "which artefact was
# named" and "which surface was actually used" are different facts, and only the first was
# ever checked: an agent could read the abstract, write a plausible dossier, declare the XML,
# and pass. `body`/`table`/`supplement` are text and are machine-checkable against the
# artefact; `figure` is pixels and can only be attested; `abstract` is honest but weak.
LOCATOR_SURFACES = {"body", "figure", "table", "supplement", "abstract", "rendered_text"}
TEXT_SURFACES = {"body", "table", "supplement"}
# 🔴 `rendered_text` — added 2026-09-14 (`HARNESS-P-20260914` P10) on a manifest's own note.
# When a paper's PDF text layer is refused (rule 5d) and no structured surface exists, every
# text proposition is quoted from a RENDERED PAGE crop (rule 5e). Until this value existed the
# only admitted label for such a locator was `figure`, which says the quote came from a panel —
# false — and it made the manifest's coupled relations impossible: a panel that qualifies or
# contradicts what the authors wrote must point at a text-surface locator, and there was none
# to point at. `PMID16061658.json` records the relation it could not write in prose for exactly
# this reason. **When no admitted value is true, the defect is the enum** (see
# PANEL_TEXT_RELATIONS below).
#
# The value carries two properties that must never be merged, which is why it is NOT added to
# `TEXT_SURFACES`:
#   - it IS the authors' running text, so it is a legal target for a coupled relation
#     (`POINTER_TARGET_SURFACES`);
#   - it was read as pixels BECAUSE the text layer was refused, so it is never matched against
#     an extracted text layer (`TEXT_SURFACES` drives that verification, and `recapture_snippets`
#     and `locator_audit` key on it too). Matching it would re-admit the surface the reading
#     rejected and report faithful quotes as missing.
#
# Migration: additive. No existing locator is relabelled — 0 of 2,070 live locators carried the
# value when it was introduced, and all 96 manifests validate identically before and after
# (measured by snapshot; see the task record). A `figure` locator that is really a page-text
# crop stays `figure` until its owner re-declares it; the harness does not re-label evidence.
RENDERED_TEXT_SURFACE = "rendered_text"
POINTER_TARGET_SURFACES = TEXT_SURFACES | {RENDERED_TEXT_SURFACE}
# Surfaces that are attested by looking rather than matched as a string.
PIXEL_ATTESTED_SURFACES = {"figure", RENDERED_TEXT_SURFACE}
TEXT_NOT_CONSULTED = "text_not_consulted"
# 🔴 How the running text and the printed panel stand to each other, per locator.
#
# `surface` above records which surface a quote came FROM. It cannot record what this field
# records: whether anyone looked at the other one. A `body` locator is not `text_only` by
# construction — it may be contradicted by a panel nobody has opened yet — so the two facts
# are independent and only the first was ever captured.
#
# The reason this is a field and not a convention: on 2026-08-04 a figure panel reversed a
# conclusion the running text did not contain, on 2026-08-06 an unmarked asterisk was the
# difference between "not significant" and "not tested", and on 2026-08-10 Figure 3B of
# PMID 42422765 turned a "dose-dependent" continuum into a threshold. In all three the text
# was accurate and incomplete, which is the failure mode a text-only pipeline cannot see.
#
# Deliberately NOT named `evidence_relation`: that key already exists in the DisMech sidecar
# layer carrying `SUPPORT | PARTIAL | REFUTE`, which answers a different question — does this
# evidence support the claim. This one answers: does the panel agree with the text.
PANEL_TEXT_RELATIONS = {
    "text_only",                    # the statement rests on the running text; no panel bears on it
    "panel_only",                   # read from the image; the text carries no equivalent
    "text_confirmed_by_panel",      # both were looked at and they agree
    "text_contradicted_by_panel",   # both were looked at and they do not — see COUPLING below
    # 🔴 The panel bears on the sentence and neither agrees nor disagrees with it. Added
    # 2026-08-10 on SIX independent instances across five papers, found by three actors who
    # had not spoken: PMID 36779245 entry 0, where the text says one versus two missense
    # variants make no difference and Figure 4A orders null/missense ABOVE missense/missense
    # with overlapping bands; PMID 32000863 entry 0, where the caption says lithium suppressed
    # seizures in Wwox−/− mice — true — and the panel shows the same suppression in +/+ and
    # +/−; the Iatan case; and the two pairs on PMID 38182577 that B DOWNGRADED from
    # contradiction after checking that the panel is not the one the sentence cites.
    #
    # Every admitted value was false on those entries, and that is what decided it: `text_only`
    # denies a panel that exists, `panel_only` denies a text relation that exists,
    # `text_confirmed_by_panel` is false, `text_contradicted_by_panel` is the word that was
    # removed after being verified wrong, and `unknown_legacy` is false for a reading made
    # today. **When no admitted value is true, the defect is the enum.** Forcing one would
    # write a known falsehood into canonical state, which outlasts any ordering of contracts.
    #
    # "Incomplete is not false" is the shortest statement of the relation.
    "panel_qualifies_text",         # the panel bears on it and does neither — see COUPLING below
    "unknown_legacy",               # captured before this field existed; owed a re-read, not a guess
    # 🔴 Added 2026-12-22 (ADV-803). A panel was read and the running text, legend and Methods
    # were not consulted for that locator, so the relation is unknown today, not historically.
    # `panel_only` denies a text relation that may exist, `unknown_legacy` says the reading
    # predates the field, and omitting the key raises the coverage ratchet. Accepted only on a
    # `figure` locator (below) and warned on every validation: it states a comparison still owed.
    TEXT_NOT_CONSULTED,
}
# 🔴 COUPLING. `text_contradicted_by_panel` and `panel_qualifies_text` are both assertions
# about ANOTHER locator, so both have to name it. Without the pointer the claim is
# unfalsifiable prose sitting in a JSON field: a reader cannot tell which sentence was
# overturned or qualified, and a command cannot check anything at all. The marker therefore
# belongs to the PANEL locator — the evidence that makes the assertion — and the pointer
# resolves to the text locator it bears on.
POINTER_RE = re.compile(r"^entries\[(\d+)\]$")
# Which pointer and needle each coupled relation carries. One table, because the alternative
# is the shape this repository keeps finding in itself: the same rule written twice and
# maintained once.
#
# `qualifies_needle` rather than the bare `needle` the field was first emitted with. That is a
# deliberate divergence from the coining manifest and it is the smaller vocabulary, not the
# larger: `contradicts`/`contradicts_needle` already fixes the grammar as
# `<pointer>`/`<pointer>_needle`, so a bare `needle` would be a SECOND naming convention
# living beside the first. Same pointer name, same needle rule, one suffix law.
COUPLED_RELATIONS = {
    "text_contradicted_by_panel": (
        "contradicts", "contradicts_needle", "contradict", "overturns"),
    "panel_qualifies_text": ("qualifies", "qualifies_needle", "qualify", "qualifies"),
}
# 🔴 THE AXIS A COUPLED RELATION COULD NOT DECLARE, AND THE INCIDENT THAT NAMES IT.
# 2026-09-09, `scientist-a` wave 3 (retrospective A9): a Fig 6 → Fig 5 bridge was built,
# written into a manifest and committed, and it joins results obtained in TWO DIFFERENT CELL
# LINES — NIH 3T3 in the transfection panel, SAOS-2 in the localisation panel. The fact was in
# a sentence the actor had itself captured as a locator two hours earlier (*"we transfected
# NIH 3T3"*). No gate could see it: a relation entry names WHICH locator it bears on and says
# nothing about the system either side was measured in, so there was nothing for a check to
# disagree with. A blind auditor caught it and the finding was withdrawn in full — see
# `PMID15070730.json` entries[29], which records the withdrawal rather than deleting it.
#
# `experimental_context` is the smallest field that makes that discordance machine-visible. It
# is OPTIONAL and it WARNS, never blocks, for two measured reasons: 0 of 1,458 live locator
# entries carry it (2026-09-11), so a block would refuse the whole corpus; and a difference
# between two declared systems is a REASON TO LOOK, not a defect — joining two systems can be
# exactly the finding, when the reading says so. What the check establishes is that the
# difference was visible; whether it is legitimate is a reading judgement and stays one.
EXPERIMENTAL_CONTEXT_FIELDS = (
    "system",       # in vitro cell line, primary culture, organoid, mouse, human, in silico…
    "cell_line",    # the named line, when the system is a line
    "genotype",     # WT, Wwox-/-, Q230P/Q230P, knockdown, transfected construct…
    "treatment",    # vector, drug, dose, vehicle
    "timepoint",    # when the readout was taken
    "comparator",   # what it is measured against
    "endpoint",     # what was measured
)
# Only these two decide a discordance WARN. The others are recorded because a reader needs them
# and a later check may use them; they are not compared, because a different timepoint or a
# different endpoint on the two sides of a qualification is ordinary and expected, while a
# different system is the A9 shape.
COMPARED_CONTEXT_FIELDS = ("system", "cell_line")


def normalise_context_value(value: Any) -> str:
    """`NIH 3T3`, `NIH-3T3` and `nih3t3` are one system; `SAOS-2` is another."""
    return re.sub(r"[\s_\-/]+", "", str(value or "")).casefold()


def experimental_context_defect(value: Any) -> str | None:
    """What an `experimental_context` declaration is missing, or None when it is usable."""
    if not isinstance(value, dict):
        return (f"must be an object naming any of {list(EXPERIMENTAL_CONTEXT_FIELDS)}, "
                f"got {type(value).__name__}")
    unknown = sorted(set(value) - set(EXPERIMENTAL_CONTEXT_FIELDS))
    if unknown:
        return f"unknown field(s) {unknown}; allowed: {list(EXPERIMENTAL_CONTEXT_FIELDS)}"
    for key, item in value.items():
        if not isinstance(item, str) or not item.strip():
            return f"{key}: must be a non-empty string, or omitted entirely"
    if not any(str(value.get(key) or "").strip() for key in COMPARED_CONTEXT_FIELDS):
        return ("names neither `system` nor `cell_line`, so nothing in it can be compared "
                "against the locator this relation points at")
    return None


def context_discordance(source: Any, target: Any) -> list[tuple[str, str, str]]:
    """(field, source value, target value) for each compared axis both sides declare differently."""
    if not isinstance(source, dict) or not isinstance(target, dict):
        return []
    found = []
    for key in COMPARED_CONTEXT_FIELDS:
        left, right = str(source.get(key) or "").strip(), str(target.get(key) or "").strip()
        if left and right and normalise_context_value(left) != normalise_context_value(right):
            found.append((key, left, right))
    return found


POINTER_FIELDS = {spec[0] for spec in COUPLED_RELATIONS.values()}
NEEDLE_FIELDS = {spec[1] for spec in COUPLED_RELATIONS.values()}
ARTIFACT_KINDS = {"article_binary", "article_text", "supplement_binary", "supplement_text",
                  "figure", "table"}
# 🔴 `supplement_binary` added 2026-09-10, and the gap it closes was a SILENT HOLE IN THE
# COVERAGE MAP rather than friction. A `.pptx` supplement could be declared only as
# `supplement_text`, whose own text verification then refuses it, so four deposited files sat
# on disk declarable by nothing:
#
#   files/fulltext/PMID38499540_BidanyMizrahi2024_supplement/41420_2024_1878_MOESM{1,2,4}_ESM.pptx
#   files/supplement/PMID33916893/s001/supplementary materials/Supplemental Figure 1.pptx
#
# `PMID38499540.md` records that the containers are "not declared at all", and the single
# most consequential sentence of that reading — the authors' own deposited note that the
# t-tests were computed over microscopy FIELDS and not per MOUSE — lives in a speaker-notes
# pane, carried in the dossier and in no machine-verified locator. Two actors escalated it on
# 2026-09-09 and neither built it.
#
# A `.pptx` is an OPC zip, so the stdlib reaches its slide XML with no new dependency: the
# CONTAINER is declared and fingerprinted as a binary, and its text is routed through the
# existing verifier. Rule 5c stays intact — nothing here reconstructs text and then calls it
# a surface. The deposited runs are read in document order, exactly as the `.docx` branch has
# always read `word/document.xml`.
# The kinds that can be a text surface DERIVED from a PDF, and therefore carry extraction
# damage into a quote. Shared by the font-encoding screen and the page-furniture screen so
# the two cannot drift apart over which surfaces they consider derived.
DERIVED_TEXT_KINDS = {"article_text", "supplement_text"}
SHA256_RE = re.compile(r"[a-f0-9]{64}")

# --- two optional slots, both ratchets in the `references` sense (2026-09-10) -----------
#
# Shape-checked when present, a `[DECLARED GAP]` when absent, never a BLOCK, and no
# historical manifest is rewritten to carry them. The markers are constants because
# `session_self_eval.py` sums these two gaps into one line each rather than printing one
# line per manifest — absent on nearly every historical manifest by construction, they would
# otherwise bury the gaps that are news.
# 🔴 A RATCHET IS NOT A DECLARED GAP. `fulltext_receipts.require_work_manifest` extends its
# errors with every `incomplete` item under `strict`, by design: "declared gaps block the
# append". The first version of these two slots emitted their absence into `incomplete`, and
# every manifest minted before 2026-09-10 — and every fixture appending a complete receipt —
# was refused (`test_legend_lint.py`, 5 ERRORs, caught by the coordinator before landing).
# So absence goes to a separate, optional `ratchets` sink, the shape `warnings` already uses:
# a caller that passes no list is byte-for-byte unaffected, `session_self_eval.py` counts it,
# nothing blocks. Presence is still shape-checked and a malformed block still blocks.
DEPENDENCY_GAP = "retraction_check.dependencies: not declared"
RECIPE_GAP = "source_artifacts: acquisition_recipe absent"

ISO_DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
# The sweep measured PMC serving a reCAPTCHA to browser-like User-Agents and nothing to NO
# User-Agent, then extending the challenge to asset paths regardless; the policy is therefore
# part of the recipe, not a detail of the client.
UA_POLICIES = {"none", "identified", "browser_like"}
HTTP_METHODS = {"GET", "POST"}
# A URL that carries an address is a URL that sends it. No email address of any person goes
# to any endpoint, so a recipe may not encode one — a `mailto=` query parameter included.
RECIPE_URL_RE = re.compile(r"^https?://[^\s@]+$")
# An elided quote is verbatim in each half and not verbatim as a whole. LEGEND reads it fine;
# a validator doing exact substring matching against a cached source rejects it.
ELISION_RE = re.compile(r"\[\s*(?:…|\.\.\.)\s*\]|\s(?:…|\.\.\.)\s")
# What kind of evidence the group can produce, read off the Methods rather than the journal.
# A descriptive series and a wet-lab mechanism are not interchangeable support for the same
# claim, and this is a separate axis from how many papers the group has on the gene.
RESEARCH_TYPES = {
    "primary_disease_group",   # works on this disease, not merely on this gene
    "experimental_lab",        # wet-lab, generates mechanism
    "adjacent_method_expert",  # native expertise in the method, first encounter with the gene
    "descriptive_clinical",    # cohorts, series, case reports
    "computational",           # in-silico only
    "mixed",                   # state which halves in `weighting`
}


def manifest_path(root: Path, disease: str, pmid: str) -> Path:
    return root / MANIFEST_DIR.format(disease=disease) / f"PMID{pmid}.json"


def _waived(section: Any, name: str, errors: list[str]) -> bool:
    if not isinstance(section, dict):
        errors.append(f"{name}: must be an object")
        return True
    waiver = section.get("waived")
    # `false` is the idiomatic JSON for "I am NOT waiving this". Treating it as a malformed
    # waiver told the author to "state why" — pushing them to write a waiver reason for a
    # section they meant to fill — and returned True, so the section's real contents were
    # never validated at all. The message argued for the omission the gate exists to prevent.
    if waiver is None or waiver is False:
        return False
    if not isinstance(waiver, str) or len(waiver.strip()) < MIN_WAIVER_CHARS:
        errors.append(
            f"{name}: a waiver must state why in at least {MIN_WAIVER_CHARS} characters "
            f"— an unexplained waiver is the omission this manifest exists to prevent"
        )
    return True


# 🔴 An EXPLICIT whitespace class. Never `str.split()`, and never `\s`.
#
# Python's definition of whitespace includes the C0 separators — `'\x1d'.isspace()` is True —
# so `" ".join(value.split())` silently swallows them. That is not a nicety: PMID 17803050's
# extracted text renders `(P < 0.023)` as `(P \x1d 0.023)`, and `str.split()` turns that into
# `(P 0.023)`. Both the corrupt artifact and a quote copying the corruption normalise to the
# same string, so the match is stamped `strict` and the missing comparator disappears from the
# record. The normaliser was laundering the defect it was supposed to expose.
#
# A C0 separator is not whitespace in any typography. It is a glyph that did not survive
# extraction, and it must reach the SUSPECT check below intact.
# The class holds ONLY what a typesetter would actually set. `\f` (form feed) and `\v`
# (vertical tab) are NOT presentation whitespace in extracted text — they are damage, and
# folding them is the same laundering as `\x1d`. The corpus proves it: PMID 17803050's
# transcribed surface holds the literal bytes `Ca2\x0c, inorganic phos-` where the paper
# prints `Ca²⁺` — the form feed stands in for the superscript plus. Collapse it to a space
# and the quoted `Ca2` matches STRICTLY, and a calcium ion loses its charge in the record.
PRESENTATION_WHITESPACE = re.compile(r"[ \t\n\r   ]+")

# C0 controls that are never legitimate text. Tab, newline and carriage return are excluded
# because they are real layout characters; everything else here is extraction damage.
C0_CONTROL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


def _normalise_text(value: str) -> str:
    """Normalise presentation whitespace without weakening exact-word matching."""
    unified = unicodedata.normalize("NFKC", html.unescape(value))
    return PRESENTATION_WHITESPACE.sub(" ", unified).strip()


def _match_key(value: str) -> str:
    """Canonical quote key resilient only to markup and presentation punctuation.

    PMC inline tags split ``(Figure 3E)`` and superscripts such as ``1005PPGY1008`` into
    separate text nodes. Removing non-alphanumeric presentation characters restores the
    authored character sequence while preserving wording, order, digits and case.

    🔴 It does **not** preserve meaning, and the docstring above said "presentation
    punctuation" as if every discarded character were decoration. Folding to alphanumerics
    maps ``(P < 0.05)``, ``(P > 0.05)`` and ``(P 0.05)`` onto the single key ``P005``. On the
    one axis where this repository has already been wrong — `CLAIM 005`, corrected over the
    difference between "no significance marker" and "not significant" — the verifier was
    blind, and it stamped `verified` regardless. Use `_quote_matches`, never this alone.
    """
    normal = unicodedata.normalize("NFKC", html.unescape(value))
    return "".join(character for character in normal if character.isalnum())


# Characters whose removal can invert a scientific proposition rather than tidy it.
# Comparators and equality decide whether a result is a result; a sign decides direction.
DECISIVE_CHARACTERS = frozenset("<>≤≥=≠−–—-+±")


def crop_contains_span(
    crop: tuple[float, float, float, float],
    span: tuple[float, float, float, float],
) -> bool:
    """Does an adjudication crop contain the whole span it claims to adjudicate?

    Both are ``(x0, y0, x1, y1)`` in PDF points. The crop is declared by whoever rendered it;
    the span is what ``page.search_for`` returns for the quoted text.

    🔴 **An adjudication artifact must contain the entire span it adjudicates.** Image
    anchoring is currently the looser of the two evidence routes: a text locator is compared
    character by character against its artifact, while an image locator is believed on its
    word. On 2026-08-09 a crop declared to adjudicate a table row stopped at x=320 while the
    row ran to x=524 — the whole male-rat half of the quoted values sat outside the picture,
    and a locator anchored there would have been "verified" against pixels that do not exist.

    Unlike almost everything else this repository enforces, this needs no reader: both
    rectangles are already in hand, and containment is arithmetic. Edges count as contained —
    a span flush against the boundary is fully rendered, and being strict by a hair would
    reject correct artifacts and teach people to pad crops until the check stops complaining.
    """
    crop_x0, crop_y0, crop_x1, crop_y1 = crop
    span_x0, span_y0, span_x1, span_y1 = span
    return (
        crop_x0 <= span_x0
        and crop_y0 <= span_y0
        and crop_x1 >= span_x1
        and crop_y1 >= span_y1
    )


def _fold_with_offsets(value: str) -> tuple[str, str, list[int]]:
    """Return ``(normalised, alphanumeric key, offset of each kept character)``.

    The offsets are what make the fold auditable: they let the caller walk back from a match
    in the folded key to the exact span of the original text it came from, and compare what
    the fold threw away on each side.
    """
    normal = _normalise_text(value)
    kept: list[str] = []
    offsets: list[int] = []
    for index, character in enumerate(normal):
        if character.isalnum():
            kept.append(character)
            offsets.append(index)
    return normal, "".join(kept), offsets


def _decisive_sequence(value: str) -> tuple[str, ...]:
    """The ordered decisive characters of a span — what the fold would silently discard."""
    return tuple(character for character in value if character in DECISIVE_CHARACTERS)


def _quote_matches(snippet: str, text: str) -> tuple[bool, str]:
    """Verify a quote against an artifact surface. Returns ``(matched, mode)``.

    ``strict``   the authored character sequence was found intact — the only unqualified pass.
    ``folded``   found after discarding punctuation, **and** the decisive characters of the
                 quote match those of the exact span it was found in.
    ``refused``  the fold located the words but the decisive characters disagree.

    🔴 **The question is not "does the snippet look risky?" — it is "does normalising change
    the answer?"** The first version of this asked the former, by inspecting the snippet for
    comparators. That catches SUBSTITUTION and is blind to DELETION, which is the dangerous
    direction: `(P 0.05)` carries no comparator to notice, and folds onto exactly the same key
    as the `(P < 0.05)` the source states. Nothing about such a quote looks wrong.

    So the fold is now checked against its own evidence. The match is located in the folded
    key, the corresponding span of the original artifact text is cut back out through the
    offset map, and the decisive characters of that span are compared with the snippet's. A
    deletion, a substitution and an inserted sign are all caught, because all three change the
    sequence being compared rather than the appearance of the quote.
    """
    return _quote_matches_prepared(snippet, _PreparedText(text))


class _PreparedText:
    """A surface normalised once. `_quote_matches` builds one per call (behaviour unchanged); a caller that tests MANY quotations against the same surface (dossier_quote_audit's
    cross-paper scan: every unmatched quotation against every paper of the corpus) builds one per surface and reuses it, so the normalisation and the offset map are paid once per
    surface and not once per quotation. Only the alphanumeric KEY is kept after the first fold (the per-character offset map is large and is rebuilt on the rare key hit), so a cache of
    many surfaces stays a few times the text size."""

    def __init__(self, text: str) -> None:
        self.text = text
        self.normal = _normalise_text(text)
        self._key: str | None = None

    @property
    def key(self) -> str:
        if self._key is None:
            self._key = _fold_with_offsets(self.text)[1]
        return self._key

    @property
    def fold(self) -> tuple[str, str, list[int]]:
        """The full fold with offsets, rebuilt on demand (a key hit)."""
        return _fold_with_offsets(self.text)


def _quote_matches_prepared(snippet: str, prepared: "_PreparedText") -> tuple[bool, str]:
    """`_quote_matches` against a surface that is already normalised (see `_PreparedText`). The decision rule is the one documented on `_quote_matches`, unchanged."""
    snippet_normal = _normalise_text(snippet)
    if snippet_normal in prepared.normal:
        return True, "strict"

    _snippet_normal, snippet_key, _snippet_offsets = _fold_with_offsets(snippet)
    if not snippet_key:
        return False, "folded"
    position = prepared.key.find(snippet_key)
    if position < 0:
        return False, "folded"
    text_normal_folded, text_key, text_offsets = prepared.fold

    start = text_offsets[position]
    end = text_offsets[position + len(snippet_key) - 1] + 1
    span = text_normal_folded[start:end]
    if _decisive_sequence(span) != _decisive_sequence(snippet_normal):
        return False, "refused"
    return True, "folded"


# 🔴 Elements that do NOT interrupt a word, so the text either side of them is contiguous in
# the author's sentence. Every other tag is treated as a block boundary and still contributes a
# separator, which is the conservative direction: unknown markup keeps the old behaviour and
# only these known-inline tags change.
#
# Why this list exists. Until 2026-08-10 every text node was joined with a space, so
# `<italic>WWOX</italic>‐DEE` came out as `WWOX ‐DEE` — a space the author never wrote,
# manufactured at a markup boundary. Measured: 53 of the 59 local structured surfaces contain
# at least one such boundary, `PMID24550385` alone has 218, and the token most often broken is
# the gene this repository is about, because a journal italicises it in every sentence.
#
# The damage was not the failed matches. It was the REPAIRS: quotes re-taken from the joined
# output carry the fabricated space, so they verify today and will stop verifying — correctly —
# the moment this is fixed. On PMID 32000863 the five snippets carrying it are exactly the five
# a note recorded as repaired that morning, an insert recorded before the cause was known.
# **A repair inherits the correctness of the tool it was verified against.**
XML_INLINE_TAGS = {
    "italic", "bold", "sup", "sub", "sc", "underline", "monospace", "roman", "sans-serif",
    "overline", "strike", "styled-content", "named-content", "xref", "ext-link", "uri",
    "inline-formula", "inline-graphic", "email", "fn", "target", "milestone-start",
    "milestone-end", "break",
}
HTML_INLINE_TAGS = {
    "i", "em", "b", "strong", "sup", "sub", "span", "a", "code", "small", "u", "mark",
    "abbr", "cite", "q", "s", "var", "kbd", "samp", "time", "big", "tt", "font", "label",
}


def _xml_surfaces(raw: bytes) -> tuple[str, str]:
    """Return (non-abstract text, abstract text) from XML/HTML-like content.

    A quote found only in ``<abstract>`` must not validate a locator declared as ``body``.
    ElementTree handles PMC XML. Malformed XML fails closed; silently stripping its tags would
    merge the abstract back into the body and recreate the shortcut this validator prevents.

    Inline elements are joined with NO separator and block elements with one — see
    ``XML_INLINE_TAGS``. This does not weaken the suspect screen: ``_refuse_suspect_surface``
    runs on the raw decoded bytes upstream of here, so a printable substitution is caught
    before any joining happens and cannot be normalised away by this function.
    """
    try:
        root = ElementTree.fromstring(raw)
    except ElementTree.ParseError as exc:
        raise ValueError(f"cannot parse structured XML: {exc}") from exc

    body_parts: list[str] = []
    abstract_parts: list[str] = []

    def local_name(node: ElementTree.Element) -> str:
        return node.tag.rsplit("}", 1)[-1].lower() if isinstance(node.tag, str) else ""

    def walk(node: ElementTree.Element, in_abstract: bool = False) -> None:
        here = in_abstract or local_name(node) == "abstract"
        target = abstract_parts if here else body_parts
        if node.text:
            target.append(node.text)
        for child in node:
            block = local_name(child) not in XML_INLINE_TAGS
            if block:
                target.append(" ")
            walk(child, here)
            if block:
                target.append(" ")
            if child.tail:
                target.append(child.tail)

    walk(root)
    return _normalise_text("".join(body_parts)), _normalise_text("".join(abstract_parts))


class _SurfaceHTMLParser(HTMLParser):
    """Separate common full-text HTML abstract containers from the article body."""

    VOID_ELEMENTS = {
        "area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "param", "source", "track", "wbr",
    }

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._abstract_stack: list[bool] = []
        self.body: list[str] = []
        self.abstract: list[str] = []

    def _separate(self, tag: str) -> None:
        """A block boundary interrupts a word; an inline one does not — see HTML_INLINE_TAGS."""
        if tag.lower() in HTML_INLINE_TAGS:
            return
        (self.abstract if any(self._abstract_stack) else self.body).append(" ")

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() in self.VOID_ELEMENTS:
            self._separate(tag)
            return
        values = " ".join(value or "" for key, value in attrs if key in {"id", "class"})
        marker = tag.lower() == "abstract" or bool(
            re.search(r"(?:^|[-_\s])abstract(?:$|[-_\s])", values, re.IGNORECASE))
        self._separate(tag)
        self._abstract_stack.append(marker or any(self._abstract_stack))

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        return

    def handle_endtag(self, tag: str) -> None:
        if self._abstract_stack:
            self._abstract_stack.pop()
        self._separate(tag)

    def handle_data(self, data: str) -> None:
        (self.abstract if any(self._abstract_stack) else self.body).append(data)


def _html_surfaces(raw: bytes) -> tuple[str, str]:
    parser = _SurfaceHTMLParser()
    parser.feed(raw.decode("utf-8", errors="strict"))
    parser.close()
    return _normalise_text("".join(parser.body)), _normalise_text("".join(parser.abstract))


# 🔴 Substitutions that are PRINTABLE, and therefore invisible to any control-character
# check. Adjudicated at 600 dpi against the printed page of PMID 17803050 on 2026-08-09: the
# C0 screen sees 34 corruptions in that paper and roughly 145 more are ordinary letters.
# `q` alone stands in for `±` 140 times.
#
# This matters most in the repair case. Fix the 34 controls and the artifact goes CLEAN at the
# C0 gate while staying wrong on the page — a surface that now looks verified and is not.
#
# Every signature below was calibrated against all 51 local PDFs before shipping. Bare
# `\bD2\b` was the draft, and it flags `two days (D2), D5 and D7` in PMID 26675548, which is a
# real timepoint label. It is anchored to statistical context instead. `q` and `t` produce
# zero hits across the other fifty PDFs.
PRINTABLE_SUBSTITUTIONS = (
    (re.compile(r"\d\s+q\s+\d"), "'q' where the page prints U+00B1 '±'"),
    (re.compile(r"\bD2\s+test\b|\banalyz\w+\s+by\s+D2\b|\bD2\s*=\s*\d"),
     "'D2' where the page prints U+03C7 U+00B2 'χ²'"),
    (re.compile(r"\d\s+t\s+\d{2,}"), "'t' where the page prints U+00D7 '×'"),
    # 🔴 Added 2026-09-09 from PMID 18674750, and the reason it is a SEPARATE pair of
    # patterns from the three above is the finding itself: a substitution table belongs to the
    # PRODUCER, not to the corpus. The `t`-for-`×` rule above came from one extractor; this
    # Elsevier/LiveCycle layer substitutes the DIGIT 3 for the same glyph, and `¼` for `=`.
    # Measured on that paper against its own clean PMC HTML: 74 U+0002 <-> 74 '−' and
    # 5 U+0003 <-> 5 '°' exactly, with 65 '¼'-for-'=' and 12 digit-3-for-'×' on top.
    # Both branches were run against this screen. As extracted the surface is REFUSED by the C0
    # check. With the controls stripped — exactly what a well-meaning repair does — it was
    # ACCEPTED while every printable substitution remained, and suspicion-by-absence could not
    # save it either, because the text still carried 5 '<' and 9 '>' from "p < 0.05".
    (re.compile(r"[A-Za-z0-9]\s¼\s[A-Za-z0-9]"),
     "'¼' where the page prints '=' (Elsevier/LiveCycle text layer)"),
    (re.compile(r"\d\s+3\s+10\b"),
     "the digit '3' where the page prints U+00D7 '×' in scientific notation "
     "(Elsevier/LiveCycle text layer)"),
    # 🔴 Added 2026-09-09 from PMID 25245215, and it closes a gap the OTHER two signatures
    # only appeared to cover. That PDF's text layer renders `Wwox +/−` as `Wwox?/-`,
    # `Wwox +/+` as `Wwox?/?`, and in one place `Wwox +/− mice` as `Wwox?/mice` — the minus
    # dropped outright. The substituted character is a literal '?' (U+003F), and FOUR extractor
    # modes agree on it (pdftotext default/-layout/-raw and pdftohtml), which is rule 5d's own
    # point that cross-checking extractors detects nothing.
    #
    # 🔴 WHY IT IS NEEDED WHEN THE SURFACE WAS ALREADY REFUSED. It was refused — twice — and for
    # neither the right reason. The C0 check fired on 8 U+0001 controls that are all harmless
    # front-matter `·` keyword separators, and suspicion-by-absence fired on 5 'significan'
    # mentions with no comparators. Counterfactual, run rather than argued: strip the controls
    # and it is still refused; strip them AND reword the statistics below threshold and the
    # screen returns ACCEPTED with `Wwox?/-`, `Wwox?/?` and `Wwox?/mic` intact. Both of those
    # states are ordinary for other papers from this producer, and the surface that survives
    # them is one in which WILD-TYPE AND HETEROZYGOTE ARE TYPOGRAPHICALLY INDISTINGUISHABLE —
    # exactly the distinction rule 5d names as load-bearing for a knockout paper.
    #
    # Calibrated before shipping the way the three above were: screened over all 45 local
    # text-bearing artifacts in files/fulltext/ (25 structured XML/HTML/TXT surfaces and 20
    # PDFs via pdftotext). NINE hits, all nine in PMID25245215_Aqeilan2014_PMC.pdf, ZERO in the
    # other 44. The signature is `?` welded to `/` with no space, which ordinary prose does not
    # produce: a question mark ends a sentence and is followed by whitespace.
    (re.compile(r"[A-Za-z0-9]\?/[-+?A-Za-z0-9]"),
     "'?' welded to '/' where the page prints a superscript allele sign — e.g. 'Wwox?/-' for "
     "'Wwox +/−' and 'Wwox?/?' for 'Wwox +/+'. This substitution is PRINTABLE and it eats the "
     "wild-type/heterozygote/homozygote distinction, so the surface can read as clean while "
     "every genotype in it is unrecoverable"),
)

# Suspicion by ABSENCE — what the surface does NOT have. Fourteen corpus PDFs carry
# statistical language and not one of these operators; two are adjudicated corrupt. A paper
# that tests significance and never once prints a comparator is not a tidy paper, it is a text
# layer that lost them. This is the only signature that survives a "repair" of the visible
# damage, which is exactly why it exists.
TYPOGRAPHIC_OPERATORS = "<>≤≥±×−"
STATISTICAL_LANGUAGE = re.compile(
    r"significan|P-value|P value|standard deviation|\bt[- ]test\b|chi-squared", re.I)
MIN_STATISTICAL_MENTIONS = 3


SUSPECT_SCREEN = "deepdive_manifest.suspect_surface"
SIGNATURE_C0_CONTROL = "C0_CONTROL"
SIGNATURE_PRINTABLE_SUBSTITUTION = "PRINTABLE_SUBSTITUTION"
SIGNATURE_COMPARATORS_ABSENT = "STATISTICAL_LANGUAGE_WITHOUT_COMPARATOR"


class SuspectSurface(ValueError):
    """A refusal that carries the verdict record which produced it.

    🔴 A `ValueError` SUBCLASS on purpose, and the subclassing is the whole compatibility
    story. `_artifact_text` raises through `validate`, which catches `ValueError`; the
    argument-shape regressions assert `ValueError`; and every existing `except ValueError`
    keeps working unchanged. What is added is `.verdict` — so a caller that wants to know
    WHICH signature fired, and over which bytes, can ask instead of parsing the message.
    "The gate said no" is not a finding; "the gate said no because X" is.
    """

    def __init__(self, verdict: ScreenVerdict) -> None:
        super().__init__(verdict.detail)
        self.verdict = verdict


def screen_suspect_surface(path: Path, *parts: str) -> ScreenVerdict:
    """The § 9.2 verdict form of the suspect-surface screen.

    A verdict here is a RECORD, not a boolean, and it carries the digest of exactly the
    bytes screened. That is what lets a later caller answer the question the 2026-09-09
    inversion could not: *did this screen look at the surface I am asking about?* Compare
    `verdict.screened["digest"]` with the digest of your own bytes; if they differ the
    verdict is about a different document, whatever colour it is.

    The argument-shape violations below stay TypeErrors and are NOT verdicts. They are
    caller bugs — a call that screens a filename asserts nothing — and a verdict record
    about the wrong bytes is precisely what the contract exists to make unrepresentable.

    A declared text surface holding C0 controls is SUSPECT and is refused, not cleaned.

    🔴 Refused, never normalised. Stripping the controls would launder the defect into every
    quote drawn from the surface, and the quotes would then verify — against a document that
    no longer matches the paper. A C0 separator is not stray whitespace; it is the residue of
    a glyph that did not survive extraction, and on 2026-08-09 the glyph it replaced was the
    `<` in `(P < 0.023)`. The surface has to be re-derived from the source, which is work a
    validator cannot do and must not pretend to have done.

    🔴 ARGUMENT-SHAPE GUARD, and it exists because the inversion actually happened. On
    2026-09-09 a reader screening PMID 16223882 called this as
    ``_refuse_suspect_surface(text, path_string)`` — the arguments the wrong way round.
    Nothing complained: ``path`` is not touched before the loop, and the loop dutifully
    screened the *filename*, which holds no control characters, so the call returned normally
    and the caller read that as CLEAN. The surface it was actually asking about carried 191 C0
    controls and zero comparators, and the correct call refuses it. **A screen whose failure
    mode is a silent pass is worse than no screen**, because the caller now has a green result
    to point at. It was caught only because the same reader had independently counted the raw
    characters and disbelieved the verdict; nothing in this module would have caught it.

    Two cheap checks close it, and neither looks at the text — they check the SHAPE of the
    call, which is the thing that was wrong. First the inversion itself: every in-tree caller
    passes a ``Path``, so a non-``PathLike`` first argument is a caller that has swapped them.
    Second the mirror image: a part that is merely the artifact's own name, which is exactly
    what the swapped call screened.
    """
    if not isinstance(path, os.PathLike):
        raise TypeError(
            "_refuse_suspect_surface(path, *parts): the first argument is the artifact PATH "
            f"and must be os.PathLike, not {type(path).__name__}. A caller that passes the "
            "TEXT here screens the path instead of the document, and this function then "
            "returns normally — a silent CLEAN on a surface nobody screened")
    for part in parts:
        if not isinstance(part, str):
            raise TypeError(
                "_refuse_suspect_surface(path, *parts): every part must be the document text "
                f"as str, not {type(part).__name__}")
        stripped = part.strip()
        if stripped and len(stripped) <= 4096 and "\n" not in stripped and (
                stripped == str(path) or stripped == path.name):
            raise TypeError(
                "_refuse_suspect_surface(path, *parts): a screened part is the artifact's own "
                f"path or filename ({stripped!r}), not its text. Screening a filename always "
                "passes and asserts nothing about the surface")

    # 🔴 The digest is taken over the JOINED parts — exactly the bytes examined below, and
    # nothing else. A verdict whose digest covered the file while the screen read a subset
    # would be the same lie the contract exists to prevent, one level down.
    screened = "\n".join(parts)
    uninformative = ScreenVerdict.reject_uninformative(
        SUSPECT_SCREEN, screened, expected="the artifact's own decoded text")
    if uninformative is not None:
        return uninformative

    for part in parts:
        found = C0_CONTROL.search(part)
        if found:
            return ScreenVerdict.refused(
                SUSPECT_SCREEN, screened, signature=SIGNATURE_C0_CONTROL,
                detail=(
                    f"SUSPECT text surface: {path.name} contains the C0 control "
                    f"U+{ord(found.group()):04X} at offset {found.start()}. A control "
                    f"character is not whitespace — it is a glyph that did not survive "
                    f"extraction, so every quote taken from this surface is unverifiable. "
                    f"Re-derive the artifact from the source; do not strip the controls"),
                evidence={"codepoint": f"U+{ord(found.group()):04X}",
                          "offset": found.start(),
                          "count": len(C0_CONTROL.findall(part))},
            )

    # The remaining checks read entities, not raw markup: a PMC XML writes `&lt;`, and that IS
    # a comparator. Counting raw bytes would refuse every structured artifact in the corpus —
    # precisely the surfaces that are known good.
    for part in parts:
        readable = html.unescape(part)
        for pattern, description in PRINTABLE_SUBSTITUTIONS:
            found = pattern.search(readable)
            if found:
                return ScreenVerdict.refused(
                    SUSPECT_SCREEN, screened,
                    signature=SIGNATURE_PRINTABLE_SUBSTITUTION,
                    detail=(
                        f"SUSPECT text surface: {path.name} contains {description} at offset "
                        f"{found.start()} ({found.group()!r}). This substitution is PRINTABLE, "
                        f"so no control-character check can see it, and repairing the controls "
                        f"would leave the surface looking clean and reading wrong. Adjudicate "
                        f"against the rendered page and re-derive; do not edit the character"),
                    evidence={"description": description, "offset": found.start(),
                              "matched": found.group()},
                )
        mentions = len(STATISTICAL_LANGUAGE.findall(readable))
        operators = sum(readable.count(character) for character in TYPOGRAPHIC_OPERATORS)
        if mentions >= MIN_STATISTICAL_MENTIONS and operators == 0:
            return ScreenVerdict.refused(
                SUSPECT_SCREEN, screened, signature=SIGNATURE_COMPARATORS_ABSENT,
                detail=(
                    f"SUSPECT text surface: {path.name} uses statistical language "
                    f"({mentions} mentions) and contains none of "
                    f"{' '.join(TYPOGRAPHIC_OPERATORS)}. Suspicion here is by ABSENCE: a "
                    f"paper that tests significance and never prints a comparator is a text "
                    f"layer that lost them. Adjudicate against the rendered page before "
                    f"declaring this surface"),
                # 🔴 B16: this signature fired on 8 harmless front-matter separators while
                # the real corruption matched nothing, and was one step from being accepted
                # as a verdict about the corruption. The counts are carried so the next
                # caller can ask what it refused FOR without re-deriving them.
                evidence={"statistical_mentions": mentions, "typographic_operators": 0,
                          "threshold": MIN_STATISTICAL_MENTIONS},
            )

    return ScreenVerdict.clean(
        SUSPECT_SCREEN, screened,
        detail=(
            f"{path.name}: no C0 control, no printable substitution, and comparators present "
            f"or statistical language below {MIN_STATISTICAL_MENTIONS} mentions. This is NOT "
            f"proof the surface is faithful — only that these three signatures are absent"),
    )


def _refuse_suspect_surface(path: Path, *parts: str) -> ScreenVerdict:
    """Screen a surface and RAISE on refusal, returning the verdict record otherwise.

    🔴 It returns the verdict now instead of `None`, and that is the § 9.2 conversion: a
    caller holding this record can say which bytes were screened and, through
    `SuspectSurface.verdict`, which signature fired. The raising behaviour is deliberately
    unchanged — every in-tree caller and the argument-shape regressions depend on it, and a
    screen whose refusal became a return value would be a silent pass at every site that
    forgot to check.

    INSUFFICIENT_DATA raises too. A zero-length surface is not a clean surface; treating it
    as one is the same silent pass in its quietest form.
    """
    verdict = screen_suspect_surface(path, *parts)
    if verdict.is_refused or verdict.is_insufficient:
        raise SuspectSurface(verdict)
    return verdict


# A subset name that says the font carries mathematics or Greek. These are where `α β × ± µ Δ`
# live, and in this corpus they are precisely the fonts a typesetter leaves without a mapping
# while mapping the running text.
#
# 🔴 Matched on the base name AFTER the six-letter subset prefix, and that is not cosmetic.
# PDF subset tags are arbitrary uppercase letters, so `POTJPI+TimesNewRomanPS-ItalicMT` — an
# ordinary italic serif — contains `PI` in its tag, and `(?i)Pi\b` matched it because the `+`
# is a word boundary. A hand-written list of the real font names in this corpus caught it;
# the pattern tested against itself would not have.
SUBSET_PREFIX = re.compile(r"^[A-Z]{6}\+")
SYMBOLIC_FONT = re.compile(r"(?i)(Math|Greek|Pi\b|Symbol|Universal)")


def font_is_symbolic(name: str) -> bool:
    """Does this font name say it carries mathematics or Greek, ignoring its subset tag?"""
    return bool(SYMBOLIC_FONT.search(SUBSET_PREFIX.sub("", str(name or ""))))
# The characters whose absence from an extracted scientific text is itself the evidence.
ENCODING_SENTINELS = "αβγδΔµ×±≤≥−"


def font_encoding_verdict(path: Path) -> tuple[str, str]:
    """Can this PDF's text layer be trusted to spell what the page prints? Asked of the FILE.

    Returns ``(verdict, detail)`` where verdict is ``"UNTRUSTWORTHY"``, ``"SUSPECT_FONTS"``,
    ``"UNDECIDED"`` or ``"NOT_APPLICABLE"``. There is deliberately no ``"CLEAN"``.

    🔴 **Rule 5d proved at the level of the font instead of the text.** `PMID 16061658`
    extracts `p73β` as `p73h` and `µg` as `Ag`, and every extractor agrees, because the file
    is not corrupt — **it is well formed and declares something false**. Its 19 fonts are
    embedded subsets from a typesetter, every one declares `WinAnsiEncoding`, and not one
    carries a `ToUnicode` CMap. The Greek lives in a bespoke subset whose `β` glyph occupies
    the slot Latin-1 calls `h`, so an extractor that obeys the declared encoding produces `h`.
    Comparing extractors detects nothing: they are all obeying the same lie.

    Absent `ToUnicode`, a PDF has no statement of what its glyphs MEAN, only of where they
    sit. That is a property of the file, checkable in a second and **before any extraction** —
    unlike suspicion-by-absence, which needs the text already extracted and a judgement about
    it.

    🔴 **The question is per-FONT, and asking it per-file was wrong.** The first version of
    this check asked *does this file have at least one font with a CMap*, and that answers a
    different question from the one that matters: **does the font composing the character that
    counts have one?** Measured over the same 55 PDFs, 10 files carry a CMap on their running
    text and none on their symbol subsets — `MathematicalPi-One`, `Universal-GreekwithMathPi`,
    `AdvGreek_B`, `SymbolStd` — which is exactly where `α β × ± µ Δ` live. The per-file version
    passed all ten. `PMID 18487609` extracts **zero** sentinel characters and 126 C0 controls
    while the PMC HTML of the same article gives `× 10 · α 3 · β 5` and no controls, and the
    per-file check called it fine. So 11 becomes **21**, and one of the ten, `24550385`, backs
    a complete read.

    Four limits, all measured rather than assumed:

    ① 🔴 **Necessary, never sufficient, and this is what makes it a triage signal rather than
       an arbiter.** Of the 10 files with an unmapped symbol font, **6 extract sentinel
       characters perfectly well** — `17803050` (`SymbolStd`, 2 sentinels), `33916893`
       (`PazoMath`, 22), `25012504` (34). A font can be unmapped and never used for anything
       that matters. **The arbiter is the sentinel evidence in the extracted text; the fonts
       only say where to look first**, and that is worth having because it costs a second and
       needs no extraction. Anyone who reads a non-`UNTRUSTWORTHY` verdict as "clean" has
       inverted the tool.

    ② **A NEGATIVE test and never a pass.** A present CMap guarantees nothing — it can be
       wrong, and most damaged files in this corpus have one.

    ③ **PDFs only.** XML and HTML have no fonts, so the question is meaningless there and the
       answer is `NOT_APPLICABLE`, never a clean bill. The difference between "not applicable"
       and "clean" is the difference between a metadata-only stub and a real paper.

    ④ `27308504` and `24550385` are safe **in fact**: their readings are anchored to PMC
       XML/HTML with the PDF declared only as `article_binary`. Rule 5d routed around both
       before this check existed — which is a reason to add it, not to skip it, because
       exactly one derived `.txt` exists in the corpus today and the next one is a download
       away.

    No count is pinned anywhere: the corpus grows with every download, and a number a human
    must remember to update is a guard already lost.
    """
    if path.suffix.lower() != ".pdf":
        return "NOT_APPLICABLE", f"{path.name} is not a PDF; fonts are not its surface"
    try:
        import fitz  # noqa: PLC0415 — optional, only needed to inspect a PDF
    except ImportError:
        return "UNDECIDED", ("PyMuPDF unavailable, so the font encoding was not inspected. "
                             "This is not a clean verdict")
    try:
        document = fitz.open(path)
    except Exception as exc:  # noqa: BLE001 — any open failure is undecided, never clean
        return "UNDECIDED", f"{path.name} could not be opened for font inspection: {exc}"
    try:
        seen: dict[tuple[int, str], bool] = {}
        for number in range(document.page_count):
            for font in document.get_page_fonts(number, full=False):
                xref, name = font[0], str(font[3] or "")
                try:
                    seen[(xref, name)] = (
                        document.xref_get_key(xref, "ToUnicode")[0] != "null")
                except Exception:  # noqa: BLE001 — an unreadable key is not a mapping
                    seen[(xref, name)] = False
        text = "".join(document[number].get_text()
                       for number in range(document.page_count))
    finally:
        document.close()
    if not seen:
        return "UNDECIDED", f"{path.name} declares no fonts; nothing to inspect"

    unmapped = [name for (_xref, name), ok in seen.items() if not ok]
    symbolic = sorted({name for name in unmapped if font_is_symbolic(name)})
    sentinels = sum(text.count(character) for character in ENCODING_SENTINELS)

    if len(unmapped) == len(seen):
        return "UNTRUSTWORTHY", (
            f"{path.name}: none of its {len(seen)} fonts carries a ToUnicode CMap, so the file "
            f"states where its glyphs sit and never what they mean. Extractors fall back to "
            f"the declared encoding — typically WinAnsi — and a bespoke subset silently yields "
            f"the Latin-1 letter sharing each slot, which is how a Greek beta becomes 'h'. "
            f"Every extractor agrees because all of them obey the same false declaration. "
            f"Prefer the PMC XML/HTML, or anchor to the rendered page; do not repair the text")

    if symbolic and sentinels == 0:
        return "UNTRUSTWORTHY", (
            f"{path.name}: the running text is mapped but {len(symbolic)} SYMBOL font(s) are "
            f"not ({', '.join(symbolic[:3])}), and the extracted text contains none of "
            f"{ENCODING_SENTINELS}. Those subsets are where the Greek and the operators live, "
            f"so an absent sentinel is not a paper without mathematics — it is mathematics "
            f"that did not survive. Adjudicate against the rendered page or use a structured "
            f"surface")

    if symbolic:
        return "SUSPECT_FONTS", (
            f"{path.name}: {len(symbolic)} symbol font(s) carry no ToUnicode CMap "
            f"({', '.join(symbolic[:3])}), but the extracted text still shows {sentinels} "
            f"sentinel character(s), so those subsets are evidently not carrying what matters "
            f"here. NOT a clearance: look first at any quote containing Greek or an operator")

    return "UNDECIDED", (
        f"{path.name}: {len(seen) - len(unmapped)} of {len(seen)} fonts carry a ToUnicode "
        f"CMap and no unmapped font is symbolic. This is NOT a clearance — a present CMap can "
        f"still be wrong, and most damaged files in this corpus have one")


# The OPC parts of a deck that hold authored text. `notesSlides` is not an optional extra:
# the sentence this branch exists for — "all the t-tests were done over all the FIELDS and
# not over each MOUSE" — is in a speaker-notes pane and nowhere else in the deposit.
PPTX_TEXT_PART = re.compile(r"^ppt/(slides|notesSlides)/[A-Za-z]+(\d+)\.xml$")


def _local_name(tag: Any) -> str:
    """The tag without its namespace. DrawingML namespaces vary by producer."""
    return str(tag).rsplit("}", 1)[-1]


def _pptx_part_order(name: str) -> tuple[int, int]:
    """Deterministic reading order: slide 1, its notes, slide 2, its notes, …

    🔴 It orders; it does NOT assert that `notesSlide2` belongs to `slide2`. That mapping
    lives in the part relationships and this does not read them, so nothing here may be used
    to say which slide a note annotates. The anchor of a locator says where it came from.
    """
    matched = PPTX_TEXT_PART.match(name)
    assert matched is not None
    return int(matched.group(2)), 0 if matched.group(1) == "slides" else 1


def _pptx_part_text(raw: bytes) -> str:
    """Authored text of one slide or notes part, in document order.

    Runs inside a paragraph are joined with NO separator, which is the same discipline
    `XML_INLINE_TAGS` enforces for JATS and for the same measured reason: PowerPoint splits
    a word across `<a:r>` runs whenever formatting changes mid-word, and joining runs with a
    space would manufacture a space the author never typed — then a quote re-captured from
    the joined output would carry the fabrication and verify against it.
    """
    root = ElementTree.fromstring(raw)
    lines: list[str] = []
    for element in root.iter():
        if _local_name(element.tag) != "p":
            continue
        runs: list[str] = []
        for node in element.iter():
            local = _local_name(node.tag)
            if local == "t":
                runs.append(node.text or "")
            elif local == "br":
                runs.append("\n")
        line = "".join(runs).strip()
        if line:
            lines.append(line)
    return "\n".join(lines)


def _pptx_surfaces(path: Path) -> tuple[str, str]:
    """(deck text, abstract) for a declared `.pptx` container. A deck has no abstract."""
    chunks: list[str] = []
    with zipfile.ZipFile(path) as archive:
        names = [name for name in archive.namelist() if PPTX_TEXT_PART.match(name)]
        if not names:
            raise ValueError(
                f"{path.name} declares no slide or notes part (ppt/slides/*.xml, "
                f"ppt/notesSlides/*.xml). It is a zip, but it is not a deck this can read")
        for name in sorted(names, key=_pptx_part_order):
            raw = archive.read(name)
            # Same screen, same order as every other surface: raw decoded bytes, before any
            # parser. A deck is not exempt from being an extraction that lost its glyphs.
            _refuse_suspect_surface(path, raw.decode("utf-8", errors="replace"))
            part = _pptx_part_text(raw)
            if part:
                chunks.append(part)
    return "\n".join(chunks), ""


def _artifact_text(path: Path, kind: str) -> tuple[str, str]:
    """Return (body/supplement text, abstract text) for strict write-time verification.

    🔴 The control screen runs on the RAW DECODED BYTES of every branch, before any parser
    and before any normalisation. It used to run on the parsed output, which left the XML
    branch defended **by accident**: ElementTree rejects C0 controls as not-well-formed, so
    XML artifacts were refused without the screen ever executing. A defence that only works
    because a third-party parser happens to be strict is not a defence — it is a coincidence
    with a good track record, and it disappears silently the day the parser becomes tolerant
    or someone swaps in a lenient one. No test would have noticed.
    """
    suffix = path.suffix.lower()
    if suffix == ".docx":
        with zipfile.ZipFile(path) as archive:
            raw = archive.read("word/document.xml")
        _refuse_suspect_surface(path, raw.decode("utf-8", errors="replace"))
        body, _abstract = _xml_surfaces(raw)
        return body, ""
    if suffix == ".xml":
        raw = path.read_bytes()
        _refuse_suspect_surface(path, raw.decode("utf-8", errors="replace"))
        return _xml_surfaces(raw)
    if suffix in {".html", ".htm"}:
        raw = path.read_bytes()
        _refuse_suspect_surface(path, raw.decode("utf-8", errors="replace"))
        return _html_surfaces(raw)
    if suffix == ".pptx":
        return _pptx_surfaces(path)
    if suffix in {".txt", ".md"}:
        raw_text = path.read_text(encoding="utf-8")
        _refuse_suspect_surface(path, raw_text)
        return _normalise_text(raw_text), ""
    # `supplement_binary` is in this set and `article_binary` is deliberately NOT. A `.pdf`
    # declared as `article_binary` beside a structured surface is correct practice and must
    # stay silent; a container declared as a binary SUPPLEMENT is declared precisely so its
    # text can be verified, so an unreadable suffix there is an error worth saying out loud
    # rather than an empty surface a locator then fails against for the wrong reason.
    if kind in {"article_text", "supplement_text", "supplement_binary", "table"}:
        raise ValueError(f"text verification is unsupported for {path.suffix or 'this file type'}")
    return "", ""


# 🔴 § 9.5(b). `text_surface_intrusion_check.py` was written on 2026-09-09 because
# `pdftotext -layout` on a two-column article injected the page number `588` into the middle
# of the sentence carrying the headline claim. A locator quoted across that point verifies
# against the declared artifact and PASSES, while matching a character sequence no author
# ever wrote. It was caught by comparing against the rendered page — "a human act that does
# not scale" — and it stayed a command run by hand through three more waves, which means the
# defect was caught only when someone remembered to run it.
#
# It is peer-owned and is IMPORTED here, never edited: the detector's own false-positive
# budget was tuned in production on two papers and the numbers must not move.
#
# WHAT THIS WIRING ADDS is a filter, not a detector. An intrusion in a document is not by
# itself a reason to refuse a manifest — every one of the 14 on PMID 18460020 is harmless to
# a locator that does not quote across it. What is refused is the intersection: a locator
# whose snippet SPANS a detected intrusion. That is the only configuration in which the
# hazard can reach a canonical claim.
#
# WHY THE SURFACE IS SCOPED TO A `.txt` OF A DERIVED TEXT KIND. `_artifact_text` refuses
# `.pdf` for a text kind, so a PDF can never be a text surface itself; a derived `.txt` is the
# one way PDF extraction damage can carry a quote. The predicate is the same one the
# font-encoding screen above already uses for "a derived text surface", reused rather than
# re-invented. XML and HTML deposits are structured surfaces and are not PDF-derived, so they
# are out of scope by construction.
#
# 🔴 § 9.5(b) names `article_text`; this covers `supplement_text` too, and that widening was
# MEASURED rather than assumed. A supplement extracted with `-layout` carries the identical
# hazard, and across the corpus the five present `supplement_text` `.txt` surfaces hold zero
# detected intrusions, so the widening adds zero false positives to the budget below. Naming
# only `article_text` would have left the same defect reachable through the artefact kind
# that PMID 20530675's own supplement happens NOT to use.


def _alnum_offsets(text: str) -> tuple[str, list[int]]:
    """Alphanumeric key of `text` plus the source offset of each kept character.

    Deliberately NOT `_normalise_text` first: that collapses newlines, and this needs the
    raw offsets so a span can be compared with the LINE the intrusion sits on. It mirrors
    `_fold_with_offsets` in every other respect, case included.
    """
    kept: list[str] = []
    offsets: list[int] = []
    for index, character in enumerate(text):
        if character.isalnum():
            kept.append(character)
            offsets.append(index)
    return "".join(kept), offsets


def intrusion_spans(text: str) -> list[tuple[int, int, dict]]:
    """`(start, end, finding)` character span of every page-furniture line found inside a
    sentence. The findings are the peer detector's, unmodified and uncounted-over."""
    lines = text.split("\n")
    starts: list[int] = [0]
    for line in lines[:-1]:
        starts.append(starts[-1] + len(line) + 1)
    spans: list[tuple[int, int, dict]] = []
    for found in intrusion_check.find_intrusions(text):
        number = found.get("line")
        if isinstance(number, int) and 1 <= number <= len(lines):
            start = starts[number - 1]
            spans.append((start, start + len(lines[number - 1]), found))
    return spans


def snippet_spans_intrusion(
    snippet: str, text: str, spans: list[tuple[int, int, dict]]
) -> dict | None:
    """The finding a quote is taken ACROSS, or None.

    🔴 EVERY occurrence must be damaged, not merely the first. `_quote_matches` documents
    that `find` takes the first occurrence and that refusing on it is the safe direction
    there; here the safe direction is the opposite one, because this decides whether to add
    a BLOCK. If the same word sequence occurs anywhere in the document without an intrusion
    inside it, the reader could have quoted that occurrence and this must not refuse them.
    In practice a damaged quote carries the furniture text itself and matches nowhere clean.

    Declared limit, in the direction that costs a miss rather than a false refusal: the fold
    here is over the raw bytes, while `_quote_matches` folds NFKC-normalised text. A snippet
    whose characters differ from the artifact's only under NFKC is not located, and nothing
    is reported for it.
    """
    if not spans:
        return None
    snippet_key, _snippet_offsets = _alnum_offsets(snippet)
    text_key, text_offsets = _alnum_offsets(text)
    if not snippet_key:
        return None
    position = text_key.find(snippet_key)
    if position < 0:
        return None
    crossed: dict | None = None
    while position >= 0:
        start = text_offsets[position]
        end = text_offsets[position + len(snippet_key) - 1] + 1
        here = [found for (line_start, line_end, found) in spans
                if start < line_start and end > line_end]
        if not here:
            # A clean occurrence of these words exists. The reader is not refused.
            return None
        crossed = crossed or here[0]
        position = text_key.find(snippet_key, position + 1)
    return crossed


# 🔴 § 9.4. `scientist-a`'s wave-4 pattern, in its own words: "an assumption asserted with
# the confidence of a measurement, in a place too small to look at twice." Three instances in
# one wave — a PMID taken from an external search WHILE THE CORRECT IDENTIFIER SAT INSIDE THE
# OPEN ARTEFACT'S OWN ext-link MARKUP (29581896 for 29310447, a different paper); two
# field-density counts written from expectation, Zfra as 2 when it is 13 and Alzheimer as 36
# when it is 32, with a false sentence built on one; and phosphosite residues named from
# background knowledge when the article names one phosphosite and those residues appear
# nowhere in its prose. Two of the three were caught only because two blind auditors looked,
# and on most readings no auditor is ever run.
#
# THIS IS A WARN AND NEVER A BLOCK, and the reason is in the peer tool's own docstring: an
# identifier absent from the artefact is not thereby wrong. A manifest may legitimately name
# a corpus PMID whose provenance is obvious to a human. What the WARN says is the weaker and
# checkable thing — *nothing in the record says where this value came from, and it is not in
# the source*. THE DECLARATION IS THE POINT: a value that must be declared external is a
# value someone can challenge.

MIN_PROVENANCE_CHARS = 12
ISO_DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")

# A number standing next to a counting noun is a MEASUREMENT claim, which is the A12 class:
# a field-density count written from expectation. Identifiers are the peer tool's business;
# counts are checked here because a count is not identifier-shaped and its verifier is the
# command that produced it, never the artefact.
COUNT_CLAIM_RE = re.compile(
    r"\b(\d{1,6})\s+(?:\w+\s+){0,3}?"
    r"(mentions?|occurrences?|hits?|records?|manifests?|papers?|studies|instances?|times|"
    r"references?|sentences?|entries)\b",
    re.IGNORECASE,
)


# --- contradicting a persisted locator is its own act (Annex C.1, fourth R4 trigger) --------
#
# 🔴 THE NEAR-ERROR THIS GUARDS. On 2026-09-09 a reader working from a 667 px rendering began
# drafting a correction to a persisted locator that was exactly right (retrospective § 2.1); it
# was caught by the reader alone. Mirror REV-EXPOST-20260911-001 F2 then showed the gate this
# repository claimed for the act did not exist: `entries[0].proposition` reversed in place and
# `contradicts_locator: "yes"` (a string) passed --verify-artifacts --require-current-schema
# with 0 gaps, because this validator did not know the field. Now it does. A declaration is an
# object naming the prior manifest, its entry (or receipt) and what changed; a declared
# contradiction whose blind audit has not happened is a [DECLARED GAP] that blocks a complete
# receipt — that is the R4 floor, and a floor the writer does not enforce is prose. What this
# cannot see: a reader who overwrites a locator and declares nothing. That shape is a diff
# against history, and lives in `locator_contradiction_audit.py --history` / `--working-tree`.
CONTRADICTION_KEYS = ("manifest", "what_changed")
#: 🔴 `SUPPORTED` was missing until 2026-10-24, and the omission said something false about the
#: practice: that an audit only ever reports a defect. A blind audit mostly CLEARS the triple it
#: judges — 23 of 24 that day — and a cleared verdict must be recordable, because an auditor may
#: not write a manifest and an unstamped clearance leaves `auditors: 0`, so every consumer keeps
#: demanding the audit that already happened (14 stale AUDIT rows in the repurposing handoff).
#: Nothing enforced this set when the gap was found, so no record was rejected; the set is the
#: vocabulary the writers are told to use, and a vocabulary that cannot say "it held" is wrong.
CONTRADICTION_AUDIT_VERDICTS = {"CONFIRMED", "SUPPORTED", "OVERSHOOT", "UNDERSHOOT",
                                "UNSUPPORTED", "CORRECTED", "WITHDRAWN"}


def contradiction_audit_is_structured(audit: Any) -> bool:
    """The same test `locator_contradiction_audit._entry_audit_evidence` applies: an auditor
    count above zero, or a non-empty verdict list. One definition, imported nowhere twice."""
    if not isinstance(audit, dict):
        return False
    auditors = audit.get("auditors")
    verdicts = audit.get("verdicts")
    return (isinstance(auditors, int) and not isinstance(auditors, bool) and auditors > 0) \
        or (isinstance(verdicts, list) and bool(verdicts))


def _contradiction_errors(entry: dict, position: int, root: Path | None,
                          incomplete: list[str],
                          manifest_root: Path | None = None) -> list[str]:
    declared = entry.get("contradicts_locator")
    if declared is None:
        return []
    where = f"verbatim_locators.entries[{position}].contradicts_locator"
    if not isinstance(declared, dict):
        return [f"{where}: must be an object naming the prior locator — {{manifest, entry | "
                f"receipt, what_changed, audit}} — not {type(declared).__name__} "
                f"{str(declared)[:40]!r}. A contradiction nobody can point at is not declared"]
    errors: list[str] = []
    for key in CONTRADICTION_KEYS:
        if not str(declared.get(key) or "").strip():
            errors.append(f"{where}.{key}: required")
    has_entry = isinstance(declared.get("entry"), int) and not isinstance(declared.get("entry"), bool)
    has_receipt = bool(str(declared.get("receipt") or "").strip())
    if not (has_entry or has_receipt):
        errors.append(f"{where}: name the prior locator as `entry` (int index) or `receipt` (FTR-…)")
    if len(str(declared.get("what_changed") or "")) < MIN_REASON_CHARS and "what_changed" in declared:
        errors.append(f"{where}.what_changed: say what changed, in a sentence")
    prior = str(declared.get("manifest") or "")
    if root is not None and prior:
        # The prior manifest is repository content, not evidence: on a task branch it sits in
        # the branch workspace (`manifest_root`), while `root` may be the shared checkout that
        # holds only the gitignored evidence. Resolve beside the manifest first and fall back
        # to `root`; found on 2026-10-19 when 25 declared revisions of this branch's own
        # manifests were refused as 'not a file under the workspace'.
        prior_path = root / prior
        if manifest_root is not None and (manifest_root / prior).is_file():
            prior_path = manifest_root / prior
        if not prior_path.is_file():
            errors.append(f"{where}.manifest: {prior} is not a file under the workspace")
        elif has_entry:
            try:
                prior_entries = (json.loads(prior_path.read_text(encoding="utf-8"))
                                 .get("verbatim_locators") or {}).get("entries") or []
            except (OSError, ValueError, AttributeError):
                prior_entries = None
            if prior_entries is not None and not 0 <= declared["entry"] < len(prior_entries):
                errors.append(f"{where}.entry: {prior} has no entries[{declared['entry']}]")
    if not errors and not contradiction_audit_is_structured(declared.get("audit")):
        incomplete.append(
            f"[DECLARED GAP] {where}: the contradicted triple has no blind audit yet "
            "(`audit: {auditors, verdicts}`) — the fourth R4 trigger; run legend-locator-audit "
            "on the contradicted triples before this reading can be complete")
    return errors


def external_provenance_defect(value: Any) -> str | None:
    """What an `external_provenance` declaration is missing, or None when it is complete.

    A declaration must name the COMMAND OR INDEX that produced the value and the DATE it was
    produced. Both halves earn their place: without the source nobody can re-run it, and
    without the date nobody can tell whether it still holds — `scientist-c`'s C9 was exactly
    a group publication count carried forward from a measurement three weeks old.
    """
    if value is None:
        return "absent"
    if isinstance(value, dict):
        source = str(value.get("source") or value.get("command")
                     or value.get("index") or "").strip()
        date = str(value.get("date") or "").strip()
    else:
        text = str(value)
        found = ISO_DATE_RE.search(text)
        date = found.group(1) if found else ""
        source = ISO_DATE_RE.sub("", text).strip(" .,;·—-")
    if len(source) < MIN_PROVENANCE_CHARS:
        return "it names no command or index that produced the value"
    if not ISO_DATE_RE.fullmatch(date):
        return "it names no ISO date (YYYY-MM-DD) on which the value was produced"
    # Shape is not the calendar: `2026-13-45` matched the regex and passed until Mirror
    # REV-EXPOST-20260911-001 F6 (task MF-5). A date nobody can re-run a command on is no date.
    try:
        datetime.date.fromisoformat(date)
    except ValueError:
        return f"its date {date} is not on the calendar"
    return None


def provenance_warnings(manifest: dict, root: Path) -> list[str]:
    """WARN lines for identifiers and counts asserted in a proposition without provenance."""
    locators = manifest.get("verbatim_locators")
    if not isinstance(locators, dict):
        return []
    entries = locators.get("entries")
    if not isinstance(entries, list) or not entries:
        return []

    haystack, missing = provenance.artefact_haystack(manifest, root)
    if missing:
        # 🔴 UNMEASURABLE IS NOT CLEAN, AND IT IS NOT DIRTY EITHER. `files/` is gitignored by
        # design, so in most checkouts the evidence is absent; with an empty haystack EVERY
        # identifier is "not in the artefact" and this would report a corpus-wide provenance
        # crisis that is really an evidence-locality fact. The peer tool separates the two
        # rather than averaging them, and so does this.
        return [
            "verbatim_locators: identifier and count provenance NOT checked — "
            f"{len(missing)} declared artefact(s) absent from this workspace "
            f"({', '.join(sorted(missing)[:3])}"
            f"{', …' if len(missing) > 3 else ''}). An absent artefact is an "
            "evidence-locality fact, not a provenance failure of the reading"
        ]

    warnings: list[str] = []
    for position, entry in enumerate(entries):
        if not isinstance(entry, dict):
            continue
        proposition = str(entry.get("proposition", ""))
        if not proposition:
            continue
        declaration = entry.get("external_provenance")
        defect = external_provenance_defect(declaration)

        for identifier in sorted(provenance.identifiers(proposition)):
            if provenance.in_haystack(identifier, haystack):
                continue
            if provenance.claims_source_identity(proposition):
                # The peer tool's own hardest-won rule, preserved rather than overridden:
                # "this identifier IS a citation of the source" is adjudicated by the
                # ARTEFACT and by nothing else, so no declaration waives it. Written
                # naively that check would have missed the very error it was built for.
                warnings.append(
                    f"verbatim_locators.entries[{position}]: {identifier} is asserted as a "
                    "citation OF THE SOURCE and the source does not contain it. No "
                    "external_provenance declaration can settle this one — the artefact is "
                    "the authority on its own reference list. Look in the deposit's markup "
                    "before trusting a search result"
                )
                continue
            if provenance.declared(proposition):
                continue
            if defect is None:
                continue
            warnings.append(
                f"verbatim_locators.entries[{position}]: {identifier} occurs in no declared "
                f"artefact and its provenance is undeclared ({defect}). Either quote it from "
                "the source, or add external_provenance naming the command or index that "
                "produced it and the date"
            )

        for match in COUNT_CLAIM_RE.finditer(proposition):
            value = match.group(1)
            if defect is None:
                continue
            if re.search(r"(?<!\d)" + re.escape(value) + r"(?!\d)", haystack):
                # The number is in the bytes the reading was done on. Checkable, and the
                # A12 class is specifically a count that is NOT.
                continue
            warnings.append(
                f"verbatim_locators.entries[{position}]: the count \"{match.group(0)}\" is "
                f"asserted with no provenance ({defect}). A field-density count is produced "
                "by a command, so name it: external_provenance with the command and the "
                "date. Two counts written from expectation in one wave were wrong by 11 and "
                "by 4, and a false sentence was built on one of them"
            )
    return warnings


def _pointer_needle_errors(
    entry: dict, entries: list, target: int, position: int, relation: str
) -> list[str]:
    """Does a coupled relation address its target by CONTENT as well as by position?

    🔴 `contradicts: "entries[N]"` is a positional pointer into a reorderable array, and the
    three checks around it — the target exists, it is a text surface, it is not this one —
    cannot see a **slip**. Insert a locator above the target and the index silently resolves
    to a different sentence: every field still well formed, the pairing now wrong, the
    validator silent. That is the same shape as a name collision and a field collision, and
    it is the one this repository already knew how to prevent.

    The prevention was half-copied. `adjudications.json` never writes `entries[N]` alone: it
    writes it beside a **needle**, and `check_needles` asks two arithmetic questions — does
    the needle occur exactly once, and is it a fragment of the snippet of the locator it
    names. `contradicts` took the addressing grammar and left behind the half that makes the
    address safe.

    So the needle here answers the same two questions in this array's terms: the fragment must
    belong to the snippet the index resolves to, and to **no other entry's**, because a
    fragment that matches two entries does not identify one. If the index slips, the fragment
    stops being found where the index points, and the check says so.

    Folding to alphanumerics is the right strength: this asks whether the needle belongs to
    that locator, not whether the page says what the snippet says. The artifact answers that.
    """
    pointer, needle_field, _bare, verb = COUPLED_RELATIONS[relation]
    needle = str(entry.get(needle_field) or "").strip()
    prefix = f"verbatim_locators.entries[{position}].{needle_field}"
    if not needle:
        return [
            f"{prefix}: `{pointer}` is a position in a list that can be reordered, so it "
            f"must be accompanied by a fragment of the snippet it {verb}. Without it an "
            f"inserted locator silently redirects the relation at a different sentence, "
            f"and every other check still passes"
        ]
    key = _match_key(needle)
    if not key:
        return [f"{prefix}: the fragment carries no alphanumeric content to match on"]
    if key not in _match_key(str(entries[target].get("snippet", ""))):
        return [
            f"{prefix}: {needle!r} is not a fragment of the snippet of entries[{target}], "
            f"which is what `{pointer}` names. Either the index has slipped or the "
            f"fragment was taken from the wrong sentence"
        ]
    also = [index for index, other in enumerate(entries)
            if index != target and key in _match_key(str(other.get("snippet", "")))]
    if also:
        return [
            f"{prefix}: {needle!r} also occurs in entries{also}. A fragment that matches more "
            f"than one locator does not identify one, so it cannot protect the index it "
            f"accompanies — quote a longer or more distinctive span"
        ]
    return []


def dependency_screen_defects(block: Any) -> list[str]:
    """What is wrong with a `retraction_check.dependencies` block, or [] when nothing is.

    The vocabulary is `dependency_integrity.py`'s own, imported and never respelled: a
    second copy of the verdict set is how a class gets collapsed. Three things this refuses
    that a looser shape check would let through, each measured in the 2026-09-09 sweep:
    a clean verdict over zero screened references (the screen that returned CLEAN without
    screening anything); an unscreenable class summed into the screened count (UNSCREENABLE
    is never clean); and a flagged dependency whose relation to this paper is the emitted
    placeholder — the one field the tool cannot fill, because it is a reading act.
    """
    prefix = "retraction_check.dependencies"
    if not isinstance(block, dict):
        return [f"{prefix}: must be an object — paste the output of "
                f"`dependency_integrity.py screen --pmid <PMID> --manifest-block`"]
    errors: list[str] = []
    verdict = str(block.get("paper_verdict", "")).strip()
    known = (dependency_screen.INTEGRITY_FLAGS | dependency_screen.UNSCREENABLE
             | {dependency_screen.V_CLEAN})
    if verdict not in known:
        errors.append(f"{prefix}.paper_verdict: must be one of {sorted(known)}")
    screened = block.get("screened")
    if not isinstance(screened, bool):
        errors.append(f"{prefix}.screened: must be true or false")
    counts = {}
    for key in ("references_declared", "references_screened"):
        value = block.get(key)
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            errors.append(f"{prefix}.{key}: must be a non-negative integer")
        else:
            counts[key] = value
    unscreenable = block.get("unscreenable")
    if not isinstance(unscreenable, dict):
        errors.append(f"{prefix}.unscreenable: must be an object of {{class: count}} — "
                      f"an empty object when nothing was unscreenable")
        unscreenable = {}
    for klass, count in unscreenable.items():
        if klass not in dependency_screen.UNSCREENABLE:
            errors.append(f"{prefix}.unscreenable: {klass!r} is not an unscreenable class "
                          f"({sorted(dependency_screen.UNSCREENABLE)})")
        if not isinstance(count, int) or isinstance(count, bool) or count < 0:
            errors.append(f"{prefix}.unscreenable[{klass!r}]: must be a non-negative integer")
    if len(counts) == 2 and all(isinstance(c, int) for c in unscreenable.values()):
        if counts["references_screened"] + sum(unscreenable.values()) \
                != counts["references_declared"]:
            errors.append(
                f"{prefix}: references_screened ({counts['references_screened']}) + "
                f"unscreenable ({sum(unscreenable.values())}) must equal "
                f"references_declared ({counts['references_declared']}) — an unscreenable "
                f"reference is neither screened nor clean, and it does not disappear")
    flagged = block.get("flagged")
    if not isinstance(flagged, list):
        errors.append(f"{prefix}.flagged: must be a list — empty when nothing is flagged")
        flagged = []
    natures = {n.lower() for n in dependency_screen._NATURE_MAP} | {""}
    for position, entry in enumerate(flagged):
        where = f"{prefix}.flagged[{position}]"
        if not isinstance(entry, dict):
            errors.append(f"{where}: must be an object")
            continue
        if not dependency_screen.normalise_doi(entry.get("doi")):
            errors.append(f"{where}.doi: a flagged dependency is identified by its DOI")
        nature = str(entry.get("nature", "")).strip()
        if nature.lower() not in natures:
            errors.append(f"{where}.nature: must be one of the snapshot's RetractionNature "
                          f"values, verbatim — never a merged class")
        expected = dependency_screen.classify_nature(nature)
        if entry.get("verdict") != expected:
            errors.append(f"{where}.verdict: {entry.get('verdict')!r} does not follow from "
                          f"nature {nature!r} (expected {expected}) — Retraction, Expression "
                          f"of concern, Correction and Reinstatement are never collapsed")
        if expected not in dependency_screen.INTEGRITY_FLAGS:
            errors.append(f"{where}: a {nature or 'blank'} row is not an integrity flag and "
                          f"belongs under `noted`, not `flagged`")
        relation = str(entry.get("citing_relation", "")).strip()
        if relation == dependency_screen.CITING_RELATION_PLACEHOLDER \
                or len(relation) < MIN_REASON_CHARS:
            errors.append(f"{where}.citing_relation: state how THIS paper depends on the "
                          f"flagged one (reagent, method, data, citation only) in at least "
                          f"{MIN_REASON_CHARS} characters — the tool emits a placeholder "
                          f"because this is a reading act, and the placeholder is refused")
    if verdict == dependency_screen.V_CLEAN:
        if screened is not True:
            errors.append(f"{prefix}: SCREENED_CLEAN with screened=false is a contradiction")
        if counts.get("references_screened", 0) == 0:
            errors.append(f"{prefix}: SCREENED_CLEAN over 0 screened references — a screen "
                          f"that looked at nothing is UNSCREENABLE, not clean")
        if flagged:
            errors.append(f"{prefix}: SCREENED_CLEAN with a non-empty flagged list")
    if verdict in dependency_screen.UNSCREENABLE and screened is True:
        errors.append(f"{prefix}: an UNSCREENABLE verdict cannot carry screened=true")
    if verdict in dependency_screen.INTEGRITY_FLAGS and not flagged:
        errors.append(f"{prefix}: a FLAGGED verdict with an empty flagged list")
    snapshot = block.get("snapshot")
    if not isinstance(snapshot, dict) or not ISO_DATE_RE.fullmatch(
            str(snapshot.get("date", ""))):
        errors.append(f"{prefix}.snapshot.date: the Retraction Watch snapshot date "
                      f"(YYYY-MM-DD) — a screen is only as current as its snapshot")
    return errors


def acquisition_recipe_defects(
    recipe: Any, *, declared_sha256: str, own_path: str, declared_paths: set[str]
) -> list[str]:
    """What is wrong with an artefact's `acquisition_recipe`, or [] when nothing is.

    The recipe is the derivation the census P2 asks for, published where the bytes cannot
    be: resolved URL, HTTP method, the cascade tier that won, the User-Agent policy, the
    date — or, for a DERIVED artefact, the source artefact and the extractor WITH ITS
    VERSION, because receipts in this repository were written under PyMuPDF 1.26.5 and a
    replay under 1.28.2 may not reproduce a declared SHA-256. The digest of the result is
    the entry's own `sha256`; a recipe may repeat it as `result_sha256`, and then it must
    agree, because a recipe whose result differs from the artefact's digest is a recipe
    for a different artefact.

    `{"no_recipe": "<reason>"}` is accepted as an explicit statement that no route can be
    shown — it is still counted as a gap, but a named one.
    """
    prefix = f"source_artifacts[{own_path}].acquisition_recipe"
    if not isinstance(recipe, dict):
        return [f"{prefix}: must be an object"]
    if "no_recipe" in recipe:
        reason = str(recipe.get("no_recipe", "")).strip()
        if len(reason) < MIN_REASON_CHARS:
            return [f"{prefix}.no_recipe: say why no route can be shown, in at least "
                    f"{MIN_REASON_CHARS} characters"]
        return []
    errors: list[str] = []
    derived = recipe.get("derived", False)
    if not isinstance(derived, bool):
        errors.append(f"{prefix}.derived: must be true or false")
        derived = False
    if derived:
        source = str(recipe.get("derived_from", "")).strip()
        if not source or source == own_path or source not in declared_paths:
            errors.append(f"{prefix}.derived_from: must name ANOTHER artefact declared in "
                          f"this manifest's source_artifacts — the bytes it was derived from")
        extractor = recipe.get("extractor")
        if not isinstance(extractor, dict):
            errors.append(f"{prefix}.extractor: a derived artefact names its extractor as "
                          f"{{name, version, call}}")
        else:
            for key in ("name", "version", "call"):
                if not str(extractor.get(key, "")).strip():
                    errors.append(f"{prefix}.extractor.{key}: required — a replay under a "
                                  f"different extractor version is EXTRACTOR_DRIFT, and drift "
                                  f"cannot be named without the version it drifted from")
    else:
        url = str(recipe.get("resolved_url", "")).strip()
        if not RECIPE_URL_RE.fullmatch(url):
            errors.append(f"{prefix}.resolved_url: an http(s) URL with no whitespace and no "
                          f"'@' — a recipe never carries an email address to an endpoint")
        if str(recipe.get("http_method", "")).strip() not in HTTP_METHODS:
            errors.append(f"{prefix}.http_method: must be one of {sorted(HTTP_METHODS)}")
        if len(str(recipe.get("tier", "")).strip()) < 3:
            errors.append(f"{prefix}.tier: name the cascade tier that won")
        if str(recipe.get("user_agent_policy", "")).strip() not in UA_POLICIES:
            errors.append(f"{prefix}.user_agent_policy: must be one of {sorted(UA_POLICIES)} "
                          f"— PMC served a reCAPTCHA to browser-like agents and nothing to "
                          f"none, so the policy is part of the route")
    if not ISO_DATE_RE.fullmatch(str(recipe.get("acquired_on", ""))):
        errors.append(f"{prefix}.acquired_on: YYYY-MM-DD")
    result = recipe.get("result_sha256")
    if result is not None and str(result) != declared_sha256:
        errors.append(f"{prefix}.result_sha256: differs from the entry's sha256 — this "
                      f"recipe describes a different artefact")
    return errors


ADJUDICATION_DIR = "page_adjudications"
ADJUDICATION_RECIPE = "adjudications.json"


def _adjudication_recipe_errors(
    root: Path, relative: str, digest: str, prefix: str
) -> list[str]:
    """A page adjudication is absent BY POLICY, so absence is not the question to ask.

    🔴 Two tools encoded two policies and the generalist was the one that was wrong. Rule 5e
    says a crop proving what an author printed *is* a reproduction of what the author printed,
    so the state ships **the derivation and never the derived**: source digest, page, rectangle
    in PDF points, dpi and the SHA-256 of the image, in an `adjudications.json` beside the
    reading. `regenerate_adjudications.py` turns that back into the identical bytes from a
    reader's own copy.

    Meanwhile `--verify-artifacts` looked for the file on disk and called its absence a defect
    — so `PMID 21212533` was unvalidatable anywhere while its own recipe reported
    *«11 adjudication artifacts regenerate to their declared digest, and 8 locators resolve to
    a span inside the crop that shows them»*. The manifest was right, the recipe was right, and
    the check between them was asking a question the policy had already answered.

    What this function does and does not certify, because the difference matters:

    - it verifies that the recipe **declares this artifact with this digest**, which is the
      only half a validator holding no source PDF can honestly check;
    - it does **not** verify that the recipe regenerates. That needs the article, and it is
      `regenerate_adjudications.py`'s job — run separately, with its own suite in the release
      battery. Delegation, not a waiver: the byte check moves to the tool that can perform it,
      and neither tool is left asserting something it cannot see.

    🔴 And the delegation stops exactly there, because half of that tool WAS an echo of this
    one. `regenerate_adjudications.py` imported `crop_contains_span` FROM this module, so its
    verdict *«the locators resolve to a span inside the crop»* was produced by the same code a
    validator would be trusting it to corroborate — a defect in the matching would have been
    invisible to the check built to confirm it. Only the DIGEST was genuinely independent: it
    renders the page with `fitz`, crops, hashes and compares, and that path touches nothing
    here.

    Closed 2026-08-11. `regenerate_adjudications.span_is_fully_shown` answers the same
    question in a different arithmetic — clip the span to the crop, require the clipped area
    to equal the span's area — rather than copying four comparisons, which would have been an
    echo spelled differently. The two are compared against each other over a dense grid of
    boundary cases in `test_regenerate_adjudications.py`, so a future edit to one and not the
    other fails rather than passes quietly.

    `_match_key` is still shared, and deliberately: it decides whether a needle is a fragment
    of the snippet it names, which is a question about THIS module's own bookkeeping, not a
    corroboration of it.

    So this function still delegates artifact identity and nothing else. Span containment
    stays here as well, now genuinely checked twice instead of once.

    Anything outside `page_adjudications/` is untouched: a missing artifact is still a BLOCK.
    """
    parts = Path(relative).parts
    if ADJUDICATION_DIR not in parts:
        return [f"{prefix}.path: artifact does not exist: {relative}"]
    recipe = root / Path(*parts[: parts.index(ADJUDICATION_DIR) + 2]) / ADJUDICATION_RECIPE
    if not recipe.is_file():
        return [f"{prefix}.path: {relative} is absent and no {ADJUDICATION_RECIPE} sits beside "
                f"it. A page adjudication is published as a recipe; without one there is "
                f"neither the image nor the means to rebuild it"]
    try:
        entries = json.loads(recipe.read_text(encoding="utf-8")).get("artifacts", [])
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{prefix}.path: {recipe.name} cannot be read ({exc})"]
    name = Path(relative).name
    declared = [entry for entry in entries if Path(str(entry.get("file", ""))).name == name]
    if not declared:
        return [f"{prefix}.path: {name} is absent from disk and its {ADJUDICATION_RECIPE} does "
                f"not declare it either, so nothing can rebuild it"]
    recorded = str(declared[0].get("sha256", ""))
    if recorded != digest:
        return [f"{prefix}.sha256: the manifest and {ADJUDICATION_RECIPE} disagree on "
                f"{name} — manifest {digest[:12]}…, recipe {recorded[:12]}…"]
    return []


def _safe_repo_path(root: Path, relative: str) -> Path:
    candidate = (root / relative).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError as exc:
        raise ValueError("artifact path escapes the workspace") from exc
    return candidate


def validate(
    manifest: Any,
    *,
    root: Path | None = None,
    verify_artifacts: bool = False,
    require_current_schema: bool = False,
    disease: str = "wwox",
    queue_root: Path | None = None,
    warnings: list[str] | None = None,
    ratchets: list[str] | None = None,
) -> tuple[list[str], list[str]]:
    """Return (errors, incomplete_steps).

    `ratchets` is a second optional sink, for the two optional slots whose absence is a
    non-blocking ratchet category (`acquisition_recipe`, `retraction_check.dependencies`):
    distinct from `incomplete`, which the strict receipt writer treats as blocking.

    `queue_root` is the workspace holding `full_text_queue_current.md`. It is separate from
    `root` because `root` may be an *artifact* workspace: a branch can carry the manifest
    while copyright-controlled evidence stays in the shared checkout's gitignored `files/`.
    The queue is repository content, never evidence, so it is looked up beside the manifest.

    `warnings` is an optional sink rather than a third return value, and deliberately so:
    `validate` has callers outside this module (`session_self_eval.py`) and inside its own
    suite, and widening the tuple would make every one of them a site that must be edited
    before a single warning could be emitted. A caller that wants warnings passes a list; a
    caller that does not is unaffected and sees exactly the behaviour it saw before.
    """
    errors: list[str] = []
    incomplete: list[str] = []
    if not isinstance(manifest, dict):
        return ["manifest must be a JSON object"], []

    schema_version = manifest.get("schema_version", 1)
    if not isinstance(schema_version, int) or schema_version < 1:
        errors.append("schema_version: must be a positive integer")
        schema_version = 1
    if schema_version > CURRENT_SCHEMA_VERSION:
        errors.append(
            f"schema_version: {schema_version} is newer than validator version "
            f"{CURRENT_SCHEMA_VERSION}")
    if require_current_schema and schema_version != CURRENT_SCHEMA_VERSION:
        errors.append(
            f"schema_version: new complete reads require {CURRENT_SCHEMA_VERSION}; "
            f"found {schema_version}")
    if verify_artifacts and root is None:
        errors.append("artifact verification requires a workspace root")

    for key in ("pmid", "receipt", "landing", "skills_considered", *SECTIONS):
        if key not in manifest:
            errors.append(f"missing required key: {key}")
    if errors:
        return errors, incomplete

    if not isinstance(manifest["landing"], list) or not manifest["landing"]:
        errors.append("landing: must list at least one record ID the reading produced")

    skills = manifest["skills_considered"]
    if not isinstance(skills, list) or not skills:
        errors.append("skills_considered: must be a non-empty list")
    else:
        for entry in skills:
            if not isinstance(entry, dict) or "skill" not in entry or "used" not in entry:
                errors.append("skills_considered: each entry needs 'skill' and 'used'")
                continue
            if not entry["used"]:
                reason = str(entry.get("reason", "")).strip()
                if len(reason) < MIN_REASON_CHARS:
                    errors.append(
                        f"skills_considered: declining '{entry['skill']}' needs a reason of "
                        f"at least {MIN_REASON_CHARS} characters"
                    )

    group = manifest["group_assessment"]
    if not _waived(group, "group_assessment", errors):
        for field in ("total_publications", "publications_on_gene"):
            if not isinstance(group.get(field), int):
                errors.append(f"group_assessment.{field}: must be an integer count")
        if not str(group.get("weighting", "")).strip():
            errors.append(
                "group_assessment.weighting: state how group experience reweights the "
                "observation versus the interpretation — they are not the same weight"
            )
        # Counting a group's papers says nothing about what KIND of evidence it can produce.
        # A descriptive cohort and a wet-lab mechanism are not the same support for the same
        # claim, and "primary for the gene" is not "primary for the disease": on 2026-07-26 a
        # co-author was the founder of the WWOX field and no group on the paper worked on the
        # disease. Both distinctions were available in the Methods and neither was recorded.
        research_type = str(group.get("research_type", "")).strip()
        if research_type not in RESEARCH_TYPES:
            errors.append(
                "group_assessment.research_type: classify the evidence the group can actually "
                f"produce — one of {sorted(RESEARCH_TYPES)} — inferred from the Methods, not "
                "from the journal"
            )
        if not isinstance(group.get("is_primary_group_for_disease"), bool):
            errors.append(
                "group_assessment.is_primary_group_for_disease: must be a boolean, and it is "
                "NOT the same question as being primary for the gene — record both"
            )

    density = manifest["field_density"]
    if not _waived(density, "field_density", errors):
        queries = density.get("queries")
        if not isinstance(queries, list) or not queries:
            errors.append("field_density.queries: at least one measured query is required")
        else:
            for query in queries:
                if not isinstance(query, dict) or not isinstance(query.get("count"), int):
                    errors.append("field_density.queries: each entry needs 'query' and integer 'count'")

    hop = manifest["multihop"]
    if not _waived(hop, "multihop", errors):
        refs = hop.get("gene_direct_refs_in_source")
        if not isinstance(refs, list):
            errors.append("multihop.gene_direct_refs_in_source: must be a list (empty is allowed)")
        else:
            resolved = hop.get("resolved") or []
            queued = hop.get("queued") or []
            if refs and not resolved and not queued:
                errors.append(
                    "multihop: the source cites gene-direct references that were neither "
                    "resolved nor queued — that is unrecorded reading debt"
                )
            if refs and not resolved:
                incomplete.append("multihop: references queued but not resolved")
        # Multi-hop starts at the reference list, so not enumerating it is not a small
        # omission: on 2026-07-26 a `complete_fulltext_read` never listed its 28 references,
        # and the list held a paper that qualified the reading's own inferences. An integer is
        # cheap to state and hard to fake, which is the whole point of a required slot.
        counted = hop.get("references_enumerated")
        if not isinstance(counted, int) or counted < 0:
            errors.append(
                "multihop.references_enumerated: state how many references the source's "
                "reference list actually holds (0 only if it genuinely has none) — multi-hop "
                "starts there, and declaring debt is not the same as enumerating it"
            )

        # 🔴 A queued hop names a queue entry, and until 2026-09-10 nothing asked whether
        # that entry exists or has anything to do with this paper. A draft manifest for
        # PMID 18674750 named `FT-072`–`FT-075` — four live entries about four unrelated
        # papers — and passed STRICT. It was caught by the reader's own grep of the queue
        # AFTER the gate had gone green, which is the definition of a gap in the gate.
        # See `manifest_queue_id_crosscheck` for what the two questions are and are not.
        queue_lookup_root = queue_root if queue_root is not None else root
        queue_entries = (
            queue_ids.load_queue(queue_lookup_root, disease)
            if queue_lookup_root is not None else None
        )
        if queue_entries is not None:
            errors.extend(queue_ids.errors_for(manifest, queue_entries))
        else:
            # 🔴 NOT SILENCE. The queue is absent from this workspace, so the addresses
            # cannot be resolved — and an unresolvable address is exactly the state this
            # check exists to refuse. Blocking here would refuse every manifest validated
            # against a bare workspace, so the honest record is a declared gap: the reader
            # is told which identifiers went unchecked and why, rather than being handed a
            # PASS that quietly means "not asked".
            addressed = sorted({
                identifier
                for item in (hop.get("queued") or [])
                if isinstance(item, dict)
                for identifier in queue_ids.referenced_ids(item.get("queue"))
            })
            if addressed:
                incomplete.append(
                    "multihop.queued: no full_text_queue_current.md in this workspace, so "
                    f"{len(addressed)} queue identifier(s) were NOT checked against it "
                    f"({', '.join(addressed)}) — neither that they resolve nor that they "
                    "name this paper"
                )

    cross = manifest["corpus_crossquery"]
    if not _waived(cross, "corpus_crossquery", errors):
        if not isinstance(cross.get("hits"), int):
            errors.append("corpus_crossquery.hits: must be an integer")
        if not str(cross.get("query", "")).strip():
            errors.append("corpus_crossquery.query: name what was asked of the existing corpus")

    artifacts: dict[str, dict[str, str]] = {}
    text_cache: dict[str, tuple[str, str]] = {}
    # One detector run per derived text surface, however many locators quote it.
    intrusion_cache: dict[str, list[tuple[int, int, dict]]] = {}
    if schema_version >= 2:
        declared_artifacts = manifest.get("source_artifacts")
        if not isinstance(declared_artifacts, list) or not declared_artifacts:
            errors.append(
                "source_artifacts: schema v2 requires at least one fingerprinted full-text "
                "or visual artifact")
        else:
            for position, artifact in enumerate(declared_artifacts, 1):
                prefix = f"source_artifacts[{position}]"
                if not isinstance(artifact, dict):
                    errors.append(f"{prefix}: must be an object")
                    continue
                path_value = str(artifact.get("path", "")).strip()
                digest = str(artifact.get("sha256", "")).strip()
                kind = str(artifact.get("kind", "")).strip()
                if not path_value:
                    errors.append(f"{prefix}.path: must be a repository-relative path")
                    continue
                if path_value in artifacts:
                    errors.append(f"{prefix}.path: duplicate artifact {path_value}")
                objection = firewall.corpus_objection(path_value, root)
                if objection:
                    errors.append(f"{prefix}.path: {objection} — a bibliographic corpus is "
                                  "not evidence")
                if not SHA256_RE.fullmatch(digest):
                    errors.append(f"{prefix}.sha256: lowercase SHA-256 required")
                if kind not in ARTIFACT_KINDS:
                    errors.append(f"{prefix}.kind: must be one of {sorted(ARTIFACT_KINDS)}")
                artifacts[path_value] = {"sha256": digest, "kind": kind}
                if verify_artifacts and root is not None:
                    try:
                        resolved = _safe_repo_path(root, path_value)
                    except ValueError as exc:
                        errors.append(f"{prefix}.path: {exc}")
                        continue
                    if not resolved.is_file():
                        errors.extend(_adjudication_recipe_errors(
                            root, path_value, digest, prefix))
                    elif SHA256_RE.fullmatch(digest):
                        actual = hashlib.sha256(resolved.read_bytes()).hexdigest()
                        if actual != digest:
                            errors.append(
                                f"{prefix}.sha256: fingerprint mismatch for {path_value}")

            # Census P2: the recipe is checked after the loop because a derived artefact
            # names its source by path, and the source may be declared after it.
            with_recipe = without_recipe = named_no_recipe = 0
            for artifact in declared_artifacts:
                if not isinstance(artifact, dict) or not str(artifact.get("path", "")).strip():
                    continue
                recipe = artifact.get("acquisition_recipe")
                if recipe is None:
                    without_recipe += 1
                    continue
                defects = acquisition_recipe_defects(
                    recipe, declared_sha256=str(artifact.get("sha256", "")).strip(),
                    own_path=str(artifact.get("path")).strip(), declared_paths=set(artifacts))
                errors.extend(defects)
                if isinstance(recipe, dict) and "no_recipe" in recipe:
                    named_no_recipe += 1
                else:
                    with_recipe += 1
            if (without_recipe or named_no_recipe) and ratchets is not None:
                total = with_recipe + without_recipe + named_no_recipe
                ratchets.append(
                    f"{RECIPE_GAP} on {without_recipe + named_no_recipe} of {total} artefact(s)"
                    f" ({named_no_recipe} with a stated no_recipe reason) — the derivation "
                    f"is not versioned, so a fresh checkout cannot re-acquire them without a "
                    f"human; new reads declare it (fulltext_read_receipt.md § Acquisition "
                    f"recipes), history is not rewritten")

        # 🔴 Font-encoding screen, scoped as narrowly as the hazard actually is.
        #
        # A PDF whose fonts carry no `ToUnicode` cannot be trusted to spell what its page
        # prints. That alone is not a reason to refuse a manifest: `PMID27308504` declares such
        # a PDF as `article_binary` beside a PMC XML, and its complete read is anchored to the
        # XML — the 5d discipline already routed around the file. Blocking there would punish
        # the correct practice.
        #
        # The hazard is a derived `.txt` text surface, which is the one way that false text can
        # carry a quote: `_artifact_text` refuses `.pdf` for a text kind, so a PDF cannot be a
        # text surface itself, and the half it cannot see is how a `.txt` was produced. When a
        # manifest declares both, the quotes may be resting on the lie and the manifest is
        # refused — refused, never normalised, exactly like the C0 and printable screens.
        if schema_version >= 2 and verify_artifacts and root is not None:
            derived_text = [path for path, meta in artifacts.items()
                            if meta.get("kind") in DERIVED_TEXT_KINDS
                            and path.lower().endswith(".txt")]
            if derived_text:
                for path_value, meta in artifacts.items():
                    if not path_value.lower().endswith(".pdf"):
                        continue
                    try:
                        resolved = _safe_repo_path(root, path_value)
                    except ValueError:
                        continue
                    if not resolved.is_file():
                        continue
                    verdict, detail = font_encoding_verdict(resolved)
                    if verdict == "UNTRUSTWORTHY":
                        errors.append(
                            f"source_artifacts: {detail} This manifest also declares a derived "
                            f"text surface ({', '.join(sorted(derived_text))}), so its quotes "
                            f"may rest on that false declaration. Re-derive from a structured "
                            f"surface or anchor the affected locators to the rendered page")

    # A receipt attests that a document was read in full. It does not attest which sentence
    # supports which statement, and those are different facts. On 2026-08-04 an export to an
    # external knowledge base found that **no verbatim locator existed anywhere in the
    # canonical state**, across every complete read in the ledger: fourteen had to be
    # retro-extracted from two already-read papers, with targeted receipts, because the
    # reading had recorded conclusions and not quotations. Capturing the sentence while the
    # document is open costs seconds; recovering it later costs the reading again.
    locators = manifest["verbatim_locators"]
    if not _waived(locators, "verbatim_locators", errors):
        entries = locators.get("entries")
        if not isinstance(entries, list) or not entries:
            errors.append(
                "verbatim_locators.entries: record at least one verbatim quote with the "
                "proposition it supports — or waive the section with an argument if the "
                "reading supports no proposition at all"
            )
        else:
            # 🔴 ZERO-BASED, changed 2026-08-10, and the discrepancy it removes was documented
            # as harmless for weeks. It was not. This loop counted from ONE while `contradicts`
            # and `adjudications.json` count from zero, so a SINGLE error line could carry two
            # `entries[N]` with opposite meanings — the notation collision inside the message
            # whose job is to disambiguate.
            #
            # It cost twice in one evening. Five needles on three branches would each have been
            # attached to the wrong locator by anyone who trusted the printed index; they were
            # right only because they were derived from the JSON. And a peer reading
            # `entries[1].abstract_snippet` went to entry 1, which has no such field, while the
            # defect was in entry 0.
            #
            # Zero wins because the published formats already use it: `adjudications.json`
            # writes `entries[N]` counting from zero and `regenerate_adjudications.py` indexes
            # the list directly. A reader copies the reference grammar, not the diagnostic
            # text, so the diagnostic is what moves.
            for position, entry in enumerate(entries):
                if not isinstance(entry, dict):
                    errors.append(f"verbatim_locators.entries[{position}]: must be an object")
                    continue
                if not str(entry.get("proposition", "")).strip():
                    errors.append(
                        f"verbatim_locators.entries[{position}].proposition: name what this "
                        "quote is evidence FOR — a quote with no proposition is decoration"
                    )
                snippet = str(entry.get("snippet", "")).strip()
                if len(snippet) < MIN_SNIPPET_CHARS:
                    errors.append(
                        f"verbatim_locators.entries[{position}].snippet: quote the source "
                        f"verbatim, at least {MIN_SNIPPET_CHARS} characters"
                    )
                if not str(entry.get("anchor", "")).strip():
                    errors.append(
                        f"verbatim_locators.entries[{position}].anchor: state where in the "
                        "source it is — section, figure or table. A quote nobody can find "
                        "again is not verifiable"
                    )
                if firewall.names_a_corpus(str(entry.get("anchor", ""))) or \
                        firewall.names_a_corpus(str(entry.get("artifact", ""))):
                    errors.append(
                        f"verbatim_locators.entries[{position}]: anchored to a bibliographic "
                        "corpus. An export of abstracts is not a document; anchor into the "
                        "paper — section, figure or table")
                surface = entry.get("surface")
                if schema_version >= 2 and surface is None:
                    errors.append(
                        f"verbatim_locators.entries[{position}].surface: required by schema v2")
                elif surface is not None and surface not in LOCATOR_SURFACES:
                    errors.append(
                        f"verbatim_locators.entries[{position}].surface: must be one of "
                        f"{sorted(LOCATOR_SURFACES)}")
                if schema_version >= 2 and surface == "abstract":
                    errors.append(
                        f"verbatim_locators.entries[{position}].surface: abstract material may "
                        "be recorded as triage context, but cannot be an evidentiary locator "
                        "for a complete read")

                # `panel_text_relation` is OPTIONAL here on purpose. Whether a manifest is
                # allowed to omit it is a question about the corpus — which readings predate
                # the field — and this function sees one manifest with no way to know that.
                # The coverage obligation therefore lives in `growth_anchors.py`, where the
                # grandfathered set is recorded and a NEW omission shows up as a new member of
                # a ratcheted list. What is checkable from inside a single manifest is checked
                # here, and fails closed: the value, and the pointer the contradiction owes.
                relation = entry.get("panel_text_relation")
                if relation is not None and relation not in PANEL_TEXT_RELATIONS:
                    errors.append(
                        f"verbatim_locators.entries[{position}].panel_text_relation: must be "
                        f"one of {sorted(PANEL_TEXT_RELATIONS)}")
                elif relation == TEXT_NOT_CONSULTED:
                    if surface != "figure":
                        errors.append(
                            f"verbatim_locators.entries[{position}].panel_text_relation: "
                            f"`{TEXT_NOT_CONSULTED}` is a panel read without the text, so it "
                            "needs `surface: figure`")
                    elif warnings is not None:
                        warnings.append(
                            f"verbatim_locators.entries[{position}].panel_text_relation: "
                            f"`{TEXT_NOT_CONSULTED}`; compare the panel with the text and "
                            "record the relation")
                # Both coupled relations are checked by one block, because they differ only in
                # the words: each asserts something about another locator, so each must name
                # it, and each owes the same needle for the same reason. Two copies of this
                # would be the fourth-site failure in the module that documents it.
                coupled = COUPLED_RELATIONS.get(str(relation))
                pointer_field = coupled[0] if coupled else None
                pointed = entry.get(pointer_field) if coupled else None
                if coupled:
                    _pointer, _needle_field, bare, verb = coupled
                    match = POINTER_RE.match(str(pointed or ""))
                    if match is None:
                        errors.append(
                            f"verbatim_locators.entries[{position}].{pointer_field}: "
                            f"`{relation}` asserts something about another locator, so it "
                            "must name it as `entries[N]`. Unpointed, the claim is prose in a "
                            "JSON field: no reader can tell which sentence it bears on and no "
                            "command can check it")
                    else:
                        # 🔴 ZERO-BASED, and that is a deliberate choice between two
                        # conventions this repository already uses for the same thing.
                        # `adjudications.json` refers to locators as `entries[N]` counting from
                        # zero, and `regenerate_adjudications.py` indexes the list directly.
                        # The error messages in THIS function count from one. A reader will
                        # copy the reference grammar, not the diagnostic text, so `contradicts`
                        # follows the recipe files. The mismatch is real and is worth removing
                        # at the next touch of the message strings; it is not worth a rename of
                        # a published recipe format today.
                        target = int(match.group(1))
                        # Both sides are zero-based now; the `- 1` this used to carry was the
                        # only place the two conventions were reconciled, silently.
                        if target == position:
                            errors.append(
                                f"verbatim_locators.entries[{position}].{pointer_field}: a "
                                f"locator cannot {bare} itself")
                        elif target >= len(entries):
                            errors.append(
                                f"verbatim_locators.entries[{position}].{pointer_field}: no "
                                f"entries[{target}] in this manifest")
                        elif entries[target].get("surface") not in POINTER_TARGET_SURFACES:
                            errors.append(
                                f"verbatim_locators.entries[{position}].{pointer_field}: "
                                f"entries[{target}] is not a text surface. What a panel "
                                f"{verb} is something the text said; pointing at another "
                                "panel records a relation between images, which is a "
                                "different finding and needs its own words")
                        else:
                            errors.extend(_pointer_needle_errors(
                                entry, entries, target, position, str(relation)))
                            if warnings is not None:
                                for field, mine, theirs in context_discordance(
                                        entry.get("experimental_context"),
                                        entries[target].get("experimental_context")):
                                    warnings.append(
                                        f"verbatim_locators.entries[{position}]."
                                        f"experimental_context.{field}: this `{relation}` joins "
                                        f"two locators measured in different systems — "
                                        f"entries[{position}] declares {mine!r}, "
                                        f"entries[{target}] declares {theirs!r}. A relation "
                                        "across systems may be the finding; say so in the "
                                        "proposition, or the reading is asserting a bridge the "
                                        "sources do not share (retrospective A9: a committed "
                                        "Fig 6 -> Fig 5 bridge across NIH 3T3 and SAOS-2, "
                                        "withdrawn in full by a blind audit)")
                for field in sorted(POINTER_FIELDS | NEEDLE_FIELDS):
                    if entry.get(field) is None:
                        continue
                    owner = next(name for name, spec in COUPLED_RELATIONS.items()
                                 if field in spec[:2])
                    if relation != owner:
                        errors.append(
                            f"verbatim_locators.entries[{position}].{field}: only a "
                            f"`{owner}` locator may carry one")

                errors.extend(_contradiction_errors(entry, position, root, incomplete,
                                                    manifest_root=queue_root))

                declared_context = entry.get("experimental_context")
                if declared_context is not None:
                    defect = experimental_context_defect(declared_context)
                    if defect:
                        errors.append(
                            f"verbatim_locators.entries[{position}].experimental_context: "
                            f"{defect}")

                artifact_values = entry.get("artifact")
                if isinstance(artifact_values, str):
                    artifact_paths = [artifact_values]
                elif isinstance(artifact_values, list) and all(
                    isinstance(item, str) and item.strip() for item in artifact_values
                ):
                    artifact_paths = artifact_values
                else:
                    artifact_paths = []
                if schema_version >= 2 and not artifact_paths:
                    errors.append(
                        f"verbatim_locators.entries[{position}].artifact: required by schema v2")
                unknown = [path for path in artifact_paths if path not in artifacts]
                if schema_version >= 2 and unknown:
                    errors.append(
                        f"verbatim_locators.entries[{position}].artifact: not declared in "
                        f"source_artifacts: {unknown}")

                if (
                    verify_artifacts and root is not None and schema_version >= 2
                    and surface in TEXT_SURFACES and snippet and artifact_paths and not unknown
                ):
                    matched = False
                    matched_path: str | None = None
                    verification_failures: list[str] = []
                    for artifact_path in artifact_paths:
                        metadata = artifacts[artifact_path]
                        try:
                            resolved = _safe_repo_path(root, artifact_path)
                            if artifact_path not in text_cache:
                                text_cache[artifact_path] = _artifact_text(
                                    resolved, metadata["kind"])
                            body_text, abstract_text = text_cache[artifact_path]
                        except (OSError, KeyError, ValueError, zipfile.BadZipFile) as exc:
                            verification_failures.append(str(exc))
                            continue
                        matched, mode = _quote_matches(snippet, body_text)
                        if matched:
                            matched_path = artifact_path
                            break
                        # The abstract probe runs whatever the body verdict was. It is
                        # diagnostic, not permissive — it never sets `matched` — and skipping
                        # it on a refusal would hide the single most useful thing we can tell
                        # the author: the sentence exists, in the wrong surface.
                        abstract_matched, _abstract_mode = _quote_matches(
                            snippet, abstract_text)
                        if abstract_matched:
                            verification_failures.append(
                                "quote occurs in the abstract but not the non-abstract body")
                        if mode == "refused":
                            verification_failures.append(
                                "UNVERIFIABLE_PUNCTUATION: the quote was not found with its "
                                "characters intact, and it carries a comparator, an equality "
                                "or a signed number. Falling back to alphanumeric matching "
                                "would compare a string with those characters removed, which "
                                "cannot tell '< 0.05' from '> 0.05' or from no comparator at "
                                "all. Re-capture this quote from the document")
                    if not matched:
                        detail = "; ".join(verification_failures) or "exact text not found"
                        errors.append(
                            f"verbatim_locators.entries[{position}].snippet: not verified in "
                            f"the declared {surface} artifact ({detail})")
                    elif (
                        matched_path is not None
                        and artifacts[matched_path].get("kind") in DERIVED_TEXT_KINDS
                        and matched_path.lower().endswith(".txt")
                    ):
                        # Verified — and verification is exactly what makes this dangerous.
                        # The quote matched the artifact because the artifact contains the
                        # page furniture; the PAGE does not. See § 9.5(b) above.
                        try:
                            raw_surface = _safe_repo_path(
                                root, matched_path).read_text(encoding="utf-8")
                        except (OSError, ValueError, UnicodeDecodeError):
                            raw_surface = None
                        if raw_surface is not None:
                            if matched_path not in intrusion_cache:
                                intrusion_cache[matched_path] = intrusion_spans(raw_surface)
                            found = snippet_spans_intrusion(
                                snippet, raw_surface, intrusion_cache[matched_path])
                            if found is not None:
                                errors.append(
                                    f"verbatim_locators.entries[{position}].snippet: quoted "
                                    f"ACROSS page furniture in {matched_path}. Line "
                                    f"{found['line']} is a {found['kind']} "
                                    f"({found['intrusion']!r}) sitting inside a continuing "
                                    f"sentence, so the extracted text reads "
                                    f"\"...{found['reconstructed']}...\" and this quote "
                                    "verifies against a character sequence no author wrote. "
                                    "Do NOT hand-correct the surface: re-extract in reading "
                                    "order (pdftotext -nopgbrk, without -layout) or anchor "
                                    "this locator to the rendered page"
                                )
                if ELISION_RE.search(snippet):
                    errors.append(
                        f"verbatim_locators.entries[{position}].snippet: stitched quote. Two "
                        "spans joined by an ellipsis are each verbatim but the whole is not, "
                        "and an external validator matching exact substrings will reject it. "
                        "Split it into two entries, or quote one contiguous span"
                    )

                # `abstract_snippet` exists so that a locator on a source nobody can index
                # stays verifiable through the one surface an external validator does hold.
                # Until 2026-08-06 nothing checked that the quote was actually IN the abstract,
                # so any string discharged the duty and the field certified only that its
                # author had typed something. Found by mutation-testing the reading of PMID
                # 19500159: a fabricated abstract quote passed while the same fabrication in
                # `snippet` was caught, because only one of the two was ever matched. The
                # abstract text is already parsed and cached one branch above; not using it
                # was the whole defect.
                abstract_snippet = str(entry.get("abstract_snippet", "")).strip()
                if (
                    verify_artifacts and root is not None and schema_version >= 2
                    and abstract_snippet and artifact_paths and not unknown
                ):
                    abstract_matched = False
                    abstract_failures: list[str] = []
                    # 🔴 Searched across every declared TEXT artifact, not only the one this
                    # locator names. `abstract_snippet` is a claim about the paper's abstract;
                    # it is not a claim about the surface this particular quote came from. The
                    # narrower reading blocked `PMID 17803050` entry 0, whose locator is a page
                    # adjudication: the check demanded an abstract from a PNG, which no image
                    # can offer, and reported the reading as defective for it.
                    #
                    # The locator's own artifact still goes first, so a manifest that does
                    # declare a matching text surface behaves exactly as before.
                    searchable = list(dict.fromkeys(
                        artifact_paths
                        + [path for path, meta in artifacts.items()
                           if meta.get("kind") in {"article_text", "supplement_text"}]))
                    for artifact_path in searchable:
                        metadata = artifacts[artifact_path]
                        try:
                            resolved = _safe_repo_path(root, artifact_path)
                            if artifact_path not in text_cache:
                                text_cache[artifact_path] = _artifact_text(
                                    resolved, metadata["kind"])
                            _body_text, abstract_text = text_cache[artifact_path]
                        except (OSError, KeyError, ValueError, zipfile.BadZipFile) as exc:
                            abstract_failures.append(str(exc))
                            continue
                        if not abstract_text:
                            abstract_failures.append(
                                f"{artifact_path} exposes no abstract surface")
                            continue
                        abstract_matched, mode = _quote_matches(
                            abstract_snippet, abstract_text)
                        if abstract_matched:
                            break
                        if mode == "refused":
                            abstract_failures.append(
                                "UNVERIFIABLE_PUNCTUATION: not found with its characters "
                                "intact, and it carries a comparator, an equality or a signed "
                                "number")
                    if not abstract_matched:
                        detail = "; ".join(abstract_failures) or "exact text not found"
                        errors.append(
                            f"verbatim_locators.entries[{position}].abstract_snippet: not "
                            f"found in the abstract of any declared artifact ({detail}). An "
                            "abstract anchor that is not in the abstract verifies nothing")

        # A snippet is verified by matching it against a cached copy of the source. When the
        # source is not full-text indexed, the only text an external validator can hold is the
        # ABSTRACT — so a full-text quote is unverifiable there, however faithful it is.
        # Measured 2026-08-05: 2 of 8 read papers are abstract-only in Europe PMC, and 0 of 17
        # exportable snippets occur in an abstract. At batch scale that is a quarter of the
        # corpus discovering, after the reading, that its evidence cannot be carried out.
        # Declaring the index state costs one lookup while the paper is open; recovering an
        # abstract-anchored quote later costs the reading again.
        # The hole this closes: declared provenance is not the surface actually used. Reading
        # only the abstract, writing a plausible dossier and naming the XML as the source
        # passed every check, because nothing asked WHERE each quote came from.
        declared = [e.get("surface") for e in (entries or []) if isinstance(e, dict)]
        if schema_version < 2 and entries and all(s is None for s in declared):
            incomplete.append(
                "verbatim_locators: no entry declares a `surface` (body/figure/table/"
                "supplement/abstract/rendered_text) — provenance is named but the surface used is not")
        elif entries and declared and all(s == "abstract" for s in declared if s):
            errors.append(
                "verbatim_locators: every locator is anchored to the abstract. Whatever "
                "artefact this manifest names, the abstract is the surface that was read, "
                "and that cannot support a complete full-text reading")

        indexed = locators.get("source_fulltext_indexed")
        if not _waived(locators, "verbatim_locators", []) and indexed is None:
            incomplete.append(
                "verbatim_locators.source_fulltext_indexed: not declared — state whether the "
                "source is full-text indexed (Europe PMC inEPMC/fullTextIdList), because it "
                "decides whether these quotes are externally verifiable")
        elif indexed is not None:
            # This boolean gates a real duty: `false` obliges every locator to carry an
            # abstract anchor or an argued waiver. Until 2026-08-07 nothing accompanied it, so
            # flipping it to `true` discharged that duty silently — the last honour-system
            # field in a chain where artifact existence, fingerprint, body match, abstract
            # separation and abstract-anchor match are all verified. It is not checked online:
            # a validator that needs the network fails on a plane and, worse, fails *open* on
            # a hiccup. Instead it is made symmetric with `retraction_check`, which has always
            # worked this way — a claim plus the evidence for it, reviewable in a diff.
            # Audited 2026-08-07: all eleven declarations then in the repository were correct
            # against Europe PMC, so this requirement was introduced with zero grandfathering,
            # a window that closes the first time a manifest lands without it.
            # SCALE LIMIT, stated rather than discovered later: this is a bridge, not the
            # destination. "Reviewable in a diff" presumes a reviewer, and at five hundred
            # manifests that reviewer does not exist. The destination is to *derive* the index
            # state from a cached Europe PMC snapshot and stop asking an author for it at all —
            # the same shape as the receipt ledger's anchor. The evidence string written here
            # already has the field a derivation would populate, so that migration is a change
            # of author, not of schema. Revisit when manifests pass ~100, or sooner if any
            # audit finds a declaration that disagrees with the database.
            evidence = str(locators.get("source_fulltext_indexed_evidence", "")).strip()
            if len(evidence) < MIN_WAIVER_CHARS:
                errors.append(
                    "verbatim_locators.source_fulltext_indexed_evidence: state how the index "
                    f"state was determined, in at least {MIN_WAIVER_CHARS} characters — the "
                    "query, the date and what came back (e.g. 'Europe PMC EXT_ID:19936220 on "
                    "2026-08-06: inEPMC=Y, PMCID PMC2777388'). A bare boolean that gates the "
                    "abstract-anchoring duty is the one field left that nobody can check")
        if indexed is False:
            unverifiable = [position for position, entry in enumerate(entries or [], 1)
                            if isinstance(entry, dict)
                            and not str(entry.get("abstract_snippet", "")).strip()]
            reason = str(locators.get("abstract_anchoring_waived", "")).strip()
            if unverifiable and len(reason) < MIN_WAIVER_CHARS:
                errors.append(
                    "verbatim_locators: the source is not full-text indexed, so an external "
                    "validator can only see its abstract. Entries "
                    f"{unverifiable} carry no `abstract_snippet`. Add one where the abstract "
                    "supports the proposition, or set `abstract_anchoring_waived` to an "
                    f"argument of at least {MIN_WAIVER_CHARS} characters saying why the "
                    "abstract cannot carry them")

    retraction = manifest["retraction_check"]
    if not _waived(retraction, "retraction_check", errors):
        if not str(retraction.get("result", "")).strip():
            errors.append("retraction_check.result: state the outcome")
        # S7 / H6: the per-PMID check cannot see what this paper depends on. Optional,
        # shape-checked when present, a visible gap when absent — never a block.
        if "dependencies" in retraction:
            errors.extend(dependency_screen_defects(retraction["dependencies"]))
        elif ratchets is not None:
            ratchets.append(
                f"{DEPENDENCY_GAP} — a per-PMID retraction check cannot see the integrity "
                f"status of the papers this one depends on; paste the output of "
                f"`dependency_integrity.py screen --pmid <PMID> --manifest-block` and state "
                f"each flagged dependency's citing_relation")

    for section in SECTIONS:
        if isinstance(manifest[section], dict) and manifest[section].get("waived"):
            incomplete.append(f"{section}: waived")

    # § 9.4, last because it decides nothing: warnings never touch the verdict. A caller
    # that passes no sink is byte-for-byte unaffected, which is what keeps this a review
    # surface rather than a gate that would have to be argued with on a deadline.
    if warnings is not None and root is not None:
        warnings.extend(provenance_warnings(manifest, root))

    return errors, incomplete


def load_and_validate(
    root: Path,
    disease: str,
    pmid: str,
    *,
    artifact_root: Path | None = None,
    verify_artifacts: bool = False,
    require_current_schema: bool = False,
    warnings: list[str] | None = None,
    ratchets: list[str] | None = None,
) -> tuple[list[str], list[str]]:
    path = manifest_path(root, disease, pmid)
    if not path.exists():
        return [
            f"no deep-dive work manifest at {path.relative_to(root)} — a complete read "
            f"without one cannot show that the required steps were taken or refused"
        ], []
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"{path.name}: invalid JSON ({exc})"], []
    return validate(
        manifest,
        # A branch transports the manifest, while copyright-controlled evidence may
        # intentionally live only in the shared checkout's gitignored files/.  Keep
        # manifest discovery and evidence resolution separate without weakening the
        # existing containment check.  Omitting artifact_root preserves the original
        # fail-closed single-workspace behaviour.
        root=artifact_root or root,
        verify_artifacts=verify_artifacts,
        require_current_schema=require_current_schema,
        # The queue is repository content, not evidence, so it is resolved beside the
        # manifest even when the artifacts live in another workspace entirely.
        disease=disease,
        queue_root=root,
        warnings=warnings,
        ratchets=ratchets,
    )


def verification_scope(*, verify_artifacts: bool, require_current_schema: bool) -> str:
    """Describe exactly what a successful CLI run established.

    Structural validation is useful for auditing legacy manifests, but it is not the
    persistence boundary. Keep that distinction in the verdict itself so a bare ``PASS``
    cannot be mistaken for hash- and quote-level verification.

    🔴 The adjudication clause states the POLICY, not whether it fired on this run. A page
    adjudication is absent by rule 5e — the state publishes the derivation and never the
    derived — so its bytes are checked against `adjudications.json` here and regenerated by
    `regenerate_adjudications.py` there. A verdict that said "artifact existence verified" flat
    would be claiming a check the policy forbids it from performing, on every run, whether or
    not any adjudication was involved. Describing the contract cannot drift; describing the
    incident would need a channel this function does not have.
    """
    delegated = (
        "; page adjudications are checked against their recipe rather than on disk (rule 5e), "
        "and regeneration is verified by regenerate_adjudications.py"
    )
    if verify_artifacts and require_current_schema:
        return (
            "MANIFEST STRICT: current schema required; local artifact existence, SHA-256 "
            "and exact text locators verified" + delegated
        )
    if verify_artifacts:
        return (
            "ARTIFACT CHECKS: local artifact existence, SHA-256 and exact text locators "
            "verified where declared; legacy schema still allowed" + delegated
        )
    if require_current_schema:
        return (
            "CURRENT SCHEMA, STRUCTURE ONLY: local artifact existence, SHA-256 and exact "
            "text locators NOT VERIFIED"
        )
    return (
        "STRUCTURE ONLY: local artifact existence, SHA-256 and exact text locators NOT "
        "VERIFIED"
    )


def is_pdf_file(path: Path) -> bool:
    """One case-insensitive PDF predicate for both CLI target shapes."""
    return path.is_file() and path.suffix.casefold() == ".pdf"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace", default=".")
    parser.add_argument(
        "--artifact-workspace",
        help=(
            "optional workspace root used only to resolve and verify source artifacts; "
            "the manifest is still loaded from --workspace"
        ),
    )
    parser.add_argument("--disease", default="wwox")
    parser.add_argument(
        "--font-screen", metavar="PATH",
        help=(
            "inspect one PDF or every case-insensitively named PDF in a directory for a "
            "ToUnicode CMap and exit; a file whose fonts declare none cannot be trusted to "
            "spell what its page prints. Says nothing about files that have one"
        ),
    )
    parser.add_argument("--pmid", required=False)
    parser.add_argument(
        "--verify-artifacts", action="store_true",
        help="verify local existence, SHA-256 and exact text locators",
    )
    parser.add_argument(
        "--require-current-schema", action="store_true",
        help="refuse legacy manifest schemas",
    )
    args = parser.parse_args()
    if args.font_screen:
        screen_target = Path(args.font_screen)
        if screen_target.is_file():
            population_size = 1
            if not is_pdf_file(screen_target):
                parser.error("--font-screen file target must have a .pdf suffix")
            pdfs = [screen_target]
        elif screen_target.is_dir():
            population = sorted(path for path in screen_target.iterdir() if path.is_file())
            population_size = len(population)
            pdfs = [path for path in population if is_pdf_file(path)]
            if not pdfs:
                parser.error(
                    "--font-screen matched 0 PDF(s) of "
                    f"{population_size} regular file(s); directory contains no PDF files"
                )
        else:
            parser.error("--font-screen target must be an existing PDF file or directory")
        counts = {"UNTRUSTWORTHY": 0, "SUSPECT_FONTS": 0, "UNDECIDED": 0}
        inspected = 0
        for pdf in pdfs:
            verdict, detail = font_encoding_verdict(pdf)
            inspected += 1
            counts[verdict] = counts.get(verdict, 0) + 1
            if verdict in {"UNTRUSTWORTHY", "SUSPECT_FONTS"}:
                print(f"  [{verdict}] {detail}")
        excluded = population_size - inspected
        print(f"\n{counts['UNTRUSTWORTHY']} UNTRUSTWORTHY · {counts['SUSPECT_FONTS']} "
              f"SUSPECT_FONTS · {counts['UNDECIDED']} UNDECIDED; matched and screened "
              f"{inspected} PDF(s) of {population_size} regular file(s); complement: "
              f"{excluded} non-PDF file(s).")
        print("No verdict here means clean. The arbiter is the sentinel evidence in the "
              "extracted text; this says where to look first, in a second, without "
              "extracting.")
        return 1 if counts["UNTRUSTWORTHY"] else 0
    if not args.pmid:
        parser.error("--pmid is required unless --font-screen is given")
    warnings: list[str] = []
    ratchets: list[str] = []
    errors, incomplete = load_and_validate(
        Path(args.workspace).resolve(), args.disease, args.pmid,
        artifact_root=(
            Path(args.artifact_workspace).resolve()
            if args.artifact_workspace is not None else None
        ),
        verify_artifacts=args.verify_artifacts,
        require_current_schema=args.require_current_schema,
        warnings=warnings,
        ratchets=ratchets,
    )
    for item in incomplete:
        print(f"  [INCOMPLETE] {item}")
    for item in ratchets:
        print(f"  [RATCHET] {item}")
    for item in warnings:
        print(f"  [WARN] {item}")
    scope = verification_scope(
        verify_artifacts=args.verify_artifacts,
        require_current_schema=args.require_current_schema,
    )
    if errors:
        print(f"VERDICT: FAIL — verification scope: {scope}")
        for error in errors:
            print(f"  [BLOCK] {error}")
        return 1
    state = "complete" if not incomplete else "structurally valid with declared gaps"
    print(
        f"VERDICT: PASS — manifest for PMID {args.pmid} is {state} "
        f"({len(incomplete)} gap(s)); verification scope: {scope}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
