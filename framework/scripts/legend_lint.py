#!/usr/bin/env python3
"""LEGEND structural LINT engine (mechanizable subset).

Paths point to the public, disease-level layer. All four required current files
live under ``disease-models/wwox/registries/``; absence of any one produces the
fail-closed ``BLOCK_SYSTEM`` signal.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from repo_root import RootError, repo_root  # noqa: E402
import growth_anchors  # noqa: E402 - the single definition of a canonical record heading

# Bound at module level, not inside the function that uses it, so a test can pin it by
# identity. A blind review reintroduced the original defect here as
# `HEADINGS["papers"]` — a subset instead of the full set — and the dedicated suite went 8/8
# green, because a function-local has nothing to assert against.
PAPER_REGISTRY_RECORD = growth_anchors.PAPER_REGISTRY_RECORD
PAPER_REGISTRY_WIKILINK = re.compile(
    r"\[\[paper_registry_current#("
    + "|".join(f"(?:{growth_anchors.RECORD_PATTERNS[key]})" for key in ("papers", "corpus"))
    + r")\]\]"
)

CURRENTS = [
    "disease-models/wwox/registries/working_model_current.md",
    "disease-models/wwox/registries/claim_registry_current.md",
    "disease-models/wwox/registries/paper_registry_current.md",
    "disease-models/wwox/registries/literature_tracking_log_current.md",
]
DISCOVERY_LEDGER = "disease-models/wwox/research/discovery_ledger_current.md"
SESSION_COMMIT_LOG = "disease-models/wwox/registries/session_commit_log.md"
DISMISSAL_LEDGER = "disease-models/wwox/research/dismissal_ledger_current.md"
FULL_TEXT_QUEUE = "disease-models/wwox/research/full_text_queue_current.md"
RECEIPT_LEDGER = "disease-models/wwox/registries/fulltext_read_receipts.jsonl"
STATE_MANIFEST = "framework/state/state_manifest_current.md"
RATCHET_BASELINE = re.compile(
    r'(?m)^registry_only_fulltext_declarations_baseline:\s*(\d+)\s*$'
)
RATCHET_IDS = re.compile(
    r'(?m)^registry_only_fulltext_declaration_ids:\s*(\[[^\n]*\])\s*$'
)
RECEIPT_LEDGER_PATH = re.compile(r'(?m)^fulltext_ledger_path:\s*(\S+)\s*$')

VALID_CLAIM_STATES = {
    "consolidated baseline", "in observation", "conflicting evidence",
    "flagged for review", "background only", "archived",
}
VALID_PAPER_STATES = {
    "discovered", "screened", "filtered_in", "filtered_out", "processed",
    "claim_linked", "integrated", "flagged_for_review", "background_only", "superseded",
}

WIKILINK_PAPER = re.compile(r'\[\[paper_registry_current#PAPER\s+(\d+)\]\]')
WIKILINK_CORPUS = re.compile(r'\[\[paper_registry_current#CORPUS\s+P(\d+)\]\]')
WORKING_MODEL_MIRROR = re.compile(
    r'^#\s+BLOCK 2\b[^\n]*claim registry mirror[^\n]*\n(.*?)(?=^#\s+BLOCK 3\b|\Z)',
    re.I | re.M | re.S,
)
MIRROR_ROW_ID = re.compile(r'^\|\s*(\d+)\s*\|', re.M)

# Premise/negative discipline tags are matched bilingually (canonical vocabulary may be kept
# in the original Italian or translated): PREMESSA/PREMISE, DEFAULT_DA_MANUALE/DEFAULT_FROM_TEXTBOOK.
PREMISE_TAG_RE = re.compile(r'(?:PREMESSA|PREMISE):\s*(DATO|INFERENZA|DEFAULT_DA_MANUALE|DEFAULT_FROM_TEXTBOOK)')
DEFAULT_PREMISE_RE = re.compile(r'(?:PREMESSA|PREMISE):\s*(?:DEFAULT_DA_MANUALE|DEFAULT_FROM_TEXTBOOK)')
REVIVAL_RE = re.compile(r'REVIVAL_TRIGGER|RIAPERTO|REOPENED|ROVESCIAT|OVERTURNED|RITIRATO|WITHDRAWN|NON REGGE|DOES NOT HOLD|FALSO|FALSE', re.I)

@dataclass
class Finding:
    severity: str
    code: str
    message: str

class LintResult:
    def __init__(self, findings):
        self.findings = findings
    @property
    def verdict(self):
        sevs = {f.severity for f in self.findings}
        if "BLOCK_SYSTEM" in sevs:
            return "BLOCK_SYSTEM"
        if "BLOCK_BATCH_COMMIT" in sevs:
            return "BLOCK_BATCH_COMMIT"
        if "WARN_BUT_PROCEED" in sevs:
            return "WARN"
        return "PASS"
    @property
    def blocks_deepdive(self):
        """A DEEP_DIVE (read-only) stops ONLY on BLOCK_SYSTEM."""
        return any(f.severity == "BLOCK_SYSTEM" for f in self.findings)
    @property
    def blocks_commit(self):
        """A BATCH_COMMIT stops on any BLOCK_*."""
        return any(f.severity.startswith("BLOCK_") for f in self.findings)

def parse_ids(text, kind):
    return re.findall(r'^##\s+' + kind + r'\s+(\d+)\b', text, re.M)

def parse_corpus_ids(text):
    """Numeric ids of the `CORPUS Pn` placeholders claims are allowed to wikilink.

    The heading convention comes from `growth_anchors`, never from a regex written here.
    Which of those headings is *linkable* is a separate, local policy: `CORPUS-STUB-n`
    records exist and are counted, but no claim wikilinks one, so they are filtered out
    after recognition rather than by pretending the registry has only one corpus form.
    """
    return [
        match.group(1)
        for identifier in growth_anchors.HEADINGS["corpus"].findall(text)
        if (match := re.fullmatch(r'CORPUS\s+P(\d+)', identifier))
    ]

def working_model_claim_mirror_findings(working_model_text, claims_text):
    """Require the Working Model's BLOCK 2 mirror to contain every canonical claim ID."""
    findings = []
    match = WORKING_MODEL_MIRROR.search(working_model_text)
    if not match:
        return [Finding(
            "BLOCK_BATCH_COMMIT",
            "CLAIM_MIRROR_MISSING",
            "Working Model has no parseable BLOCK 2 claim-registry mirror",
        )]

    registry_ids = parse_ids(claims_text, "CLAIM")
    mirror_ids = MIRROR_ROW_ID.findall(match.group(1))
    for claim_id in sorted(set(registry_ids) - set(mirror_ids)):
        findings.append(Finding(
            "BLOCK_BATCH_COMMIT",
            "CLAIM_MISSING_FROM_MIRROR",
            f"CLAIM {claim_id} exists in claim_registry but is absent from the Working Model mirror",
        ))
    for claim_id in sorted(set(mirror_ids) - set(registry_ids)):
        findings.append(Finding(
            "BLOCK_BATCH_COMMIT",
            "ORPHAN_CLAIM_IN_MIRROR",
            f"CLAIM {claim_id} appears in the Working Model mirror but not in claim_registry",
        ))
    for claim_id in sorted({item for item in mirror_ids if mirror_ids.count(item) > 1}):
        findings.append(Finding(
            "BLOCK_BATCH_COMMIT",
            "DUPLICATE_CLAIM_IN_MIRROR",
            f"CLAIM {claim_id} is duplicated in the Working Model mirror",
        ))
    return findings

def split_blocks(text, kind):
    pat = re.compile(r'^##\s+' + kind + r'\s+(\d+)\b', re.M)
    ms = list(pat.finditer(text))
    out = {}
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(text)
        out.setdefault(m.group(1), []).append(text[m.end():end])
    return out

def field(block, name):
    m = re.search(r'^\*\*' + re.escape(name) + r':\*\*\s*(.+?)\s*$', block, re.M)
    return m.group(1) if m else None

def _read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()

def _check_ids_states(findings, text, kind, valid_states):
    blocks = split_blocks(text, kind)
    for cid, bodies in blocks.items():
        if len(bodies) > 1:
            findings.append(Finding("BLOCK_BATCH_COMMIT", "DUPLICATE_ID",
                                    f"{kind} {cid} duplicated ({len(bodies)} times)"))
        for body in bodies:
            st = field(body, "Status")
            if st is not None and st not in valid_states:
                findings.append(Finding("BLOCK_BATCH_COMMIT", "INVALID_STATUS",
                                        f"{kind} {cid}: invalid status '{st}'"))

def _check_discovery_ids(findings, text):
    """Reject ambiguous discovery-ledger anchors created by parallel appends."""
    ids = re.findall(
        r'^###\s+(?:[^\w\n]*\s*)?((?:DL|FM)-[A-Z]+-?\d+)\b',
        text,
        re.M,
    )
    for item_id in sorted(set(ids)):
        count = ids.count(item_id)
        if count > 1:
            findings.append(Finding(
                "BLOCK_BATCH_COMMIT",
                "DUPLICATE_DISCOVERY_ID",
                f"{item_id} duplicated in the discovery ledger ({count} times)",
            ))

def _check_dismissals(findings, text):
    """Every rejection MUST name its load-bearing premise and tag it.

    2026-07-12. LEGEND's epistemic discipline covered only positive assertions. The three errors
    of that day were all `P -> C` with C = a rejection and P never checked, because P was
    "obvious" (e.g. "polyubiquitination -> proteasome", false: K48 -> proteasome, K63 ->
    autophagy/CMA). A false positive is tested and dies; a false negative is silent, permanent
    and self-reinforcing.

    Written as an executable check and not only as a rule in CLAUDE.md, because default D-05
    says: when principle and implementation diverge, the implementation wins, silently.
    """
    blocks = re.split(r'\n(?=###\s+DIS-\d{3})', text)
    for b in blocks:
        m = re.match(r'###\s+(DIS-\d{3})', b.strip())
        if not m:
            continue
        dis_id = m.group(1)
        if not PREMISE_TAG_RE.search(b):
            findings.append(Finding(
                "WARN_BUT_PROCEED",
                "DISMISSAL_WITHOUT_PREMISE",
                f"{dis_id}: rejection without a tagged `PREMISE:` — an unaudited negative "
                f"is a compounding loss (see CLAUDE.md, discipline on negatives)",
            ))
        # A rejection resting on a textbook default, still "active", is provisional by
        # construction: it must declare what would revive it.
        if DEFAULT_PREMISE_RE.search(b) and not REVIVAL_RE.search(b):
            findings.append(Finding(
                "WARN_BUT_PROCEED",
                "DEFAULT_PREMISE_NO_TRIGGER",
                f"{dis_id}: rests on a textbook default without a REVIVAL_TRIGGER — "
                f"a default is not a foundation, it is a research target",
            ))


QUEUE_ENTRY_RE = re.compile(r'^##\s+(FT-\d+)', re.M)
QUEUE_IDENTITY_RE = re.compile(r'^\*\*(?:Papers?|Source):\*\*(.*)$', re.M)
QUEUE_PMID_RE = re.compile(r'\bPMID[:\s]*(\d{6,8})\b')
QUEUE_DOI_RE = re.compile(r'\b10\.\d{4,9}/[^\s)\]|,;*]+')
QUEUE_NOT_AN_ARTICLE = "NOT_AN_ARTICLE"
# 🔴 The identity line must *open* with its identity. This is the whole defence, and it was
# briefly lost: widening the reader to accept several identifiers on one line — `FT-032`
# carries five — turned it into a scan of the line, and a scan resolves `FT-020`, whose line
# read *"riferimenti 38, 39 e 87 di PMID 34214506 — non risolti a PMID"*, to the paper that
# *cites* the three works it was asking for. Anchoring the opening keeps both: prose-first
# lines are refused, and everything an entry declares after a valid opening still counts.
QUEUE_OPENS_RE = re.compile(
    r'^\s*(?:PMID[:\s]*\d{6,8}|(?:DOI[:\s]*)?10\.\d{4,9}/|' + QUEUE_NOT_AN_ARTICLE + r')')


def queue_entry_identity(body):
    """What one FT entry declares: (pmids, dois, state).

    The single definition of the queue's identity-line grammar. `surface_census.py` imports
    it rather than restating it, so the checker and the census cannot drift apart on what
    "declared" means — which is exactly the drift that produced `FT-004`/`FT-029`.

    States: `resolved` · `not_an_article` · `identity_not_leading` (the line says something
    before it says which paper) · `no_identifier` · `no_identity_line`.
    """
    identity = QUEUE_IDENTITY_RE.search(body)
    if identity is None:
        return [], [], "no_identity_line"
    line = identity.group(1)
    if QUEUE_NOT_AN_ARTICLE in line:
        return [], [], "not_an_article"
    pmids = QUEUE_PMID_RE.findall(line)
    dois = QUEUE_DOI_RE.findall(line)
    if not (pmids or dois):
        return [], [], "no_identifier"
    if not QUEUE_OPENS_RE.match(line):
        return [], [], "identity_not_leading"
    return pmids, dois, "resolved"


def _check_queue_ids(findings, text):
    """No two full-text queue entries may carry the same `FT-` number.

    The identifier check below asks whether an entry names its paper. This one asks the prior
    question: whether the entry can be named at all. `FT-047` appearing twice means every
    reference to `FT-047` — in a receipt, in a discovery entry, in another queue entry's
    cross-link — points at two places, and the reader cannot tell which.

    PATTERN_ALREADY_SOLVED_GATE, fourth site. The identical guard already exists three times
    in this file: `DUPLICATE_ID` for claims and papers, `DUPLICATE_DISCOVERY_ID` for the
    discovery ledger, `DUPLICATE_COMMIT_CANDIDATE_ID` for the commit log. The discovery one
    even names the hazard in its docstring — "ambiguous anchors created by parallel appends" —
    and the full-text queue, the file three concurrent readers append to most, had no
    equivalent. The defence was written once and carried to three of four sites.

    Measured, not assumed: on 2026-08-10 the queue carried four collisions — `FT-039`,
    `FT-046`, `FT-047`, `FT-048` — and the LINT was green on all four while warning about a
    missing identity line three lines below one of them. Three were mine, opened on a branch
    whose author had counted the tail of the queue instead of reading `main`'s. Two branches
    allocating "the next free number" against different snapshots produce the same number,
    which is why this belongs to the LINT and not to anyone's diligence.

    `BLOCK_BATCH_COMMIT`, matching its three siblings: an ambiguous anchor must not propagate
    into canonical state. It does not block analytical work, and the fix is a renumber.
    """
    ids = QUEUE_ENTRY_RE.findall(text)
    for entry_id in sorted(set(ids)):
        count = ids.count(entry_id)
        if count > 1:
            findings.append(Finding(
                "BLOCK_BATCH_COMMIT",
                "DUPLICATE_QUEUE_ID",
                f"{entry_id} duplicated in the full-text queue ({count} times) — every "
                f"reference to it is ambiguous; renumber the later entry and record the "
                f"old number in it, because receipts already written cannot be rewritten",
            ))


def _check_queue_identifiers(findings, text):
    """Every full-text queue entry must say, on its identity line, which paper it is.

    This is the same genus as the wikilink check above: a reference that cannot be resolved
    is not a reference. On 2026-08-10, 21 of 45 entries named their paper only as a dead
    internal number (`93 — Cheng 2020`), an inbox id, an author-year, or nothing at all, and
    the cost was not theoretical. `FT-004` and `FT-029` were the same paper for months
    because one said `30 / PAPER 018` and the other said `PMID 36779245` — a duplicate no
    dedup could see. `FT-001` sat at *"not yet deeply extracted"* for six days after a
    `complete_fulltext_read` receipt, because nothing could join the entry to the ledger.
    Two entries carried a paraphrase where the title goes, and one of those paraphrases had
    the sign of the finding backwards.

    `WARN_BUT_PROCEED`, not a block: an entry arrives before its identifier is known, and a
    queue that refuses to accept work-in-progress is a queue people stop using. The warning
    is what keeps the twenty-one from coming back one batch at a time.

    Run against the pre-fix file it reports all 21, and against the fixed file none —
    measured, not assumed. Two of the 21 needed the ordering rule rather than the presence
    rule: `FT-020` named the PMID of the paper that *cites* the three works it was asking
    for, and `FT-033` buried a real DOI behind its citation. A check that only asked "is an
    identifier present?" would have passed both, one of them wrongly.
    """
    entries = list(QUEUE_ENTRY_RE.finditer(text))
    for index, match in enumerate(entries):
        end = entries[index + 1].start() if index + 1 < len(entries) else len(text)
        body = text[match.start():end]
        _pmids, _dois, state = queue_entry_identity(body)
        if state in ("resolved", "not_an_article"):
            continue
        identity = QUEUE_IDENTITY_RE.search(body)
        line = identity.group(1).strip()[:70] if identity else ""
        if state == "no_identity_line":
            findings.append(Finding(
                "WARN_BUT_PROCEED", "QUEUE_ENTRY_WITHOUT_IDENTITY",
                f"{match.group(1)}: no `**Paper:**` / `**Papers:**` / `**Source:**` line — "
                f"the entry does not say which paper it is about"))
        elif state == "identity_not_leading":
            findings.append(Finding(
                "WARN_BUT_PROCEED", "QUEUE_ENTRY_IDENTIFIER_NOT_LEADING",
                f"{match.group(1)}: the identity line names an identifier but does not open "
                f"with it, so it may belong to a paper this entry only cites — put the "
                f"entry's own PMID/DOI first: {line}"))
        else:
            findings.append(Finding(
                "WARN_BUT_PROCEED", "QUEUE_ENTRY_WITHOUT_IDENTIFIER",
                f"{match.group(1)}: identity line declares no PMID and no DOI — "
                f"declare one, or `NOT_AN_ARTICLE` if there will never be one: {line}"))


def _check_commit_candidate_ids(findings, text):
    """Reject duplicate CC identifiers in the append-only operational queue."""
    ids = re.findall(r'^##\s+(CC-\d{4}-\d{2}-\d{2}-\d{3})\b', text, re.M)
    for cc_id in sorted(set(ids)):
        count = ids.count(cc_id)
        if count > 1:
            findings.append(Finding(
                "BLOCK_BATCH_COMMIT",
                "DUPLICATE_COMMIT_CANDIDATE_ID",
                f"{cc_id} duplicated in the session commit log ({count} times)",
            ))

def _load_receipt_engine():
    """Import the receipt engine that lives beside this linter."""
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    import fulltext_receipts  # noqa: PLC0415 - deliberately lazy, so absence is a finding
    return fulltext_receipts


def _check_fulltext_receipts(findings, repo_root):
    """Make the full-text trace contract *gate*, instead of merely reporting.

    Before this check the receipt ledger was honest but unguarded: deleting a historical
    event, or the whole ledger, left `VERDICT: PASS` untouched, and `BATCH_COMMIT` opened
    on top of a corpus whose reading history had silently changed. Coverage report and
    batch queue did fail closed, but they are *views* — nothing that can say
    `BLOCK_BATCH_COMMIT`, which is the only word this system acts on.

    The severities encode which kind of damage occurred. A ledger that fails to parse is a
    commit-blocking defect. A ledger whose *past* moved is a state you cannot reason from
    at all, so it is `BLOCK_SYSTEM`: recovery before progress.
    """
    manifest_path = os.path.join(repo_root, STATE_MANIFEST)
    manifest_text = _read(manifest_path) if os.path.isfile(manifest_path) else ""
    ledger_path = os.path.join(repo_root, RECEIPT_LEDGER)
    configured = os.path.isfile(ledger_path) or any(
        token in manifest_text
        for token in ("fulltext_ledger_", "registry_only_fulltext_declaration")
    )
    if not configured:
        return
    path_declarations = RECEIPT_LEDGER_PATH.findall(manifest_text)
    if len(path_declarations) != 1 or path_declarations[0] != RECEIPT_LEDGER:
        findings.append(Finding(
            "BLOCK_SYSTEM", "RECEIPT_LEDGER_PATH_INVALID",
            f"State manifest must declare exactly one fulltext_ledger_path equal to "
            f"{RECEIPT_LEDGER}",
        ))
    if not os.path.isfile(ledger_path):
        findings.append(Finding(
            "BLOCK_SYSTEM", "RECEIPT_LEDGER_MISSING",
            f"The authoritative ledger {RECEIPT_LEDGER} is absent: "
            f"the full-text reading history cannot be reconstructed",
        ))
        return

    try:
        engine = _load_receipt_engine()
    except Exception as error:
        findings.append(Finding(
            "BLOCK_SYSTEM", "RECEIPT_ENGINE_MISSING",
            f"Receipt ledger present but its validator cannot be loaded ({error}): "
            f"the append-only guarantee is unverifiable",
        ))
        return

    from pathlib import Path
    try:
        receipts = engine.load_ledger(Path(ledger_path))
    except (OSError, ValueError) as error:
        findings.append(Finding(
            "BLOCK_SYSTEM", "RECEIPT_LEDGER_HISTORY_UNTRUSTED",
            f"Full-text receipt ledger cannot be trusted: {error}",
        ))
        return

    for message in engine.validate_state_anchor(manifest_text, receipts):
        findings.append(Finding(
            "BLOCK_SYSTEM", "RECEIPT_LEDGER_ANCHOR_MISMATCH",
            f"Full-text receipt ledger tail anchor: {message}",
        ))

    _check_fulltext_declaration_ratchet(findings, repo_root, manifest_text, engine)


SYNC_EPOCH_LEDGER = "framework/state/sync_epochs.jsonl"


def _check_sync_epochs(findings, repo_root):
    """Structural integrity of the SYNC_EPOCH ledger, and nothing beyond it.

    Deliberately proportionate: JSONL well-formedness, an unbroken chain, an anchor that
    matches, valid enums, the MOVE/NO_MOVE commit invariant, an attributed observation and an
    explicit consumer list. **No policy about when a checkout ought to move.** That judgement
    is Plan's and the operator's; a linter that started scoring it would be enforcing a
    process opinion under the authority of an integrity check.

    Absent ledger is not a finding: a checkout that has never been realigned has nothing to
    record, and inventing a floor would make a legitimate empty state look like damage.
    """
    ledger_path = os.path.join(repo_root, SYNC_EPOCH_LEDGER)
    manifest_path = os.path.join(repo_root, STATE_MANIFEST)
    manifest_text = _read(manifest_path) if os.path.isfile(manifest_path) else ""
    if not os.path.isfile(ledger_path) and "sync_epoch_ledger_" not in manifest_text:
        return

    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    try:
        import sync_epochs  # noqa: PLC0415 - lazy, so absence is itself a finding
    except Exception as error:  # noqa: BLE001
        findings.append(Finding(
            "BLOCK_SYSTEM", "SYNC_EPOCH_ENGINE_MISSING",
            f"Sync epoch ledger is declared but its writer cannot be loaded ({error}): "
            f"the append-only guarantee is unverifiable",
        ))
        return

    from pathlib import Path
    for message in sync_epochs.verify(Path(repo_root)):
        findings.append(Finding(
            "BLOCK_SYSTEM", "SYNC_EPOCH_LEDGER_UNTRUSTED",
            f"Sync epoch ledger: {message}",
        ))


def _check_session_self_evaluation(findings, repo_root):
    """Route reading-landed/output-identity failures into the blocking authority."""
    script = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "session_self_eval.py"
    )
    if not os.path.isfile(script):
        findings.append(Finding(
            "BLOCK_BATCH_COMMIT", "SESSION_SELF_EVAL_MISSING",
            "session_self_eval.py is unavailable; completed reads cannot be checked for landing",
        ))
        return
    completed = subprocess.run(
        [sys.executable, script, "--workspace", repo_root, "--disease", "wwox"],
        check=False, capture_output=True, text=True,
    )
    if completed.returncode == 0:
        return
    parsed = False
    pattern = re.compile(r"^\s*\[BLOCK_BATCH_COMMIT\]\s+([A-Z_]+):\s*(.+)$")
    for line in completed.stdout.splitlines():
        match = pattern.match(line)
        if match:
            parsed = True
            findings.append(Finding("BLOCK_BATCH_COMMIT", match.group(1), match.group(2)))
    if not parsed:
        detail = (completed.stdout or completed.stderr).strip().splitlines()
        findings.append(Finding(
            "BLOCK_BATCH_COMMIT", "SESSION_SELF_EVAL_FAILED",
            detail[-1] if detail else f"self-evaluation exited {completed.returncode}",
        ))


def _check_fulltext_declaration_ratchet(findings, repo_root, manifest_text, engine):
    """A registry may keep its historical full-text declarations; it may not add new ones.

    The honest position is that 21 records were read before receipts existed and their
    coverage maps did not survive. Deleting them would falsify history; upgrading them to
    `complete_fulltext_read` would manufacture evidence. So they are grandfathered by count,
    and the count is a ratchet: any *new* full-text declaration must carry a persisted
    receipt. This is what makes the contract compound instead of merely existing.
    """
    baseline_matches = RATCHET_BASELINE.findall(manifest_text)
    id_matches = RATCHET_IDS.findall(manifest_text)
    if len(baseline_matches) != 1 or len(id_matches) != 1:
        findings.append(Finding(
            "BLOCK_BATCH_COMMIT", "RECEIPT_RATCHET_UNDECLARED",
            "State manifest must declare exactly one grandfathered full-text count and "
            "exactly one identity list; otherwise new declarations cannot be detected",
        ))
        return
    baseline = int(baseline_matches[0])
    try:
        grandfathered = json.loads(id_matches[0])
    except json.JSONDecodeError as error:
        findings.append(Finding(
            "BLOCK_BATCH_COMMIT", "RECEIPT_RATCHET_INVALID",
            f"Grandfathered full-text identity list is invalid JSON: {error.msg}",
        ))
        return
    if (
        not isinstance(grandfathered, list)
        or not all(isinstance(item, str) and item.strip() for item in grandfathered)
        or len(set(grandfathered)) != len(grandfathered)
        or baseline != len(grandfathered)
    ):
        findings.append(Finding(
            "BLOCK_BATCH_COMMIT", "RECEIPT_RATCHET_INVALID",
            "Grandfathered full-text identities must be unique non-empty strings and "
            "their number must equal registry_only_fulltext_declarations_baseline",
        ))
        return
    grandfathered_ids = set(grandfathered)

    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    try:
        import coverage_report  # noqa: PLC0415 - shares the registry parser, never re-implements it
        from pathlib import Path
        root = Path(repo_root)
        papers_path = Path(os.path.join(repo_root, CURRENTS[2]))
        entries = coverage_report.parse_entries(papers_path.read_text(encoding="utf-8"))
        index = engine.receipt_depth_index(engine.default_ledger_path(root, "wwox"))
        owners = coverage_report.receipt_owners(entries, index)
    except Exception as error:
        findings.append(Finding(
            "BLOCK_BATCH_COMMIT", "RECEIPT_RATCHET_UNCHECKABLE",
            f"Cannot evaluate the full-text declaration ratchet ({error})",
        ))
        return
    unbacked_ids = {
        entry["_id"]
        for entry in entries
        if coverage_report.classify_depth(entry) == "full_text"
        and (
            owners.get(entry["_id"]) is None
            or owners[entry["_id"]]["evidence_depth"] != "complete_fulltext_read"
        )
    }
    new_ids = unbacked_ids - grandfathered_ids
    if new_ids:
        findings.append(Finding(
            "BLOCK_BATCH_COMMIT", "UNBACKED_FULLTEXT_DECLARATION",
            f"New registry records declare full-text review with no persisted complete "
            f"receipt: {', '.join(sorted(new_ids))}. The historical identity allowlist "
            f"cannot be exchanged one-for-one",
        ))
    elif len(unbacked_ids) < baseline:
        findings.append(Finding(
            "INFO", "RECEIPT_RATCHET_IMPROVED",
            f"Unbacked full-text declarations fell to {len(unbacked_ids)} "
            f"(baseline {baseline}): lower the baseline and remove resolved IDs from the "
            f"grandfathered list",
        ))


def _check_unlinked_support(findings, claims_text, papers_text):
    """Advisory citation/link discrepancies. No output orders a scientific edge.

    Missing edges and possible contrast clues require review; unresolved identifiers
    remain explicit coverage limits. support_linkage owns the classification logic.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    try:
        import support_linkage  # noqa: PLC0415 - shares coverage_report's parser
        results = support_linkage.check(claims_text, papers_text)
    except Exception as error:                           # noqa: BLE001 — reported, not raised
        findings.append(Finding(
            "INFO", "UNLINKED_SUPPORT_UNCHECKABLE",
            f"the claim-support cross-check could not run: {type(error).__name__}: {error}"))
        return
    for result in results:
        if result.kind == support_linkage.UNLINKED:
            findings.append(Finding(
                "WARN_BUT_PROCEED", "UNLINKED_SUPPORT",
                f"{result.claim} names PMID {result.pmid} in {result.field}; "
                f"{result.record}: {result.reason}"))
        elif result.kind == support_linkage.CONTRAST:
            findings.append(Finding(
                "WARN_BUT_PROCEED", "POSSIBLE_CONTRAST",
                f"{result.claim} names PMID {result.pmid} in {result.field}; "
                f"{result.record}: review relation — {result.reason}"))
        elif result.kind == support_linkage.UNCLASSIFIED:
            findings.append(Finding(
                "WARN_BUT_PROCEED", "UNLINKED_SUPPORT_UNCLASSIFIED",
                f"{result.claim} names PMID {result.pmid} in {result.field}; "
                f"{result.record}: read the sentence before linking — {result.reason} | "
                f"«{support_linkage.excerpt(result.sentence, result.pmid)}»"))
        else:
            findings.append(Finding(
                "INFO", "UNLINKED_SUPPORT_UNCHECKED",
                f"{result.claim} names PMID {result.pmid} in {result.field}; {result.reason}"))


def _check_evidence_availability(findings, repo_root):
    """Whether the bytes standing complete reads fingerprinted are on this disk. INFO only.

    HARNESS-P-20260914 P6: a legacy declaration, a valid receipt and current artefact
    availability are three facts. The first two were visible; the third was measured by
    `evidence_presence.py` and printed by nothing a session reads at start. It is surfaced
    here and never gated: absence is the normal state of a fresh clone.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    try:
        import evidence_presence  # noqa: PLC0415
        import fulltext_receipts  # noqa: PLC0415
        from pathlib import Path  # noqa: PLC0415
        ledger = Path(repo_root) / RECEIPT_LEDGER
        if not ledger.is_file():
            return
        events = [json.loads(line) for line in ledger.read_text(encoding="utf-8").splitlines()
                  if line.strip()]
        pmids = {(event.get("study_id") or {}).get("pmid")
                 for event in fulltext_receipts.active_receipts(events)
                 if event.get("evidence_depth") == "complete_fulltext_read"} - {None}
        if not pmids:
            return
        grouped = evidence_presence.availability_counts(
            evidence_presence.availability(Path(repo_root), "wwox", pmids))
    except Exception as error:                           # noqa: BLE001 — reported, not raised
        findings.append(Finding(
            "INFO", "EVIDENCE_AVAILABILITY_UNCHECKED",
            f"artefact availability could not be measured: {type(error).__name__}: {error}"))
        return
    findings.append(Finding(
        "INFO", "EVIDENCE_AVAILABILITY",
        f"standing complete reads: {len(pmids)} | bytes all present: "
        f"{len(grouped[evidence_presence.ALL_PRESENT])} | partial: "
        f"{len(grouped[evidence_presence.PARTIAL])} | none present: "
        f"{len(grouped[evidence_presence.NONE_PRESENT])} | digest mismatch: "
        f"{len(grouped[evidence_presence.MISMATCH])} | no manifest: "
        f"{len(grouped[evidence_presence.NO_MANIFEST])} | no artefacts declared: "
        f"{len(grouped[evidence_presence.NO_ARTIFACTS])} — a fact about this disk, not a verdict "
        "on any reading (per PMID: session_self_eval.py or evidence_presence.py)"))


CARD_ROOT = "disease-models/wwox/research/drug_repurposing"
RECEIPT_ID = re.compile(r"FTR-[0-9A-Za-z-]+")


def card_receipt_depth_gaps(repo_root):
    """Card assertions labelled `complete_fulltext_read` none of whose cited receipts is a complete event in the ledger (2026-12-17, SCI ATLAS-REVIEW finding 2).

    Returns [(card path, assertion id, receipt field)]. The receipt field is free text ("FTR-..-02 (body); FTR-..-03 (figures)"), so every `FTR-` id in it is looked up; one complete event among
    them is enough, an id absent from the ledger counts as not complete. Nothing is written; no ledger is touched."""
    root = Path(repo_root)
    ledger = root / RECEIPT_LEDGER
    cards = sorted((root / CARD_ROOT).rglob("*.card.json")) if (root / CARD_ROOT).is_dir() else []
    if not ledger.is_file() or not cards:
        return []
    depth = {}
    for line in ledger.read_text(encoding="utf-8").splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict) and event.get("event_id"):
            depth[event["event_id"]] = event.get("evidence_depth")
    gaps = []

    def walk(node, path):
        if isinstance(node, dict):
            if {"receipt", "reading_depth", "id"} <= node.keys() and node["reading_depth"] == "complete_fulltext_read":
                cited = RECEIPT_ID.findall(str(node["receipt"]))
                if not any(depth.get(item) == "complete_fulltext_read" for item in cited):
                    gaps.append((path, str(node["id"]), str(node["receipt"])))
            for value in node.values():
                walk(value, path)
        elif isinstance(node, list):
            for value in node:
                walk(value, path)

    for card in cards:
        try:
            walk(json.loads(card.read_text(encoding="utf-8")), str(card.relative_to(root)))
        except (OSError, ValueError):
            continue
    return gaps


def _check_card_receipt_depth(findings, repo_root):
    """A failure (2026-12-17, switched from a warning after IT's relinking, 435884733, left the list empty): an assertion labelled complete_fulltext_read whose cited receipts are all partial blocks BATCH_COMMIT, like other receipt-ledger defects; it does not block landing."""
    try:
        gaps = card_receipt_depth_gaps(repo_root)
    except Exception as error:                           # noqa: BLE001 - reported, not raised
        findings.append(Finding("INFO", "CARD_RECEIPT_DEPTH_UNCHECKED", f"the card receipt-depth check could not run: {type(error).__name__}: {error}"))
        return
    if gaps:
        ids = sorted({assertion for _, assertion, _ in gaps})
        findings.append(Finding(
            "BLOCK_BATCH_COMMIT", "CARD_RECEIPT_DEPTH",
            f"{len(ids)} assertion(s) labelled complete_fulltext_read cite no complete receipt in the ledger: " + ", ".join(ids)
            + " (" + "; ".join(f"{path.rsplit('/', 1)[-1]}:{assertion} -> {receipt}" for path, assertion, receipt in gaps) + ")"))


def _check_locator_propagation(findings, repo_root):
    """Corrections that have not reached the persisted locator they retire (P5, 2026-09-14).

    Never blocks: an OPEN obligation is work owed by a science actor through the contradiction
    procedure, and a cross-check that cannot run has found nothing. The logic lives in
    `locator_propagation.py`; this maps its states onto LINT severities.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    try:
        import locator_propagation as lp  # noqa: PLC0415
        from pathlib import Path  # noqa: PLC0415
        result = lp.scan(Path(repo_root), "wwox")
    except Exception as error:                           # noqa: BLE001 — reported, not raised
        findings.append(Finding(
            "INFO", "LOCATOR_PROPAGATION_UNCHECKED",
            f"the locator-propagation scan could not run: {type(error).__name__}: {error}"))
        return
    codes = {lp.OPEN: "LOCATOR_PROPAGATION_OPEN",
             lp.UNDECLARED_DISCHARGE: "LOCATOR_PROPAGATION_UNDECLARED",
             lp.UNRESOLVABLE: "LOCATOR_PROPAGATION_UNRESOLVABLE"}
    for item in result.obligations:
        if item.state in codes:
            findings.append(Finding("WARN_BUT_PROCEED", codes[item.state], item.line()))
    for where in result.malformed:
        findings.append(Finding("WARN_BUT_PROCEED", "LOCATOR_PROPAGATION_MALFORMED", where))
    if result.obligations or result.malformed:
        findings.append(Finding("INFO", "LOCATOR_PROPAGATION", result.summary()))


def _check_lit_statuses(findings, log_text, grandfathered):
    """LIT `Status` against the log's own `## Status vocabulary` table (P9a, 2026-09-14).

    The vocabulary is read from the table, never restated here. A record outside it that is
    grandfathered by identity AND exact value (`lit_status_legacy.json`) warns until migrated;
    anything else outside it blocks BATCH_COMMIT, because a new value is new sprawl.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    import lit_status  # noqa: PLC0415
    records = lit_status.validate(log_text)
    if not records:
        if growth_anchors.HEADINGS["literature"].search(log_text):
            findings.append(Finding("INFO", "LIT_STATUS_UNCHECKED",
                                    "the literature log has records but no `## Status vocabulary` table"))
        return
    legacy: dict[str, int] = {}
    for record in records:
        if record.kind == lit_status.VALID:
            continue
        if grandfathered.get(record.record) == record.fingerprint:
            legacy[record.kind] = legacy.get(record.kind, 0) + 1
            continue
        findings.append(Finding(
            "BLOCK_BATCH_COMMIT", "INVALID_LIT_STATUS",
            f"{record.record}: `{record.fingerprint}` is {record.kind} against the log's Status "
            f"vocabulary table and is not grandfathered"))
    if legacy:
        findings.append(Finding(
            "WARN_BUT_PROCEED", "LIT_STATUS_LEGACY",
            f"{sum(legacy.values())} grandfathered LIT record(s) outside the Status vocabulary ("
            + ", ".join(f"{k}: {v}" for k, v in sorted(legacy.items()))
            + "). `lit_status.py migrate --log <log>` prints the conservative migration; "
              "applying it is a BATCH_COMMIT act"))
    stale = sorted(set(grandfathered) - {r.record for r in records if r.kind != lit_status.VALID})
    if stale:
        findings.append(Finding(
            "INFO", "LIT_STATUS_SNAPSHOT_STALE",
            f"{len(stale)} grandfathered record(s) are now valid or gone; regenerate "
            "lit_status_legacy.json with `lit_status.py snapshot --write-json`"))


def claim_paper_findings(claims_text, paper_ids, corpus_ids=None):
    corpus_ids = corpus_ids or set()
    findings = []
    for cid, bodies in split_blocks(claims_text, "CLAIM").items():
        for body in bodies:
            refs = WIKILINK_PAPER.findall(body)
            corpus_refs = WIKILINK_CORPUS.findall(body)
            if not refs and not corpus_refs:
                src = field(body, "Source")
                status = (field(body, "Status") or "").strip().lower()
                if src and status == "background only":
                    # A 'background only' claim (framing/non-operational IPOTESI) does not
                    # require anchoring to a PAPER, just as background_only papers are exempt
                    # from the claim-link (wikilink_schema §2.1). INFO only.
                    findings.append(Finding("INFO", "MISSING_WIKILINK",
                                            f"CLAIM {cid}: background only, PAPER wikilink not required"))
                elif src:
                    # Support declared in prose (e.g. a corpus-paper not yet promoted to a PAPER
                    # entry): a pending wikilink retrofit, not an orphan.
                    findings.append(Finding("WARN_BUT_PROCEED", "MISSING_WIKILINK",
                                            f"CLAIM {cid}: prose support, PAPER wikilink missing"))
                else:
                    findings.append(Finding("BLOCK_BATCH_COMMIT", "CLAIM_NO_PAPER",
                                            f"CLAIM {cid}: no supporting paper"))
            for ref in refs:
                if ref not in paper_ids:
                    findings.append(Finding("BLOCK_BATCH_COMMIT", "DANGLING_WIKILINK",
                                            f"CLAIM {cid}: PAPER {ref} does not exist"))
            for ref in corpus_refs:
                if ref not in corpus_ids:
                    findings.append(Finding("BLOCK_BATCH_COMMIT", "DANGLING_WIKILINK",
                                            f"CLAIM {cid}: CORPUS P{ref} does not exist"))
    return findings


def _check_publication_integrity_claims(findings, repo_root, claims_text, papers_text):
    """Block promotion when a canonical claim links to a held PubMed record.

    The generated queue is an audit surface, not an authority: printing
    `PUBLICATION_INTEGRITY_HOLD` there cannot by itself stop a `BATCH_COMMIT`. This check
    closes that last mile while keeping the scope precise. A retracted paper may remain in
    the registry for audit; what is forbidden is using its PAPER entry to support a claim.
    Expressions of concern receive the same temporary promotion hold. Ordinary errata do
    not.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    if here not in sys.path:
        sys.path.insert(0, here)
    import batch_queue  # noqa: PLC0415 - shared integrity vocabulary and seed reader
    import growth_anchors  # noqa: PLC0415 - the single definition of a record heading

    registries = os.path.join(repo_root, "disease-models/wwox/registries")
    if not os.path.isdir(registries):
        return
    seeds, _ = batch_queue.load_seeds(Path(registries))
    held = {
        seed.get("pmid", ""): batch_queue._integrity(seed)
        for seed in seeds
        if batch_queue._eligibility(batch_queue._integrity(seed)) == batch_queue.HOLD
    }
    held.pop("", None)
    if not held:
        return

    # 🔴 Two separate scoping defects, both reproduced 2026-08-06.
    #
    # `owned` collected EVERY PMID in the Identifier field, and that field legitimately
    # carries cross-references — a retraction notice's own record names the paper it
    # retracts. So a claim citing the retraction notice, which is the single most
    # appropriate source for "this was retracted", produced BLOCK_BATCH_COMMIT and halted
    # the commit workflow. `_integrity` gets the notice-versus-affected distinction right
    # and this threw it away one function later. Only the FIRST identifier on the line is
    # the record's own.
    #
    # And the scan covered `## PAPER` blocks only, while two of the live held records —
    # PMID 32606933 and 26041563 — exist as `CORPUS` placeholders, which claims already
    # wikilink. The gate was blind to the exact record type the retracted papers live in.
    # `split_blocks` requires a numeric id, so it cannot see `CORPUS P310` at all.
    #
    # This was fixed here with a locally-written regex, which made it the fifth private copy
    # of "what a record heading looks like" — and on 2026-08-08 the shortest of those five
    # copies was found to be silently mis-parsing the registry. The conventions now come from
    # `growth_anchors.RECORD_PATTERNS`, so a new one reaches every consumer at once.
    marks = list(PAPER_REGISTRY_RECORD.finditer(papers_text))
    record_pmids = {}
    for position, mark in enumerate(marks):
        end = marks[position + 1].start() if position + 1 < len(marks) else len(papers_text)
        identifier = field(papers_text[mark.end():end], "Identifier") or ""
        # Stop at the first separator: everything after it is context, not identity.
        own_part = re.split(r"\s+—|\s+-\s|;|\bnormalized\b", identifier, 1)[0]
        found = re.findall(r"(?i)PMID\s*:?[ ]*(\d{7,8})", own_part) \
            or re.findall(r"(?<!\d)(\d{7,8})(?!\d)", own_part)
        record_id = " ".join(mark.group(1).split())
        record_pmids.setdefault(record_id, set()).update(found[:1])

    for claim_id, bodies in split_blocks(claims_text, "CLAIM").items():
        for body in bodies:
            for paper_id in {
                " ".join(m.split()) for m in PAPER_REGISTRY_WIKILINK.findall(body)
            }:
                for pmid in sorted(record_pmids.get(paper_id, set()) & held.keys()):
                    findings.append(Finding(
                        "BLOCK_BATCH_COMMIT",
                        "CLAIM_CITES_PUBLICATION_INTEGRITY_HOLD",
                        f"CLAIM {claim_id} links {paper_id} / PMID {pmid}, which is "
                        f"under {batch_queue.HOLD} ({held[pmid]}). Audit or remove this "
                        "support before canonical promotion",
                    ))

def lint(repo_root):
    findings = []
    for rel in CURRENTS:
        if not os.path.isfile(os.path.join(repo_root, rel)):
            findings.append(Finding("BLOCK_SYSTEM", "MISSING_CURRENT",
                                    f"Missing current file: {rel}"))
    if not findings:
        working_model = _read(os.path.join(repo_root, CURRENTS[0]))
        claims = _read(os.path.join(repo_root, CURRENTS[1]))
        papers = _read(os.path.join(repo_root, CURRENTS[2]))
        _check_ids_states(findings, claims, "CLAIM", VALID_CLAIM_STATES)
        _check_ids_states(findings, papers, "PAPER", VALID_PAPER_STATES)
        findings.extend(working_model_claim_mirror_findings(working_model, claims))
        paper_ids = set(parse_ids(papers, "PAPER"))
        corpus_ids = set(parse_corpus_ids(papers))
        findings.extend(claim_paper_findings(claims, paper_ids, corpus_ids))
        _check_unlinked_support(findings, claims, papers)
        try:
            import lit_status  # noqa: PLC0415
            _check_lit_statuses(findings, _read(os.path.join(repo_root, CURRENTS[3])),
                                grandfathered=lit_status.load_snapshot())
        except Exception as error:                       # noqa: BLE001 — reported, not raised
            findings.append(Finding(
                "INFO", "LIT_STATUS_UNCHECKED",
                f"the LIT status check could not run: {type(error).__name__}: {error}"))
        # 🔴 This check reaches outside the LINT: it imports `batch_queue`, which pulls the
        # intake skill from `.claude/skills/`, and reads every corpus seed. Any of that can
        # fail for reasons that have nothing to do with the canonical state — a missing skill
        # directory, a malformed seed row — and an uncaught failure exited 1 with EMPTY
        # stdout, no `VERDICT:` line, outside the documented 0/2/3 contract. A gate that
        # dies without a verdict is indistinguishable from a gate that was never run, and it
        # is the integrity check: the one whose silence is least safe to assume benign.
        try:
            _check_publication_integrity_claims(findings, repo_root, claims, papers)
        except SystemExit as error:
            findings.append(Finding(
                "BLOCK_BATCH_COMMIT", "INTEGRITY_CHECK_UNAVAILABLE",
                f"the publication-integrity check could not read the corpus seed: {error}. "
                "Held records cannot be detected, so promotion is blocked until it can run"))
        except Exception as error:                       # noqa: BLE001 — reported, not raised
            findings.append(Finding(
                "BLOCK_BATCH_COMMIT", "INTEGRITY_CHECK_UNAVAILABLE",
                f"the publication-integrity check failed to run: "
                f"{type(error).__name__}: {error}. Held records cannot be detected, so "
                "promotion is blocked until it can run"))
        discovery_path = os.path.join(repo_root, DISCOVERY_LEDGER)
        if os.path.isfile(discovery_path):
            _check_discovery_ids(findings, _read(discovery_path))
        session_log_path = os.path.join(repo_root, SESSION_COMMIT_LOG)
        if os.path.isfile(session_log_path):
            _check_commit_candidate_ids(findings, _read(session_log_path))
        dismissal_path = os.path.join(repo_root, DISMISSAL_LEDGER)
        if os.path.isfile(dismissal_path):
            _check_dismissals(findings, _read(dismissal_path))
        queue_path = os.path.join(repo_root, FULL_TEXT_QUEUE)
        if os.path.isfile(queue_path):
            queue_text = _read(queue_path)
            _check_queue_ids(findings, queue_text)
            _check_queue_identifiers(findings, queue_text)
        _check_fulltext_receipts(findings, repo_root)
        _check_evidence_availability(findings, repo_root)
        _check_locator_propagation(findings, repo_root)
        _check_card_receipt_depth(findings, repo_root)
        _check_sync_epochs(findings, repo_root)
        if not any(item.severity == "BLOCK_SYSTEM" for item in findings):
            _check_session_self_evaluation(findings, repo_root)
    return LintResult(findings)

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    # `default="."` is the cwd defect spelled as an argument default: with no argument
    # this returned PASS from the repository root and BLOCK_SYSTEM from a subdirectory
    # of the same checkout — a false BLOCK, which is the same defect with the sign
    # flipped and trains a reader to disbelieve the gate.
    parser.add_argument("root", nargs="?", default=None,
                        help="repository root (default: derived from the working tree)")
    args = parser.parse_args(argv)
    try:
        root = args.root if args.root else str(repo_root())
    except RootError as exc:
        print(f"LINT UNDERIVABLE: {exc}", file=sys.stderr)
        return 3
    res = lint(root)
    print(f"VERDICT: {res.verdict}")
    for f in res.findings:
        print(f"  [{f.severity}] {f.code}: {f.message}")
    if res.blocks_deepdive:
        print("GATE: BLOCK_SYSTEM — even DEEP_DIVEs are blocked (recovery).")
    elif res.blocks_commit:
        print("GATE: only BATCH_COMMIT blocked — DEEP_DIVEs may proceed.")
    # exit: 3 = BLOCK_SYSTEM, 2 = BLOCK_BATCH_COMMIT, 0 = PASS/WARN
    return 3 if res.blocks_deepdive else 2 if res.blocks_commit else 0


if __name__ == "__main__":
    raise SystemExit(main())
