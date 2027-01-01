"""Build the scientist's navigation graph from one committed tree, without editing a registry."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import posixpath
import re
import subprocess
from collections import Counter
from pathlib import Path, PurePosixPath
import sys

from registry_records import SOURCES, heading_lines, identity_token, parse_record_text

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "graph_curator"))
import consultation
import consultation_context
import memory_decisions
import memory_conflicts

BASE = "disease-models/wwox/"
RESEARCH = BASE + "research/"
LEDGER = consultation_context.RECEIPTS
DRUG = RESEARCH + "drug_repurposing/"
PORTFOLIO = DRUG + "research_portfolio.tsv"
CORRECTIONS = DRUG + "portfolio_corrections.tsv"
QUESTIONS = DRUG + "batch_sci_20261105/map/open_questions_map.tsv"
CHAIN = DRUG + "view/evidence_graph.json"
NEEDS = DRUG + "view/work_order.json"
PATHOGRAPH = BASE + "analysis/data/pathograph_export.jsonl"
ROUTER = "framework/scripts/README.md"
REGISTRIES = {BASE + v: k for k, v in SOURCES.items()}
TOOL = re.compile(r"(?:framework|governance|scripts)(?:/[A-Za-z0-9_.-]+)+\.py\b")
PMID = re.compile(r"\bPMID\s*[:#]?\s*(\d{6,9})\b", re.I)
WIKILINK = re.compile(r"\[\[([a-z_]+_current)#([^\]|]+)(?:\|[^\]]+)?\]\]")
QUALIFIER = re.compile(r"model|genotyp|species|cell|tissue|region|age|stage|tim|endpoint|direction|condition|uncertain|limit|revival|trigger|against|missing|exposure|rescue|priority|status|transfer|pathway|tipo|stato|hypothes|scop", re.I)


def compact(value):
    if isinstance(value, str):
        return value.strip()
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def key(text):
    return hashlib.sha256(text.encode()).hexdigest()[:20]


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.casefold()).strip("-")


def finding_file(path):
    return path.startswith(RESEARCH) and path.endswith(".finding.json")


def selected(path):
    p = PurePosixPath(path)
    return (path in {*REGISTRIES, CHAIN, NEEDS, PATHOGRAPH, ROUTER, PORTFOLIO, CORRECTIONS, QUESTIONS}
            or finding_file(path)
            or (path.startswith(RESEARCH + "deepdive_manifests/") and p.suffix == ".json"
                and p.name.startswith("PMID"))
            or p.parent.as_posix() in (DRUG + "cards", DRUG + "cards_early") and p.name.endswith(".card.json")
            or path.startswith(DRUG + "continuous_compounds/") and p.suffix == ".md"
            or path.startswith(BASE) and p.suffix == ".md" and
            (p.name.endswith("_current.md") and len(p.parts) == 4 or
             p.name in {"mechanism_intervention_map.md", "therapeutic_translation_second_pass.md", "variant_triage_rescuability.md"})
            or path.startswith(".claude/skills/") and p.name == "SKILL.md")


def tree_blobs(root, revision):
    """One tree ID, regular tracked blobs only. Dirty files, private overlays and symlinks are excluded."""
    commit = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", revision + "^{commit}"], cwd=root, text=True
    ).strip()
    listing = subprocess.check_output(["git", "ls-tree", "-rz", commit], cwd=root)
    files = {}
    for item in listing.split(b"\0"):
        if item:
            meta, name = item.split(b"\t", 1)
            mode, kind, oid = meta.split()
            if kind == b"blob" and mode in (b"100644", b"100755"):
                files[name.decode()] = oid.decode()
    return commit, files


def blobs(root, files, include=selected):
    chosen = [(p, oid) for p, oid in files.items() if include(p)]
    ids = "".join(oid + "\n" for _, oid in chosen).encode()
    raw = io.BytesIO(subprocess.check_output(["git", "cat-file", "--batch"], cwd=root, input=ids))
    for path, oid in chosen:
        blob, kind, size = raw.readline().split()
        if blob.decode() != oid or kind != b"blob":
            raise ValueError("Unexpected Git object for " + path)
        yield path, raw.read(int(size)).decode("utf-8")
        if raw.read(1) != b"\n":
            raise ValueError("Incomplete blob for " + path)


class Graph:
    def __init__(self):
        self.nodes = {}
        self.edges = []
        self.pending = []
        self.coverage = Counter()
        self.aliases = {}
        self.unresolved = Counter()

    def node(self, id_, kind, label, path, *, line=1, anchor="", status="", details=None):
        record = dict(id=id_, kind=kind, label=label, path=path, line=line,
                      anchor=anchor, status=status, details=details or {})
        if id_ in self.nodes and record != self.nodes[id_]:
            raise ValueError("Conflicting source definitions of " + id_)
        self.nodes[id_] = record
        return id_

    def link(self, source, target, relation, basis="", note=""):
        self.pending.append((source, target, relation, basis, note))

    def finish(self):
        edges = set()
        for start, end, kind, basis, note in self.pending:
            start, end = self.aliases.get(start, start), self.aliases.get(end, end)
            if start in self.nodes and end in self.nodes:
                edges.add((start, end, kind, basis, note))
            else:
                self.unresolved[kind] += 1
        # Put deposited objections and qualifications in bounded previews, in both directions.
        priority = {"contradicts": 0, "qualifies": 1, "corrects interpretation": 2}
        self.edges = sorted(edges, key=lambda edge: (priority.get(edge[2], 3), edge))

    def references(self, node, body, basis):
        for tool in sorted(set(TOOL.findall(body))):
            self.link(node, "tool:" + tool, "documented analysis tool", basis)
        for stem, name in WIKILINK.findall(body):
            self.link(node, stem + ":" + (identity_token(name) or name), "document reference", basis)
        for pmid in sorted(set(PMID.findall(body))):
            self.link(node, "PMID:" + pmid, "PMID mentioned", basis)


def registries(g, path, body):
    stem = REGISTRIES[path]
    for record in parse_record_text(stem, path, body):
        if record.kind != "record":
            continue
        identity = record.identity_id or record.record_id
        nid = stem + ":" + identity
        if nid in g.nodes:
            nid += ":" + key(record.record_id)
        fields = dict(record.fields())
        label = fields.get("Title", record.record_id)
        details = {k: v for k, v in fields.items() if QUALIFIER.search(k)}
        if stem == "dismissal_ledger_current":
            details["dismissal_steps"] = memory_decisions.dismissal(record)
        g.node(nid, stem.removesuffix("_current"), label, path, line=record.line,
               anchor=record.record_id, status=fields.get("Status", ""), details=details)
        g.references(nid, record.match_text, path + "#" + record.record_id)
        if stem == "paper_registry_current":
            for p in PMID.findall(record.identity_values()):
                g.link(nid, "PMID:" + p, "paper identity", path)


def pathograph(g, path, body):
    for number, raw in enumerate(body.splitlines(), 1):
        row = json.loads(raw)
        kind = row.get("kind")
        if kind == "claim_node":
            claim = "claim_registry_current:" + row["id"]
            for field, relation in (("evidential_papers", "declared evidence"),
                                    ("cross_reference_papers", "cross-reference only")):
                for paper in row[field]:
                    g.link(claim, "paper_registry_current:" + paper, relation, path + ":" + str(number))
        elif kind == "claim_to_record_link":
            g.link("claim_registry_current:" + row["source"],
                   row["registry"] + ":" + (identity_token(row["record"]) or row["record"]),
                   "declared record link", path + ":" + str(number))
        elif kind == "claim_edge":
            for direction in row["directions_declared"]:
                a, b = direction.split(" -> ")
                g.link("claim_registry_current:" + a, "claim_registry_current:" + b,
                       row["relation_type"], path + ":" + str(number), row["relation_type_basis"])
        elif kind == "relational_proposition":
            ident = row["candidate_id"]
            g.node(ident, "relation candidate", row["text"], path, line=number,
                   anchor=row["source_ref"], status=row["review_state"],
                   details={"lexical cue": row["connective"], "endpoint identification": "unresolved"})
            for claim in row["bound_claims"]:
                g.link(ident, "claim_registry_current:" + claim, "indexed under claim", path)
            ref = row["source_ref"]
            if row["source_kind"] == "claim_title" and row["bound_claims"]:
                ref = "claim_registry_current:" + row["bound_claims"][0]
            elif row["source_kind"] == "working_model_mirror_title":
                ref = "working_model_current:BLOCK 2"
            g.link(ident, ref, "extracted from", row["source_ref"])


def ledger_rows(root, files):
    """One validated, revision-bound read for navigational and evidence uses."""
    if LEDGER not in files:
        return []
    from fulltext_receipts import active_receipts, validate_ledger_chain
    raw = subprocess.check_output(["git", "cat-file", "blob", files[LEDGER]], cwd=root)
    pairs = [(i, json.loads(line)) for i, line in enumerate(raw.splitlines(), 1) if line.strip()]
    rows = [r for _, r in pairs]
    if validate_ledger_chain(rows):
        return []
    lines = {r["event_id"]: i for i, r in pairs}
    return [(lines[r["event_id"]], r) for r in active_receipts(rows)
            if r.get("record_kind") == "contemporaneous_receipt"]


def verified_receipts(root, files, pairs=None):
    if pairs is None:
        pairs = ledger_rows(root, files)
    return {r["event_id"]: r for _, r in pairs
            if r.get("evidence_depth") in ("partial_fulltext_read", "complete_fulltext_read")}


def manifest(g, path, body, receipts=None):
    data = json.loads(body)
    pmid = str(data.get("pmid") or PurePosixPath(path).stem.removeprefix("PMID"))
    paper = g.node("PMID:" + pmid, "paper evidence", "PMID " + pmid, path,
                   details={k: data[k] for k in ("doi", "receipt") if data.get(k)})
    receipt = (receipts or {}).get(data.get("receipt"), {})
    artifacts = {a.get("path"): a.get("sha256") for a in data.get("source_artifacts", [])
                 if isinstance(a, dict)}
    source = receipt.get("source_locator")
    verified = (source and str(receipt.get("study_id", {}).get("pmid")) == pmid
                and receipt.get("source_fingerprint") and artifacts.get(source) == receipt["source_fingerprint"])
    loc = data.get("verbatim_locators") or {}
    entries = loc.get("entries", []) if isinstance(loc, dict) else loc
    for i, entry in enumerate(entries):
        if not isinstance(entry, dict):
            continue
        pointer = "entries[" + str(i) + "]"
        anchor = compact(entry.get("anchor", ""))
        quote = compact(entry.get("snippet", ""))
        nid = paper + ":" + key(anchor + "\n" + quote)
        if nid in g.nodes:
            nid += ":" + str(i)
        details = {k: entry[k] for k in ("surface", "anchor", "snippet", "panel_text_relation", "found_or_sought",
                                          "contradicts_needle", "qualifies_needle", "method", "comparator",
                                          "sample_size", "denominator") if entry.get(k)}
        if (verified and entry.get("artifact") == source and anchor and quote
                and (entry.get("surface") != "figure" or receipt.get("coverage", {}).get("figures") == "read")):
            details["receipt_bound"] = True
        g.node(nid, "source locator", compact(entry.get("proposition") or anchor or pointer),
               path, anchor=pointer, details=details, status="recorded locator")
        g.aliases[path + "|" + pointer] = nid
        g.link(nid, paper, "located in paper", path + "|" + pointer)
        for relation in ("contradicts", "qualifies"):
            if entry.get(relation):
                g.link(nid, path + "|" + str(entry[relation]), relation, path + "|" + pointer)
        # A `contradicts_locator` that names ANOTHER entry is a correction of that entry: the same
        # "contradicts" relation, carrying the declared words, so the corrected entry can point to it
        # wherever edges are shown. A declaration that names the entry itself is that entry's own
        # revision note (359 of the 360 in the corpus on 2026-12-19) and is not a pointer to anything.
        declared = entry.get("contradicts_locator")
        if isinstance(declared, dict) and isinstance(declared.get("entry"), int) \
                and not isinstance(declared["entry"], bool):
            where = declared.get("manifest")
            target = (where if isinstance(where, str) and where else path) + "|entries[" + str(declared["entry"]) + "]"
            if target != path + "|" + pointer:
                g.link(nid, target, "contradicts", path + "|" + pointer, compact(declared.get("what_changed", "")))


def assertion_locators(locator):
    """Match only explicit entry lists directly following their own paper."""
    pattern = (r"(?<![\w/])(?:" + re.escape(RESEARCH) + r")?(deepdive_manifests/PMID\d+\.json)"
               r"\s+(?:verbatim_locators[. ])?entr(?:ies|y)"
               r"(\[\d+\](?:,\s*\[\d+\])*|\s+\d+(?:(?:,\s*| and (?:entry )?)\d+)*)"
               r"(?=\s*(?:$|[;(]))")
    for match in re.finditer(pattern, locator):
        for index in re.findall(r"\d+", match[2]):
            yield RESEARCH + match[1] + "|entries[" + index + "]"


def card(g, path, body):
    d = json.loads(body)
    inputs = d.get("input", {})
    cid = "card:" + PurePosixPath(path).name.split(".card.json")[0]
    name = inputs.get("candidate", {}).get("name", cid)
    if "input_sha256" in d:
        raw = json.dumps(inputs, sort_keys=True, ensure_ascii=False, allow_nan=False).encode()
        if d["input_sha256"] != hashlib.sha256(raw).hexdigest():
            raise ValueError(f"{path}: input digest mismatch")
    if "disease_assertion" in inputs and "disease_assertions" in inputs:
        raise ValueError(f"{path}: conflicting disease assertion formats")
    diseases = ([inputs["disease_assertion"]] if "disease_assertion" in inputs
                else inputs.get("disease_assertions", []))
    drugs = inputs.get("drug_assertions", [])
    if any(row.get("withdrawn") or row.get("superseded_by") for row in [d, inputs, *diseases, *drugs]):
        raise ValueError(f"{path}: rebuild the card from current assertions")
    ids = [row["id"] for row in diseases + drugs]
    if len(set(ids)) != len(ids):
        raise ValueError(f"{path}: duplicate assertion ID")
    details = {k: d[k] for k in ("directional_summary", "p4_fields", "translation", "next_step",
                                  "limits", "assessment", "input_sha256") if d.get(k)}
    for k in ("evidence_against", "not_known", "bridge_gaps_exposed"):
        if inputs.get(k):
            details[k] = inputs[k]
    g.node(cid, "intervention card", name, path, status=d.get("epistemic_status", ""), details=details)
    for group, rows in (("disease_assertions", diseases), ("drug_assertions", drugs)):
        for a in rows:
            nid = cid + ":" + a["id"]
            g.node(nid, group.replace("_", " "), compact(a.get("target_id") or a["id"]), path,
                   anchor=a["id"], status=compact(a.get("direction", "unknown")), details=a)
            g.link(cid, nid, "declared assertion", path)
            context = a.get("context") or {}
            for dimension, value in context.items():
                if value:
                    label = compact(value)
                    ctx = "context:" + dimension + ":" + key(label)
                    if ctx not in g.nodes:
                        g.node(ctx, "experimental context", label, path, anchor=a["id"], status=dimension)
                    g.link(nid, ctx, "in context: " + dimension, path + "#" + a["id"])
            locator = compact(a.get("locator", ""))
            for pointer in assertion_locators(locator):
                g.link(nid, pointer, "cites locator", locator)
            g.references(nid, compact(a), path + "#" + a["id"])
    for i, outcome in enumerate(d.get("endpoint_outcomes", [])):
        oid = cid + ":outcome:" + key(compact(outcome["question"]))
        g.node(oid, "endpoint comparison", compact(outcome["question"][0]), path,
               anchor="endpoint_outcomes[" + str(i) + "]", status=", ".join(outcome["statuses"]), details=outcome)
        g.link(cid, oid, "comparison in declared context", path)
        for aid in outcome.get("assertion_ids", []):
            g.link(oid, cid + ":" + aid, "compares assertion", path)


def chains(g, path, body):
    d = json.loads(body)
    for chain in d["chains"]:
        cid = "chain:" + chain["id"]
        g.node(cid, "evidence chain", chain["title"], path, anchor=chain["id"], status=chain["state"],
               details={"question": chain["question"]})
        for item in chain["nodes"]:
            nid = cid + ":" + item["id"]
            g.node(nid, item["col"], item["label"], path, anchor=nid, status=item.get("scope", "unknown"),
                   details={k: v for k, v in item.items() if k not in ("id", "col", "label")})
            g.link(cid, nid, "chain member", path + "#" + cid)
            for k, prefix in (("pmids", "PMID:"), ("cards", "card:"), ("needs", "need:")):
                for ref in item.get(k, []):
                    g.link(nid, prefix + ref, "source reference", path)
        for edge in chain["edges"]:
            g.link(cid + ":" + edge["from"], cid + ":" + edge["to"], edge["type"],
                   edge["source"], edge.get("note", ""))


def dossier_decision(section):
    """Read an explicit decision and source from the existing dossier."""
    fields = dict(re.findall(r"^- \*\*([A-Za-z ]+):\*\* (.+)$", section, re.M))
    link = re.fullmatch(r"\[([^\]]+)\]\((https://[^\s)<>]+)\)", fields.get("Source", ""))
    locator = fields.get("Atlas locator", "").strip("`")
    availability = fields.get("Availability", "").casefold()
    if not (link and fields.get("Outcome") and fields.get("Evidence limit")
            and availability in {"available", "partial", "unavailable"}):
        raise ValueError("Decision evidence needs an outcome, availability, limit and HTTPS source")
    if locator and not re.fullmatch(r"PMID:\d{6,9}:[0-9a-f]{20}(?::\d+)?", locator):
        raise ValueError("Expected an exact Atlas source locator ID")
    return {
        "outcome": fields["Outcome"],
        "availability": availability,
        "note": fields["Evidence limit"],
        "source": {"label": link[1], "url": link[2], "locator": locator},
        "goal": fields.get("Goal", "").casefold(),
    }


def attach_dossier_decisions(g):
    for start, end, relation, _, _ in g.edges:
        if relation != "dossier evidence":
            continue
        node, dossier = g.nodes[start], g.nodes[end]
        evidence = dossier["details"].get("decision_evidence")
        if not evidence:
            continue
        locator = evidence["source"]["locator"]
        if locator and g.nodes.get(locator, {}).get("kind") != "source locator":
            # Keep the publisher citation if a revised reading removed this locator.
            evidence["source"]["locator"] = ""
        if node["details"].get("decision_evidence", {}).get("source"):
            raise ValueError("More than one decision evidence dossier for " + start)
        node["details"]["decision_evidence"] = evidence


def frontiers(g, path, body):
    if path == NEEDS:
        for e in json.loads(body)["entries"]:
            nid = "need:" + e["need"]
            details = {k: e[k] for k in ("would_change", "window_state", "data", "feasibility", "date") if k in e}
            details["decision_evidence"] = {"outcome": compact(e.get("would_change") or ""), "availability": "unrecorded"}
            g.node(nid, "research need", e["question"], path, anchor=e["need"],
                   status=" · ".join(w["state"] for w in e.get("window_state") or []), details=details)
            for c in e["cards"]:
                g.link(nid, "card:" + c, "candidate for question", path)
        return
    for i, row in enumerate(csv.DictReader(io.StringIO(body), delimiter="\t"), 2):
        portfolio = path == PORTFOLIO
        nid = row["id" if portfolio else "qid"]
        title = row["opportunity" if portfolio else "question_text_max300"]
        details = {k: v for k, v in row.items() if v and k not in
                   ("id", "qid", "opportunity", "question_text_max300", "claimed_by", "mandate_id")}
        if row["status"].casefold() not in {"concluded", "done", "closed", "cancelled", "superseded"}:
            decision = row.get("decision" if portfolio else "decision_at_stake_max200", "")
            details["decision_evidence"] = {"decision": decision, "availability": "unrecorded"}
        g.node(nid, "research portfolio" if portfolio else "open question", title, path, line=i,
               status=row["status"], details=details)
        g.references(nid, compact(row), path + ":" + str(i))
        for ref in re.findall(r"\b(?:RP|WO)-\d+\b", compact(row)):
            if ref != nid:
                g.link(nid, ref, "mentioned decision", path)


def sections(g, path, body):
    p = PurePosixPath(path)
    dossier = path.startswith(DRUG + "continuous_compounds/")
    family = "compound dossier" if dossier else "research record"
    headings = heading_lines(body)
    title = next((h[3] for h in headings if h[2] == 1), p.stem)
    doc = "doc:" + path
    g.node(doc, family, title, path)
    if dossier and p.parent.name != "continuous_compounds":
        c = p.parent.relative_to(DRUG + "continuous_compounds").parts[0]
        cid = "compound:" + c
        if cid not in g.nodes:
            g.node(cid, "compound", c.replace("_", " "), DRUG + "continuous_compounds/" + c)
        g.link(cid, doc, "dossier", path)
    for j, (offset, line, level, label) in enumerate(headings):
        if level == 1:
            continue
        end = headings[j + 1][0] if j + 1 < len(headings) else len(body)
        paragraph = body[offset:end].split("\n", 1)[-1].strip()
        if dossier and label == "Decision evidence":
            g.nodes[doc]["details"]["decision_evidence"] = dossier_decision(paragraph)
        nid = doc + "#" + key(label)
        if nid in g.nodes:
            nid += ":" + str(line)
        # Preserve the source span for the full result; the preview is navigation only.
        g.node(nid, "dossier section" if dossier else "research section", label, path, line=line,
               anchor=label, details={"excerpt": paragraph[:650], "section_chars": len(paragraph)})
        g.link(doc, nid, "contains section", path)
        g.references(nid, paragraph, path + ":" + str(line))


def capabilities(g, path, body, files):
    if path != ROUTER:
        title = PurePosixPath(path).parent.name
        description = re.search(r"^description:\s*(.+)$", body, re.M)
        g.node("skill:" + title, "skill", title, path,
               details={"purpose": description[1].strip("'\"")} if description else {})
        for tool in sorted(set(TOOL.findall(body))):
            g.link("skill:" + title, "tool:" + tool, "references tool", path)
        return
    topic = ""
    for number, line in enumerate(body.splitlines(), 1):
        if line.startswith("## "):
            topic = line.lstrip("# ").strip()
        if not line.startswith("|") or topic.startswith("13 "):
            continue
        tools = sorted(set(TOOL.findall(line)))
        for tool in tools:
            if tool not in files or "/test_" in tool:
                continue
            nid = "tool:" + tool
            if nid not in g.nodes:
                g.node(nid, "tool", PurePosixPath(tool).stem, tool,
                       details={"purpose": line.split("|")[1].strip(), "routing": ROUTER + ":" + str(number)})
            gid = "capability:" + topic
            g.node(gid, "capability group", topic, path, anchor=topic)
            g.link(gid, nid, "routes to", path + ":" + str(number))


def portfolio_notes(g, files):
    """Route existing declarations even before a scientist classifies a result."""
    notes = {}
    for rp in list(g.nodes.values()):
        if rp["kind"] != "research portfolio":
            continue
        for item in rp["details"].get("sources", "").split(";"):
            name = item.strip().split("#")[0].strip()
            paths = [base + name for base in ("", DRUG, DRUG + "advisor_pilot_20261113/")]
            matches = {path for path in paths if path in files and path.startswith(RESEARCH)
                       and path.endswith(".md") and not selected(path)}
            if len(matches) != 1:
                continue
            path = matches.pop()
            nid = "note:" + key(path)
            if path not in notes:
                notes[path] = g.node(nid, "portfolio source", PurePosixPath(path).name,
                                     path, status="Source link only")
            g.link(rp["id"], nid, "lists source", PORTFOLIO + ":" + str(rp["line"]))
    return notes


def evidence_sets(row, path):
    sets = row.get("evidence_sets", [])
    if (not isinstance(sets, list) or len(sets) > 32
            or not all(isinstance(k, str) and re.fullmatch(r"[a-z0-9][a-z0-9-]{0,95}", k) for k in sets)
            or len(sets) != len(set(sets))):
        raise ValueError(f"{path}: invalid evidence_sets")
    return sets


def classified_findings(g, records, files, root, citations=None):
    """Only explicit, version-bound statements may create scientific navigation edges."""
    notes = portfolio_notes(g, files)
    current = set()
    seen = set()
    review = {}
    for path, row in records:
        def field(name):
            value = row.get(name)
            if not isinstance(value, str) or not value.strip() or len(value) > 600:
                raise ValueError(f"{path}: missing or invalid {name}")
            return value.strip()

        name, ident = field("source"), field("id")
        pmid = field("pmid") if "pmid" in row else None
        level, depth = field("classification"), field("reading_depth")
        rp = field("portfolio") if "portfolio" in row else None
        line = row.get("line")
        topics, related = row.get("topics"), row.get("related", [])
        if (not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,80}", ident)
                or (pmid and not re.fullmatch(r"[0-9]{6,9}", pmid))
                or (rp and not re.fullmatch(r"RP-\d+", rp))
                or not name.endswith(".md") or PurePosixPath(name).name != name
                or type(line) is not int or line < 1
                or level not in {"DATA", "INFERENCE", "HYPOTHESIS", "EXPANSION"}
                or depth not in {"abstract_only", "queried_not_full_read", "partial_fulltext_read",
                                 "complete_fulltext_read", "dataset_only"}
                or not isinstance(topics, list) or not topics or not isinstance(related, list)
                or not all(isinstance(t, str) and slug(t) and len(t) <= 100 for t in topics + related)):
            raise ValueError(f"{path}: invalid finding identity, scope or topics")
        source = str(PurePosixPath(path).with_name(name))
        if ident in seen:
            raise ValueError(f"{path}: duplicate finding ID {ident}")
        seen.add(ident)
        if row.get("withdrawn") or row.get("superseded_by"):
            review[source] = "Inactive classification. Review the current source and any replacement."
            g.unresolved["finding needs review"] += 1
            continue
        if files.get(source) != field("source_blob") or (rp and rp not in g.nodes):
            review[source] = "Source changed or portfolio reference missing"
            g.unresolved["finding needs review"] += 1
            continue
        body = subprocess.check_output(
            ["git", "cat-file", "blob", files[source]], cwd=root
        ).decode("utf-8")
        if line > len(body.splitlines()) or (pmid and pmid not in PMID.findall(body)):
            review[source] = "Check finding locator or PMID against the source"
            g.unresolved["finding needs review"] += 1
            continue
        current.add(source)
        details = dict(context=field("context"), endpoint=field("endpoint"),
                       evidence_scope=field("limits"), epistemic_status=level,
                       reading_depth=depth, target_id=" / ".join(topics),
                       classification_file=path)
        # Public, reviewed metadata only. One analysis can reuse several inputs.
        # Do not infer independence from a missing key or from distinct analysis IDs.
        details["source_blob"] = files[source]
        if citations is not None and source not in citations:
            citations[source] = list(consultation_context.cited_supplements(body))
        mentions = memory_conflicts.extract(body)
        if mentions:
            details["phase_mentions"] = mentions
        dossier_notes = consultation.annotations(body.splitlines(), "finding:" + ident)
        if dossier_notes:
            details["dossier_notes"] = dossier_notes
        if pmid:
            details["figure_citation"] = consultation.figure_citation(body.splitlines()[line - 1], pmid)
        for key in ("attribution", "version"):
            if key in row:
                value = field(key)
                if len(value) > (160 if key == "attribution" else 40) or not value.isprintable():
                    raise ValueError(f"{path}: invalid public {key}")
                details[key] = value
        if not isinstance(row.get("show_limits", False), bool):
            raise ValueError(f"{path}: show_limits must be boolean")
        if row.get("show_limits"):
            details["show_limits"] = True
        sets = evidence_sets(row, path)
        if sets:
            details["evidence_sets"] = sorted(sets)
        nid = g.node("finding:" + ident, "classified finding", field("finding"),
                     source, line=line, status=level, details=details)
        note = level + " · " + details["evidence_scope"]
        for key in sorted(sets):
            sid = "evidence-set:" + key
            if sid not in g.nodes:
                g.node(sid, "evidence set", key, path,
                       status="Shared source material. Count biological replication separately.")
            g.link(nid, sid, "analyses input", path, note)
        if pmid:
            g.link(nid, "PMID:" + pmid, "analysis linked to study", path, note)
        if rp:
            g.link(rp, nid, "classified finding", path, note)
        if source in notes:
            g.link(nid, notes[source], "documented in", path)
        for label in topics:
            topic = "topic:" + slug(label)
            if topic not in g.nodes:
                g.node(topic, "research topic", label, path, status="Navigation only")
            elif g.nodes[topic]["label"].casefold() != label.casefold():
                raise ValueError(f"{path}: ambiguous topic {label}")
            g.link(nid, topic, "indexed under topic", path, note)
        for other in related:
            g.link(nid, other, "related question only", path, note)
        for pointer in assertion_locators(compact(row.get("locator", ""))):
            g.link(nid, pointer, "cites locator", path)
    for path in notes.keys() - current:
        review.setdefault(path, "Portfolio source without a classified finding")
    g.coverage["classified findings"] = len(records) - g.unresolved.get("finding needs review", 0)
    return dict(sorted(review.items()))


def correction_digest(details, fields):
    """Bind the editorial review to the named RP fields, independently of other rows."""
    data = {key: details.get(key, "") for key in fields}
    return hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def reviewed_corrections(g, body, review):
    """Expose reviewed wording separately from lexical hints and scientific findings."""
    seen, stale = set(), []
    for line, row in enumerate(csv.DictReader(io.StringIO(body), delimiter="\t"), 2):
        rp, text = row["id"], row["correction"]
        fields = row["fields"].split(",")
        if (not re.fullmatch(r"RP-\d+", rp) or rp in seen or not text.strip() or len(text) > 600
                or not set(fields) <= {"why_now", "next_action", "outcome"}
                or not re.fullmatch(r"[a-f0-9]{64}", row["sha256"])):
            raise ValueError(f"{CORRECTIONS}:{line}: invalid or duplicate review for {rp}")
        seen.add(rp)
        item = g.nodes.get(rp)
        if (not item or item["path"] != PORTFOLIO
                or correction_digest(item["details"], fields) != row["sha256"]):
            stale.append(rp)
            continue
        item["details"]["reviewed_correction"] = text
        node = g.node("correction:" + rp, "reviewed correction", text, CORRECTIONS,
                      line=line, status="Portfolio review",
                      details={"source_fields": row["fields"], "context": rp})
        g.link(node, rp, "corrects interpretation", f"{PORTFOLIO}:{item['line']}", row["fields"])
        g.coverage["reviewed corrections"] += 1
    if stale:
        review[PORTFOLIO] = "Recheck reviewed correction fields for " + ", ".join(stale)
        g.unresolved["correction needs review"] += len(stale)


def build(root, commit, files):
    g = Graph()
    findings = []
    corrections = ""
    ledger = ledger_rows(root, files)
    receipts = verified_receipts(root, files, ledger)
    for path, body in blobs(root, files):
        g.coverage["source files"] += 1
        if finding_file(path):
            findings.append((path, json.loads(body)))
        elif path in REGISTRIES:
            registries(g, path, body)
        elif path == DRUG + "continuous_compounds/README.md":
            compound_register(g, path, body, files)
        elif path == PATHOGRAPH:
            pathograph(g, path, body)
        elif path == CHAIN:
            chains(g, path, body)
        elif path == CORRECTIONS:
            corrections = body
        elif path in (PORTFOLIO, QUESTIONS, NEEDS):
            frontiers(g, path, body)
        elif path.endswith(".card.json"):
            card(g, path, body)
        elif "/deepdive_manifests/" in path:
            manifest(g, path, body, receipts)
        elif path == ROUTER or path.endswith("/SKILL.md"):
            capabilities(g, path, body, files)
        else:
            sections(g, path, body)
    citations = {}
    review = classified_findings(g, findings, files, root, citations)
    reviewed_corrections(g, corrections, review)
    # A citation is navigable even if this tree has no matching deep-dive manifest.
    for _, target, _, _, _ in g.pending:
        if re.fullmatch(r"PMID:\d+", target) and target not in g.nodes:
            g.node(target, "bibliographic reference", target.replace(":", " "),
                   "https://pubmed.ncbi.nlm.nih.gov/" + target[5:] + "/",
                   status="citation only in this view")
    hub = g.node("WWOX", "orientation", "WWOX", BASE + "disease_model.md",
                 details={"scope": "Navigational index of declared chains and research strands"})
    for n in list(g.nodes.values()):
        if n["kind"] in ("research strand", "evidence chain"):
            g.link(hub, n["id"], "navigation only", n["path"])
    memory_decisions.link_premises(g)
    g.finish()
    # A linked finding can sort after its source. Use the same targets as finish().
    for start, target, kind, _, _ in g.pending:
        if kind == "related question only" and g.aliases.get(target, target) not in g.nodes:
            review.setdefault(g.nodes[start]["path"], "Check missing related node " + target)
    attach_dossier_decisions(g)
    inactive = {"finding:" + row["id"].strip(): ("withdrawn" if row.get("withdrawn") else "superseded")
                for path, row in findings if row.get("withdrawn") or row.get("superseded_by")}
    return consultation_context.enrich(consultation.attach({"commit": commit, "finding_review": review, "inactive": inactive, "nodes": g.nodes,
                                "edges": g.edges, "coverage": dict(g.coverage),
                                "unresolved": dict(g.unresolved)}), ledger, citations)


def compound_register(g, path, body, files):
    from repurposing_compound_analyses import table
    heading = "| Compound ID | Name | Pathway | Investigation | Research use |"
    inside = False
    for line_no, line in enumerate(body.splitlines(), 1):
        if line.startswith(heading):
            inside = True
            continue
        if not line.startswith("|"):
            inside = False
        if not inside or line.startswith("|---"):
            continue
        for cells in table(line, 9):
            ident, name, pathway, investigation, purpose, rationale, uncertain, test, evidence = cells
            cid = "compound:" + ident
            nid = "comparison:" + ident
            if cid not in g.nodes:
                g.node(cid, "compound", name, path, line=line_no)
            g.node(nid, "compound comparison", name, path, line=line_no, status=purpose, details={
                "pathway": pathway, "rationale": rationale, "uncertainty": uncertain,
                "what changes the decision": test, "evidence": evidence,
                "decision_evidence": {"outcome": test, "availability": "unrecorded"}})
            g.link(cid, nid, "research comparison", path + ":" + str(line_no))
            for kind, value in (("research strand", pathway), ("investigation", investigation)):
                target = kind + ":" + value
                if target not in g.nodes:
                    g.node(target, kind, value, path, line=line_no)
                g.link(nid, target, "listed under", path + ":" + str(line_no))
            for target in re.findall(r"\]\(([^() #]+)(?:#[^()]*)?\)", evidence):
                resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), target))
                if resolved not in files:
                    continue
                ref = "doc:" + resolved
                if not selected(resolved):
                    ref = "source:" + resolved
                    if ref not in g.nodes:
                        g.node(ref, "source document", PurePosixPath(resolved).name, resolved)
                g.link(nid, ref, "dossier evidence", path + ":" + str(line_no))
            g.references(nid, " ".join(cells), path)
