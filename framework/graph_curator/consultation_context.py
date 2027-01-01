"""Small public projections. Never copy receipt narratives or count links as replications."""
from collections import defaultdict
import re

RECEIPTS = "disease-models/wwox/registries/fulltext_read_receipts.jsonl"

# Numeric panel tokens only. A mention, even in a reading receipt, is not verification.
_PANEL = r"(?:S?\d{1,3}[A-Za-z]?(?:[-–][A-Za-z0-9]{1,4})?)\b"
_REFERENCE = re.compile(
    r"\b(?:[Ff]igs?\.?|[Ff]igures?|[Tt]ables?)\s+" + _PANEL
    + r"(?:(?:,\s*(?:and\s+)?|\s+and\s+)" + _PANEL + r")*")
_SUPPLEMENT = re.compile(r"\bS\d{1,3}[A-Za-z]?(?:[-–][A-Za-z0-9]{1,4})?\b")


def receipt_index(receipts, wanted):
    """Match both the exact reviewed output and an explicitly declared study."""
    index = defaultdict(list)
    for line, row in receipts:
        if row.get("record_kind") != "contemporaneous_receipt":
            continue
        pmid = str((row.get("study_id") or {}).get("pmid", ""))
        for path in row.get("outputs") or ():
            if not isinstance(path, str) or (path, pmid) not in wanted:
                continue
            basis = " ".join(v for v in row.get("evidence_basis", []) if isinstance(v, str))
            refs = list(dict.fromkeys(_REFERENCE.findall(basis)))
            supplements = list(dict.fromkeys(_SUPPLEMENT.findall(basis)))
            if not refs and not supplements:
                continue
            index[path, pmid].append(dict(
                pmid=pmid, path=RECEIPTS, line=line, status="receipt mention",
                citation=" · ".join(refs), supplement_mentions=supplements,
                scope="Dossier reading record only. Panel and supplement verification undetermined."))
    return index


def enrich(graph, receipts):
    """Attach metadata to the matching output only. Related questions are undirected navigation."""
    nodes = graph["nodes"]
    outputs = defaultdict(list)
    for node in nodes.values():
        data = node.get("details", {}).get("consultation")
        if not data:
            continue
        papers = [k[5:] for k in data.get("papers", []) if re.fullmatch(r"PMID:\d{6,9}", k)]
        for family in data.get("families", []):
            if re.fullmatch(r"pmid-\d{6,9}", family):
                papers.append(family[5:])
        for pmid in dict.fromkeys(papers):
            outputs[node.get("path"), pmid].append(data)
    for pair, rows in receipt_index(receipts, outputs).items():
        for data in outputs[pair]:
            data["locators"].extend(rows)
    return graph


def alternatives(records, node, family="", depth=2):
    """Search declared question links only. Show context and shared inputs along each path."""
    origin = node["id"]

    def topics(n):
        return set(n.get("details", n).get("target_id", "").casefold().split(" / ")) - {""}

    def metadata(k):
        n = records[k]
        return n.get("details", n).get("consultation", {})

    seen, frontier = {origin}, {origin: []}
    target, matches = topics(node), []
    initial = set(metadata(origin).get("families", []))
    for _ in range(depth):
        following = {}
        for prior, via in frontier.items():
            for key in metadata(prior).get("related", []):
                if key in seen or key not in records:
                    continue
                seen.add(key)
                following[key] = via + [prior]
                n = records[key]
                d = n.get("details", n)
                other = set(metadata(key).get("families", []))
                matches.append(dict(id=key, via=via + [prior], shared=sorted(initial & other),
                           common_topics=sorted(target & topics(n)),
                           inputs=sorted(other), excluded_input=bool(family and family in other),
                           overlap="shared" if initial & other else
                           "no declared overlap" if initial and other else "unknown",
                           **{k: n[k] for k in ("path", "line", "label") if k in n},
                           **{k: d[k] for k in ("endpoint", "context", "evidence_scope") if k in d}))
        frontier = following
    # Prefer the same biological question, irrespective of the sign or conclusion.
    return sorted(matches, key=lambda x: (-len(x["common_topics"]), len(x["via"]), x["id"]))
