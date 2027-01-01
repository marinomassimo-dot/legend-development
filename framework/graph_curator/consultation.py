"""Optional, revision-bound views over the existing public graph and combination reviews."""
from collections import defaultdict
import consultation_context
import memory_decisions
import memory_conflicts
from itertools import combinations
import json
import re

class ConsultationError(ValueError):
    """Fixed, actionable messages for readers. Never include a path or a user value."""


MEMORY_VIEWS = ("why", "revive", "what_if", "turning_points", "conflicts", "analogies")
VIEWS = ("brief", "locators", "evidence", "dependencies", "changes", "history",
         "search", "unresolved", "combination") + MEMORY_VIEWS
# Retrieval hints only. A protein name, a gene symbol and a preparation retain their types.
ALIASES = (
    ("Miro1", "protein", "RHOT1", "gene", "encoded by"),
    ("ubiquinol", "reduced form", "CoQ10", "generic name", "form of"),
    ("ubiquinone", "oxidized form", "CoQ10", "generic name", "form of"),
)
MEASURES = (
    ("second response", "second pulse", "second stimulus", "second train", "paired pulse",
     "seconda risposta", "second impulse"),
    ("recovery of inhibition", "inhibitory recovery", "recovery of inhibitory"),
    ("work", "workload", "matched work", "equal work", "fixed work", "parità di lavoro"),
)
FIGURE = re.compile(r"\b(?:Figs?\.?|Figures?)\s+\d+[A-Za-z]?(?:[–-][A-Za-z0-9]+)?"
                    r"(?:(?:,\s*(?:and\s+)?|\s+and\s+)\d+[A-Za-z]?(?:[–-][A-Za-z0-9]+)?)*",
                    re.I)


def figure_citation(text, pmid):
    """Only take a figure immediately attached to this PMID, within its own passage."""
    if not pmid:
        return ""
    marker = re.search(r"\bPMID\s*[:#]?\s*" + re.escape(pmid) + r"\b", text, re.I)
    if not marker:
        return ""
    tail = text[marker.end():]
    tail = re.sub(r"^\]\(https?://[^)]+\)", "", tail)
    match = FIGURE.match(tail.lstrip(" ,;:"))
    return match.group() if match else ""


def cited_panels(citation):
    """Expand only explicit single panels or letter ranges within one numbered figure."""
    if not citation:
        return set()
    body = re.sub(r"^(?:Figs?\.?|Figures?)\s+", "", citation, flags=re.I)
    panels = set()
    for part in re.split(r"\s*,\s*(?:and\s+)?|\s+and\s+", body):
        match = re.fullmatch(r"(\d+)([A-Za-z])(?:[–-]([A-Za-z]))?", part)
        if not match:
            continue
        number, first, last = match.groups()
        for letter in range(ord(first.upper()), ord((last or first).upper()) + 1):
            panels.add(number + chr(letter))
    return panels


def exact_panel(anchor):
    """Require one unambiguous panel on the locator itself."""
    if not isinstance(anchor, str):
        return None
    match = re.fullmatch(r"(?:Fig(?:ure)?\.?\s*)?(\d+)\s*(?:panel\s*)?([A-Za-z])",
                         anchor.strip(), re.I)
    return match[1] + match[2].upper() if match else None


# Optional inline record. Its unit of meaning is a single authored line.
_FINDING_NOTE = re.compile(r"^\[(finding:[a-z0-9][a-z0-9-]{0,80})\] (?:(\d{4}-\d{2}-\d{2}) )?(\*\*.+)$")
_NOTE_FIELD = re.compile(r"(?:^| )\*\*([^*]+)\.\*\* ")


def finding_note(text, line, finding):
    """Only explicit labels on this finding. No inference from proximity or source order."""
    from datetime import date
    match = _FINDING_NOTE.fullmatch(text)
    if not match or match[1] != finding:
        return []
    info = dict(scope="finding", finding_id=finding, line=line)
    if match[2]:
        try:
            info["reviewed_on"] = date.fromisoformat(match[2]).isoformat()
        except ValueError:
            return []
    content = match[3]
    if memory_decisions._SENSITIVE.search(content):
        return []  # never project a partial rationale
    markers = list(_NOTE_FIELD.finditer(content))
    if not markers or markers[0].start() or content.count("**") != 2 * len(markers):
        return []
    result = []
    for pos, marker in enumerate(markers):
        tag = marker[1].lower()
        end = markers[pos+1].start() if pos+1 < len(markers) else len(content)
        value = content[marker.end():end].strip()
        if not value:
            return []
        item = dict(info, relation=tag, position=pos)
        if tag in ("premise", "assumption", "necessary premise", "contributory premise", "accessory premise"):
            item.update(relation="assumption", role=tag.split()[0] if " " in tag else "unspecified")
        elif tag == "what remains":
            item["relation"] = "boundary"
        elif tag not in ("decision", "correction", "reopen", "alternative", "deferred", "prior", "evidence"):
            return []
        if any(other["relation"] == item["relation"] for other in result):
            return []  # never combine two arguments on one line
        item.update(text=value[:550], truncated=len(value) > 550)
        result.append(item)
    return result


def annotations(lines, finding=None):
    """Distinguish context shared by the dossier from explicitly scoped notes."""
    recorded = defaultdict(list)
    scoped = []
    fence = None
    comment = False
    for line, text in enumerate(lines, 1):
        if fence:
            if fence.fullmatch(text):
                fence = None
            continue
        if comment or "<!--" in text:
            comment = "-->" not in text.split("<!--")[-1]
            continue
        block = re.match(r"^ {0,3}(`{3,}|~{3,})", text)
        if block:
            fence = re.compile(r" {0,3}" + block[1][0] + "{%d,}" % len(block[1]) + r"\s*")
            continue
        if finding and text.startswith("[finding:"):
            scoped.extend(finding_note(text, line, finding))
            continue
        match = re.match(r"^(?:\d+\. )?\*\*(Decision|Risk|Objection|Assumption|Necessary premise|Contributory premise|Accessory premise|Alternative(?: route| mechanism| controls| denominator)?|Rival(?: circuits| that fits)?|Deferred|Correction|Restriction|Comparator change|Unresolved|Reopen|Specificity|Sensitivity|Counterexample)\.\*\* (.+)$",
                         text, re.I)
        if match:
            name, value = match.groups()
            tag = name.lower()
            item = dict(line=line, text=value, relation=tag)
            if tag.endswith(" premise"):
                item.update(relation="assumption", role=tag.split()[0])
            if tag.startswith(("alternative", "rival")):
                tag = "alternative"
                item.update(relation=tag, heading=name)
            recorded[tag].append(item)
    return scoped + [item for tag, items in recorded.items()
            if len(items) == 1 or tag.endswith(" premise") or tag in ("alternative", "deferred")
            for item in items]


def fields(node):
    return node.get("details", node)


def origin(node):
    return {k: node[k] for k in ("id", "path", "line", "anchor") if node.get(k)}


def panel_reference(value):
    """Only numeric figure/table references can enter the low-anchoring index."""
    match = re.fullmatch(r"(?:Supplementary |Extended Data )?(?:Fig(?:ure)?s?\.?|Tables?|Panels?)\s+"
                         r"[Ss]?\d{1,3}[A-Za-z]?(?:[-–][A-Za-z0-9]{1,4})?"
                         r"(?:(?:,\s*(?:and\s+)?|\s+and\s+)[Ss]?\d{1,3}[A-Za-z]?(?:[-–][A-Za-z0-9]{1,4})?)*",
                         str(value).strip(), re.I)
    return match.group() if match else ""


def passages(node):
    """Only declared observation metadata. Avoid verdicts, prose and result-ranked ordering."""
    d = fields(node)
    tag = re.match(r"^(found|sought)\b", str(d.get("found_or_sought", "")).strip(), re.I)
    return {**origin(node), "surface": d.get("surface", ""),
            "panel": panel_reference(d.get("panel", "" if "details" not in node else d.get("anchor", ""))), "status": tag[1].lower() if tag else "unspecified",
            **{k: d[k] for k in ("method", "comparator", "denominator", "sample_size")
               if d.get(k)}}


def attach(graph):
    """Project public links once. Never infer a finding-to-panel link from a paper ID."""
    nodes = graph["nodes"]
    adjacent = defaultdict(list)
    for a, b, relation, basis, note in graph["edges"]:
        if a in nodes and b in nodes:
            adjacent[a].append((b, relation, basis, note))
            if a != b:
                adjacent[b].append((a, relation, basis, note))
    for node in nodes.values():
        d = node["details"]
        if node["kind"] == "dismissal_ledger":
            memory_decisions.attach(node)
            continue
        if node["kind"] not in ("classified finding", "disease assertions", "drug assertions"):
            continue
        links = adjacent[node["id"]]
        papers = [key for key, rel, _, _ in links if rel == "analysis linked to study"]
        locators, objections, assumptions, decisions = [], [], [], []
        checks = []
        for annotation in d.get("dossier_notes", []):
            relation = annotation["relation"]
            item = dict(annotation, path=node["path"])
            item.setdefault("scope", "dossier")
            if item["scope"] == "finding":
                if item["finding_id"] != node["id"]:
                    continue
                item["source_blob"] = d.get("source_blob", "")
                item["finding_version"] = d.get("version", "")
            if relation in ("specificity", "sensitivity", "counterexample"):
                checks.append(item)
            elif relation in ("risk", "objection"):
                objections.append(item)
            elif relation == "assumption":
                assumptions.append(item)
            elif relation in ("decision", "reopen", "alternative", "unresolved", "deferred",
                              "correction", "restriction", "comparator change", "prior", "evidence", "boundary"):
                decisions.append(item)
        for key, relation, basis, note in links:
            other = nodes[key]
            data = other["details"]
            if relation == "cites locator" and other["kind"] == "source locator":
                paper = ":".join(key.split(":")[:2])
                if node["kind"] == "classified finding" and paper not in papers:
                    continue
                if paper not in papers:
                    papers.append(paper)
                row = passages(other)
                receipt = nodes.get(paper, {}).get("details", {}).get("receipt")
                panel = exact_panel(row["panel"])
                match = (row["surface"] == "figure" and panel
                         and panel in cited_panels(d.get("figure_citation", "")))
                if row["status"] == "sought":
                    row["status"] = "sought"
                elif row["status"] == "found" and receipt and data.get("receipt_bound") and match:
                    row["status"] = "verified"
                    row["matched_panel"] = panel
                else:
                    row["status"] = "recorded"
                    if not match:
                        row["verification_gap"] = "Exact cited panel not established"
                    elif not receipt or not data.get("receipt_bound"):
                        row["verification_gap"] = "Reading receipt not bound to this surface"
                    else:
                        row["verification_gap"] = "No explicit found status"
                if receipt and data.get("receipt_bound"):
                    row["receipt"] = receipt
                locators.append(row)
            elif relation in ("contradicts", "qualifies", "corrects interpretation"):
                objections.append({**origin(other), "relation": relation, "basis": basis,
                                   "qualification": note, "context": data.get("context", ""),
                                   "endpoint": data.get("endpoint", "")})
            elif relation in ("depends on assumption", "assumes"):
                if other["kind"] != "documented premise":
                    assumptions.append({**origin(other), "relation": relation, "basis": basis})
            elif relation == "classified finding" and other["kind"] == "research portfolio":
                decisions.append({**origin(other), "scope": "portfolio"})
        if papers and node["kind"] == "classified finding":
            citation = d.get("figure_citation", "")
            confirmed = {r["matched_panel"] for r in locators if r["status"] == "verified"}
            locators.insert(0, {**origin(node), "status": "cited", "pmid": papers[0][5:],
                                "citation": citation, "card": d.get("classification_file", ""),
                                "verified_panels": sorted(confirmed),
                                "unverified_panels": sorted(cited_panels(citation) - confirmed)})
        # The source limit survives a change of explanation. It is a prompt for review.
        # Reprojection after publishing can change graph links but keeps dossier-level mentions.
        locators.extend(row for row in d.get("consultation", {}).get("locators", [])
                        if row.get("status") == "receipt mention")
        # Reproject only previously screened, explicitly linked denominator metadata.
        d["consultation"] = dict(
            phase_mentions=d.get("consultation", {}).get("phase_mentions", []),
            locators=locators, objections=objections, checks=checks, families=d.get("evidence_sets", []),
            assumptions=assumptions, decision=decisions, unresolved=compact(node).get("evidence_scope", ""),
            papers=papers, source_blob=d.get("source_blob", ""),
            related=sorted({key for key, rel, _, _ in links if rel == "related question only"
                     and nodes[key]["kind"] == "classified finding"}))
    graph["memory_views"] = list(MEMORY_VIEWS)
    return memory_conflicts.attach(graph)


def _delivery_at_move(path, archive, row, stamp):
    """The compact history can omit an unchanged assessment when ranks move."""
    from combinations import DIRECTORY
    if not stamp or not archive:
        return {"match": "unavailable"}
    method = archive["method"]
    rows = [r for r in archive["rows"] if r["id"] == row["id"]]
    if (method.get("version") != path.stem or method.get("updated_at") != stamp
            or method.get("source") != (DIRECTORY / path.name).as_posix()
            or len(rows) != 1 or rows[0].get("components") != row["components"]
            or "base_rank" not in rows[0] or rows[0]["base_rank"] != row["rank"]):
        return {"match": "conflict"}
    original, = rows
    fields = ("rank", "tier", "previous_tier", "previous_delivery_rank", "impact", "reason",
              "test", "delivery_penalty", "mechanism_band", "base_rank")
    result = {k: original[k] for k in fields if k in original}
    result.update(match="exact", source=(DIRECTORY / "delivery" / path.name).as_posix(),
                  updated_at=stamp, version=path.stem)
    return result


def history_limits(folder, review):
    """Keep limits, tests and original delivery rows at moves in either order."""
    series = {row["id"]: [*row["history"], row] for row in review["ranking"]}
    changes = defaultdict(list)
    positions = defaultdict(int)
    last = {}
    for path in sorted(folder.glob("*.json"), key=lambda f: f.stem):
        day, _, number = path.stem.partition(".")
        sidecar = path.parent / "delivery" / path.name
        archive = json.loads(sidecar.read_text(encoding="utf-8")) if sidecar.is_file() else None
        delivery_moves = {r["id"] for r in (archive or {}).get("rows", [])
                          if r.get("previous_tier") and (
                              r["previous_tier"] != r.get("tier")
                              or ("previous_delivery_rank" in r and r["previous_delivery_rank"] != r.get("rank")))}
        for row in json.loads(path.read_text(encoding="utf-8")):
            key = row["id"]
            index = positions[key]
            if key not in series or index >= len(series[key]):
                raise ConsultationError("Unexpected combination history entry")
            event = series[key][index]
            if (event["reviewed"], event["edition"], event["rank"]) != (day, int(number or 1), row["rank"]):
                raise ConsultationError("Mismatched combination history")
            values = {field: row[field] for field in ("limit", "test")}
            moved = index and (series[key][index - 1]["rank"] != row["rank"]
                               or (event.get("updated_at") and key in delivery_moves))
            if moved or values != last.get(key):
                change = dict(index=index, **values)
                if moved:
                    change["delivery_at_move"] = _delivery_at_move(path, archive, row, event.get("updated_at"))
                changes[key].append(change)
                last[key] = values
            positions[key] += 1
    if any(positions[key] != len(events) for key, events in series.items()):
        raise ConsultationError("Incomplete combination history")
    return dict(changes)


def combination_history(review, row):
    """Join the historical fields by edition. Keep old exports explicit about missing data."""
    events = [*row["history"], row]
    changes = {entry["index"]: entry for entry in review.get("consultation_history", {}).get(row["id"], [])}
    previous, values, results = None, {}, []
    for index, event in enumerate(events):
        if index in changes:
            values = {k: changes[index][k] for k in ("limit", "test")}
        item = {k: event[k] for k in ("reviewed", "updated_at", "edition", "rank", "assessment",
                                      "change", "reason", "evidence", "findings", "papers") if k in event}
        item.update({k: event[k] if k in event else values.get(k) for k in ("limit", "test")})
        if previous is not None:
            item["rank_changed"] = item["rank"] != previous["rank"]
            item["changed_fields"] = [k for k in ("assessment", "limit", "test", "reason", "evidence",
                                                  "findings", "papers")
                                      if item.get(k) != previous.get(k) and item.get(k) is not None
                                      and previous.get(k) is not None]
        results.append(item)
        previous = item
    return list(reversed(results))


def combination(review, id):
    """Join by exact ID and component names. Preserve both orders and the original limits."""
    rows = {r["id"]: r for r in review["ranking"]}
    if id not in rows:
        raise ConsultationError("Unknown combination ID")
    row = rows[id]
    parts = row["components"]
    pairs = {frozenset(r["components"]): r["id"] for r in rows.values()
             if len(r["components"]) == 2}
    alternatives = [{"components": list(pair), "id": pairs.get(frozenset(pair))}
                    for pair in combinations(parts, 2)] if len(parts) == 3 else []
    delivery = review.get("delivery", {})
    adjusted = next((r for r in delivery.get("rows", []) if r["id"] == id), None)
    if adjusted and (adjusted["components"] != parts or adjusted["base_rank"] != row["rank"]):
        raise ConsultationError("Inconsistent delivery comparison")
    components = {}
    if adjusted:
        for name in parts:
            part = delivery["components"][name]
            components[name] = {**part, "references": {ref: delivery["sources"][ref]
                                                        for ref in part["sources"]}}
    return dict(id=id, revision=review["revision"], components=parts, rank=row["rank"],
                alternatives=alternatives, comparison=row.get("functional_profile", {}).get("comparison"),
                timing=row.get("functional_profile", {}).get("timing"), limit=row["limit"],
                test=row["test"], assessment=row["assessment"], evidence=row["evidence"],
                findings=row["findings"], papers=row["papers"],
                delivery={k: adjusted[k] for k in ("rank", "base_rank", "delivery", "reason",
                                                    "test", "tier", "delivery_penalty", "mechanism_band", "transfer_sources")
                          if k in adjusted} if adjusted else None,
                exposure=components, record=row.get("record"),
                scope="Listed alternatives are catalogue entries. Check the actual comparison.")


def page(items, offset, limit):
    visible = items[offset:offset + limit]
    return dict(items=visible, total=len(items), offset=offset, omitted=len(items) - len(visible))


def published_index(rows):
    """Use the same fields as a committed graph. Old snapshots expose only their recorded scope."""
    records = {row["id"]: row for row in rows}
    if len(records) != len(rows):
        raise ConsultationError("Duplicate record in consultation index")
    return records


def compact(node):
    d = fields(node)
    result = {**origin(node), "label": node["label"], "kind": node["kind"],
              **{k: d[k] for k in ("endpoint", "context", "evidence_scope", "reading_depth",
                                    "epistemic_status", "version", "attribution") if k in d}}
    if not result.get("evidence_scope"):
        for key in ("limits", "limit", "uncertainty"):
            if d.get(key):
                result["evidence_scope"] = d[key]
                result["limit_field"] = key
                break
    if node["kind"] == "classified finding" and not result.get("evidence_scope"):
        result["limit_status"] = "unavailable in this edition"
    return result


def suggestions(query):
    hints = []
    for left, a, right, b, relation in ALIASES:
        for name, kind, other, other_kind in ((left, a, right, b), (right, b, left, a)):
            if query.casefold() == name.casefold():
                hints.append(dict(term=other, type=other_kind, query_type=kind, relation=relation,
                                  direction="forward" if name == left else "reverse"))
    return hints


def search(records, query, anchor=None):
    query = query.strip().casefold()
    if not query:
        raise ConsultationError("Supply a question or measurement")
    hints = suggestions(query)
    matches = []
    terms = [t for t in re.findall(r"\w+", query) if t not in
             {"the", "of", "a", "to", "at", "and", "in", "on", "is", "does", "how", "what",
              "il", "la", "di", "a", "e", "che", "con", "del", "della"}]
    if not terms:
        raise ConsultationError("Supply a measurement or named entity")
    # Expand only the requested measurement. Preserve other qualifiers (cell, state, etc.).
    def pattern(phrase):
        return re.compile(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)")

    phrase_match = pattern(query)
    term_matches = {t: pattern(t) for t in terms}
    measures, covered = [], set()
    for group in MEASURES:
        expressions = {phrase: pattern(phrase) for phrase in group}
        requested = [phrase for phrase, expr in expressions.items() if expr.search(query)]
        if requested:
            measures.append(expressions)
            covered.update(word for phrase in requested for word in phrase.split())
    qualifiers = term_matches.keys() - covered
    for node in records.values():
        if anchor and node["id"] == anchor["id"]:
            continue
        d = fields(node)
        values = {k: str(d.get(k, "")) for k in ("endpoint", "context", "target_id")}
        values["title"] = node["label"] + " " + node["id"]
        text = " ".join(values.values()).casefold()
        exact = query in (node["label"].casefold(), node["id"].casefold(),
                          values["target_id"].casefold())
        hit = [k for k, v in values.items() if phrase_match.search(v.casefold())]
        reason = "exact" if exact else "phrase" if hit else ""
        if not reason and all(expr.search(text) for expr in term_matches.values()):
            reason = "terms"
        if not reason:
            for hint in hints:
                if re.search(r"(?<!\w)" + re.escape(hint["term"]) + r"(?!\w)", text, re.I):
                    reason = "related name"
                    hit = [hint["term"]]
                    break
        if not reason and measures and all(term_matches[t].search(text) for t in qualifiers):
            hit = [next((phrase for phrase, expr in group.items() if expr.search(text)), "")
                   for group in measures]
            if all(hit):
                reason = "related measurement"
        if reason:
            entry = dict(compact(node), match=reason, matched=hit)
            if reason == "related measurement":
                entry["unmatched_terms"] = [t for t, expr in term_matches.items() if not expr.search(text)]
            if anchor:
                entry["context_differs"] = d.get("context") != fields(anchor).get("context")
            matches.append((("exact", "phrase", "terms", "related name", "related measurement")
                            .index(reason), len(entry.get("unmatched_terms", [])), node["id"], entry))
    return dict(suggestions=hints, matches=[m[-1] for m in sorted(matches)])


def evidence(records, ident):
    """Select all indexed passages in original order, independent of the chosen verdict."""
    node = records[ident]
    selected = fields(node).get("consultation", {})
    papers = selected.get("papers", []) if selected else [ident]
    mentions = [loc for loc in selected.get("locators", []) if loc.get("status") == "receipt mention"]
    secondary = sorted({"PMID:" + loc["pmid"] for loc in mentions} - set(papers))
    if not (papers or secondary) or any(not re.fullmatch(r"PMID:\d{6,9}", p) for p in papers):
        raise ConsultationError("Choose a PMID or a finding with an explicit paper link")
    items = [passages(n) for n in records.values() if n["kind"] == "source locator"
             and ":".join(n["id"].split(":")[:2]) in papers]
    items.sort(key=lambda r: (r["path"], int(re.search(r"\[(\d+)\]", r["anchor"])[1])
                              if re.fullmatch(r"entries\[\d+\]", r.get("anchor", "")) else -1))
    return dict(papers=papers, dossier_inputs=secondary, receipt_mentions=mentions,
                receipt_mention_count=len(mentions),
                verified_link_count=sum(r.get("status") == "verified" for r in selected.get("locators", [])),
                inventory="indexed passages only", items=items,
                sources=[origin(records[paper]) for paper in papers if paper in records],
                coverage="partial or unknown" if items else "no passages indexed",
                scope="Source metadata only. Open the full document for coverage and comparators. "
                      "Order and selection may still anchor a reader.")


def dependencies(records, node, family):
    data = fields(node).get("consultation", {})
    families = data.get("families", [])
    if family and family not in families:
        raise ConsultationError("Choose a declared family of this finding")
    peers = []
    for other in records.values():
        if other["kind"] != "classified finding":
            continue
        other_data = fields(other).get("consultation", {})
        shared = sorted(set(families).intersection(other_data.get("families", [])))
        if shared and (not family or family in shared):
            peers.append(dict(compact(other), shared=shared,
                              remaining=[key for key in other_data["families"] if key != family]))
    return dict(families=families, assumptions=data.get("assumptions", []),
                undeclared_inputs=sum(1 for n in records.values() if n["kind"] == "classified finding"
                                      and not fields(n).get("evidence_sets")),
                excluded=family or None, items=sorted(peers, key=lambda x: x["id"]),
                scope="Declared inputs only. Removing an input flags affected results. "
                      "Remaining inputs do not establish independence or a reversal.")


def compare(before, after, ident="", inactive=None):
    """Compare explicit record fields. A lost record has no inferred reason."""
    keys = [ident] if ident else sorted(before.keys() | after.keys())
    items = []
    for key in keys:
        left, right = before.get(key), after.get(key)
        if left is None and right is None:
            raise ConsultationError("Unknown ID in both revisions")
        if not left or not right:
            change = "added" if right else (inactive or {}).get(key, "removed")
            items.append(dict(id=key, change=change, source=origin(right or left)))
            continue
        old, new = fields(left), fields(right)
        values = ("evidence_scope", "revision", "version", "reading_depth", "context", "endpoint",
                  "evidence_sets", "reviewed_correction", "decision_evidence", "source_blob",
                  "figure_citation", "epistemic_status", "consultation", "decision", "outcome",
                  "next_action", "limits", "status", "label")
        changed = {}
        for name in values:
            a = left.get(name, old.get(name))
            b = right.get(name, new.get(name))
            if a != b:
                changed[name] = dict(before=a, after=b)
        if changed:
            # Rebuilding an older index can add or remove projection-only fields.
            derived = {"consultation", "source_blob", "figure_citation"}
            coverage = {k for k in derived & changed.keys() if k not in old or k not in new}
            items.append(dict(id=key, change="coverage" if coverage == changed.keys() else "revised",
                              fields=changed, **({"coverage_fields": sorted(coverage)} if coverage else {}),
                              before=origin(left), after=origin(right)))
    return items


def consult(records, revision, view="brief", node_id="", query="", family="", since="",
            offset=0, limit=3, previous=None, review=None, inactive=None):
    """Distinguish empty navigation from an experimental result, including on legacy maps."""
    result = _consult(records, revision, view, node_id, query, family, since,
                      offset, limit, previous, review, inactive)
    if result.get("total") != 0 or view in ("changes", "combination", "brief"):
        return result
    node = records.get(node_id)
    if node:
        result["source"] = origin(node)
    if query or view in ("search", "analogies", "conflicts"):
        reason = "no matching indexed record"
    elif node and view in ("history", "why", "dependencies", "what_if", "revive") and node["kind"] not in (
            "classified finding", "disease assertions", "drug assertions", "dismissal_ledger",
            "documented premise", "research portfolio", "research need", "open question"):
        reason = "view unavailable for this record kind"
    elif node and (not fields(node).get("consultation") or view == "what_if"):
        reason = "insufficient indexed metadata"
    else:
        reason = "no documented link for this request"
    result["empty_reason"] = reason
    return result


def _consult(records, revision, view="brief", node_id="", query="", family="", since="",
            offset=0, limit=3, previous=None, review=None, inactive=None):
    if view not in VIEWS or not 1 <= limit <= 30 or offset < 0:
        raise ConsultationError("Choose a view, nonnegative offset and limit 1–30")
    if (family and view not in ("dependencies", "what_if") or since and view != "changes"
            or query and view not in ("search", "unresolved", "what_if", "conflicts", "analogies", "revive")):
        raise ConsultationError("Unsupported filter for this view. Check the consultation examples.")
    result = dict(revision=revision, view=view)
    if view == "analogies":
        from memory_analogies import analogies
        return dict(result, **analogies(records, node_id, query, offset, limit))
    if view == "conflicts":
        return dict(result, **memory_conflicts.conflicts(records, node_id, query, offset, limit))
    if view == "changes":
        if not since or previous is None:
            raise ConsultationError("Select an available previous revision")
        if node_id.startswith("combination:"):
            if not review or review["revision"] != revision or previous["revision"] != since:
                raise ConsultationError("Combination revision mismatch")
            ident = node_id.split(":", 1)[1]
            before, after = (any(r["id"] == ident for r in edition["ranking"])
                             for edition in (previous, review))
            if before != after:
                return dict(result, since=since, id=ident, change="added" if after else "removed",
                            scope="Catalogue membership only. The reason remains open.")
            old, new = combination(previous, ident), combination(review, ident)
            changes = {key: {"before": old[key], "after": new[key]}
                       for key in old if key != "revision" and old[key] != new[key]}
            return dict(result, since=since, id=ident, fields=changes)
        return dict(result, since=since, **page(compare(previous, records, node_id, inactive), offset, limit))
    if view in ("brief", "combination", "history", "turning_points") and review is not None:
        if review["revision"] != revision:
            raise ConsultationError("Combination revision mismatch")
        ident = node_id.removeprefix("combination:")
        if view in ("brief", "combination"):
            comparison = combination(review, ident)
            if view == "brief":
                adjusted = comparison["delivery"]
                comparison = {key: comparison[key] for key in ("id", "components", "rank", "limit",
                                                               "test", "alternatives", "record")}
                if adjusted:
                    comparison["delivery"] = {key: adjusted[key] for key in
                                              ("rank", "reason", "test", "delivery_penalty") if key in adjusted}
            return dict(result, comparison=comparison)
        row = next((r for r in review["ranking"] if r["id"] == ident), None)
        if not row:
            raise ConsultationError("Unknown combination ID")
        if view == "turning_points":
            from memory_turns import turning_points
            return dict(result, id=ident, **turning_points(review, row, offset, limit))
        history = combination_history(review, row)
        return dict(result, id=ident, **page(history, offset, limit))
    node = records.get(node_id)
    if node_id and not node:
        raise ConsultationError("Unknown record in this revision")
    if view == "revive":
        return dict(result, **memory_decisions.revival(records, node_id, query, offset, limit))
    if view == "search":
        hits = search(records, query, node)
        return dict(result, suggestions=hits["suggestions"], **page(hits["matches"], offset, limit))
    if view == "unresolved":
        candidates = [node] if node else records.values()
        items = []
        for n in candidates:
            d = fields(n)
            if n["kind"] == "classified finding":
                entry = d.get("consultation", {})
                record = compact(n)
                if d.get("epistemic_status") == "DATA" and record.get("evidence_scope"):
                    items.append(dict(record, reason="recorded limit", question=record["evidence_scope"]))
                elif node and d.get("epistemic_status") in ("HYPOTHESIS", "INFERENCE"):
                    for key in entry.get("related", []):
                        other = records.get(key)
                        if other and fields(other).get("epistemic_status") == "DATA":
                            record = compact(other)
                            items.append(dict(record, reason="related observation",
                                              question=record.get("evidence_scope", "")))
            elif n["kind"] == "dismissal_ledger":
                for trigger in memory_decisions.notes(n).get("triggers", []):
                    items.append(dict(compact(n), reason="recorded trigger, check latest disposition",
                                      question=trigger.get("text", "Open the source"), trigger=trigger))
            elif n["kind"] in ("research need", "open question") and n.get("status", "").casefold() not in {
                    "concluded", "done", "closed", "cancelled", "superseded", "resolved"}:
                items.append(dict(compact(n), reason="question", question=n["label"]))
        if query:
            items = [r for r in items if query.casefold() in str(r).casefold()]
        return dict(result, scope="Review candidates. Limits and questions do not prove an observation is unexplained.",
                    **page(sorted(items, key=lambda x: x["id"]), offset, limit))
    if not node:
        raise ConsultationError("Supply the exact node ID")
    if view == "why":
        return dict(result, **memory_decisions.why(node, offset, limit))
    if view == "what_if":
        return dict(result, **memory_decisions.counterfactual(records, node, query, family, offset, limit))
    if view == "evidence":
        details = evidence(records, node_id)
        return dict(result, **page(details.pop("items"), offset, limit), **details)
    data = fields(node).get("consultation", {})
    result.update(record=compact(node))
    if not data and node["kind"] == "classified finding":
        result["coverage"] = "No consultation fields in this edition"
    if view == "brief":
        result.update(locator_count=len(data.get("locators", [])), families=data.get("families", []),
                      objections=len(data.get("objections", [])),
                      coverage=result.get("coverage", "linked records only"))
        return result
    if view == "locators":
        return dict(result, **page(data.get("locators", []), offset, limit),
                    scope="Only explicit links. Missing locators leave verification open.")
    if view == "dependencies":
        if node["kind"] == "dismissal_ledger":
            if family:
                raise ConsultationError("Select a documented premise for this dismissal.")
            return dict(result, **page(data.get("assumptions", []), offset, limit),
                        scope="Recorded premises. Check the source before applying a different context.")
        details = dependencies(records, node, family)
        lateral = list(consultation_context.alternatives(records, node, family))
        return dict(result, **page(details.pop("items"), offset, limit), **details,
                    objections=data.get("objections", []), checks=data.get("checks", []),
                    related_questions=page(lateral, offset, limit),
                    navigation="Question links only. Dossier checks are leads for review, not adjudicated objections. Verify sample overlap.")
    if view == "history":
        entries = list(data.get("decision", []))
        linked = [records[key] for key in data.get("related", []) if key in records]
        for other in linked:
            if other["kind"] == "classified finding":
                entries.extend(dict(row, finding=other["id"]) for row in
                               fields(other).get("consultation", {}).get("decision", [])
                               if row.get("scope") == "dossier")
        for i, item in enumerate(entries):
            if item.get("scope") == "portfolio" and item["id"] in records:
                fields_at_revision = fields(records[item["id"]])
                entries[i] = {**item, **{k: fields_at_revision[k] for k in
                              ("outcome", "next_action", "reviewed_correction") if fields_at_revision.get(k)}}
        return dict(result, **page(entries, offset, limit),
                    scope="Linked decisions in this revision. Use changes to compare revisions.")
    raise ConsultationError("Choose a combination ID")
