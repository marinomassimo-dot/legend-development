"""Publish anchored curator relations only while their explicitly shared source is current."""

import hashlib
import json
from annotations import identity, reviews
from published_inputs import DECISION


def digest(data):
    return hashlib.sha256(data).hexdigest()


def english_annotations(records, translations):
    """Translate display text without changing annotation node identities."""
    for source in records:
        edge = source.copy()
        for field in ("subject", "relation", "object"):
            original = edge[field]
            translated = translations.get(digest(original.encode()), original)
            if translated == original:
                continue
            edge[field] = translated
            if field != "relation":
                edge[field + "_id"] = identity(
                    edge["scope"], edge["path"], edge["line"], original
                )
        yield edge


def exportable(root, db, translations):
    records = {}
    for audit in reviews(root / "files/graph-curation/output/reviews"):
        for edge in audit.get("edges", []):
            scope, path = edge["scope"], edge["path"]
            canonical = scope == "integrato" and path.startswith(
                ("disease-models/wwox/", "ledger/")
            )
            laboratory = scope == "laboratorio" and DECISION.fullmatch(path)
            if not (canonical or laboratory):
                continue
            current = db.execute(
                "select stamp from src where scope=? and path=?", (scope, path)
            ).fetchone()
            if not current or current[0] != edge["stamp"]:
                continue
            if canonical:
                version = current[0]
            else:
                body = (root / path).read_bytes()
                if edge["anchor"] not in body.decode():
                    continue
                version = digest(body)
            public = {
                k: edge[k] for k in ("path", "line", "subject", "relation", "object")
            }
            public.update(
                scope="integrato" if canonical else "SCI_CODEX",
                version=version,
                anchor_sha256=digest(edge["anchor"].encode()),
            )
            records[identity(*public.values())] = public
    ordered = (records[key] for key in sorted(records))
    return list(english_annotations(ordered, translations))


def project(graph, filename, tracked, laboratory_versions):
    count = 0
    for text in filename.read_text().splitlines():
        edge = json.loads(text)
        path = edge["path"]
        if edge["scope"] == "integrato":
            current = tracked[path].stamp if path in tracked else None
        else:
            current = laboratory_versions.get(path)
        if current != edge["version"]:
            continue
        ids = []
        for field in ("subject", "object"):
            name = edge[field]
            node_id = "curatore:" + edge.get(
                field + "_id", identity(edge["scope"], path, edge["line"], name)
            )
            graph["nodes"][node_id] = dict(
                id=node_id,
                kind="curator annotation",
                label=name,
                path=path,
                line=edge["line"],
                anchor="line " + str(edge["line"]),
                status="source-anchored annotation",
                details={
                    "source version": current,
                    "excerpt digest": edge["anchor_sha256"],
                },
            )
            ids.append(node_id)
        graph["edges"].append(
            [
                *ids,
                edge["relation"],
                f"{path}:{edge['line']}",
                "Curator annotation · verify at source",
            ]
        )
        count += 1
    return count
