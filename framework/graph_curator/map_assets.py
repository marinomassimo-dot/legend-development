"""Small public lookup files made from the same screened graph as the HTML map."""

from collections import defaultdict
import hashlib
import consultation
from urllib.parse import quote

OPTIONAL_FIELDS = ("consultation", "found_or_sought", "decision", "outcome", "next_action",
                   "source_blob", "would_change", "method", "comparator", "sample_size",
                   "denominator", "panel", "limit", "uncertainty")

FIELDS = (
    "target_id",
    "endpoint",
    "context",
    "direction",
    "reading_depth",
    "epistemic_status",
    "evidence_scope",
    "surface",
    "panel_text_relation",
    "reviewed_correction",
    "source_fields",
    "decision_evidence",
    "attribution",
    "version",
    "evidence_sets",
)


def bucket(node_id):
    return hashlib.sha256(node_id.encode("utf-8")).hexdigest()[:2]


def locator_page(locator):
    pmid = locator.split(":")[1]
    return f"fonti/PMID{pmid}.html#{locator}"


def source_for(node, revision):
    path = node.get("path", "")
    kind = node["kind"]
    if path.startswith("https://pubmed.ncbi.nlm.nih.gov/"):
        return path
    if not path or "://" in path:
        return ""
    if kind.startswith("private ") or path.startswith(("files/", "/", "../")):
        return "catalogo.html?q=" + quote(path, safe="")
    directory = kind == "compound" and not path.endswith(".md")
    mode = "tree/" if directory else "blob/"
    url = "https://github.com/marinomassimo-dot/legend-development/"
    line = node.get("line")
    suffix = f"#L{line}" if line and not directory else ""
    return url + mode + revision + "/" + quote(path, safe="/") + suffix


def record(node, revision, *, extended=False):
    details = node.get("details") or {}
    source = source_for(node, revision)
    result = {
        "id": node["id"],
        "label": node["label"],
        "kind": node["kind"],
        "status": node.get("status", ""),
        "path": node.get("path", ""),
        "line": node.get("line"),
        **{key: details[key] for key in FIELDS if key in details},
    }
    if node["kind"] == "intervention card":
        result.update({k: details[k] for k in ("directional_summary", "assessment", "limits", "input_sha256")
                       if k in details})
    elif node["kind"] in ("disease assertions", "drug assertions"):
        # Keep the card URL and the original source locator separate.
        for key in ("source", "locator"):
            if details.get(key):
                result["assertion_" + key] = details[key]
        for key in ("measured_result_note", "note", "shared_origin", "receipt", "receipt_reference",
                    "evidence_label", "sign_vs_contrast", "compound_tested"):
            if key in details:
                result[key] = details[key]
    evidence = result.get("decision_evidence", {})
    exact = evidence.get("source", {})
    if exact.get("locator"):
        result["decision_evidence"] = {
            **evidence,
            "source": {**exact, "record": locator_page(exact["locator"])},
        }
    if extended:
        for key in OPTIONAL_FIELDS:
            if key in details:
                result[key] = details[key]
        if node["kind"] == "source locator":
            projected = consultation.passages(node)
            result["found_or_sought"] = projected["status"]
            result["panel"] = projected["panel"]
    if source:
        result["source"] = source
    if node.get("anchor"):
        result["anchor"] = node["anchor"]
    return result


def credit_line(item):
    """Render only public attribution. Leave the producer unknown when undeclared."""
    parts = [item.get("attribution", "")]
    if item.get("version"):
        parts.append("Version " + item["version"])
    if item.get("evidence_sets"):
        parts.append("Inputs " + ", ".join(item["evidence_sets"]))
    return " · ".join(filter(None, parts))


def publish(out, graph, write_json):
    """Emit a finder index and 256 independently readable neighborhood files."""
    revision = graph["commit"]
    nodes = {key: record(node, revision) for key, node in graph["nodes"].items()}
    write_json(
        out / "mappa/indice.json",
        {
            "revision": revision,
            "inactive": graph.get("inactive", {}),
            "records": [
                {key: value for key, value in record(node, revision, extended=True).items()
                 if key not in {"source", "decision_evidence"}}
                for node in graph["nodes"].values()
            ],
        },
    )
    groups = defaultdict(list)
    adjacent = defaultdict(list)
    for node_id in nodes:
        groups[bucket(node_id)].append(node_id)
    for edge in graph["edges"]:
        a, b = edge[:2]
        if a in nodes and b in nodes:
            adjacent[a].append(edge)
            if a != b:
                adjacent[b].append(edge)
    for prefix in (f"{value:02x}" for value in range(256)):
        rows = {node_id: adjacent[node_id] for node_id in groups[prefix]}
        neighbors = {
            key for edges in rows.values() for edge in edges for key in edge[:2]
        }
        write_json(
            out / f"mappa/{prefix}.json",
            {
                "revision": revision,
                "adjacency": rows,
                "nodes": {key: nodes[key] for key in sorted(neighbors | rows.keys())},
                "consultation": {key: graph["nodes"][key]["details"]["consultation"]
                                 for key in rows if graph["nodes"][key].get("details", {}).get("consultation")},
            },
        )
