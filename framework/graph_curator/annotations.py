"""Private curator annotations, anchored to a particular source version and excerpt."""

import hashlib
import json


def identity(*parts):
    return hashlib.sha256(json.dumps(parts, ensure_ascii=True).encode()).hexdigest()


def reviews(folder):
    for path in sorted(folder.glob("*.json")):
        with path.open() as stream:
            yield json.load(stream)


def annotation_versions(db, audits):
    """A validated current copy supersedes earlier copies of the identical assertion at the same line."""
    versions = {}
    current = {}
    pending = {}
    for audit in audits:
        for edge in audit.get("edges", []):
            source = (edge["scope"], edge["path"])
            if source not in versions:
                row = db.execute(
                    "select stamp from src where scope=? and path=?", source
                ).fetchone()
                versions[source] = row[0] if row else None
            key = (
                *source,
                edge["line"],
                edge["subject"],
                edge["relation"],
                edge["object"],
                edge["anchor"],
            )
            if versions[source] == edge["stamp"]:
                current[key] = edge
            else:
                pending[key] = edge
    return list(current.values()), [
        edge for key, edge in pending.items() if key not in current
    ]


def sample(db, folder, per_group=3, finding_review=None):
    audits = list(reviews(folder))
    seen = {key for audit in audits for key in audit.get("reviewed", [])}
    picked = []
    paths = set()
    _, pending = annotation_versions(db, audits)
    for edge in pending:
        scope, path = edge["scope"], edge["path"]
        if (scope, path) in paths:
            continue
        row = db.execute(
            """select s.stamp,p.line,p.id from src s join part p on p.src=s.id
                            where s.scope=? and s.path=? and p.line<=? order by p.line desc limit 1""",
            (scope, path, edge["line"]),
        ).fetchone()
        if not row:
            continue
        stamp, line, part = row
        key = identity(scope, path, stamp, line, part)
        if key in seen:
            continue
        excerpt = db.execute(
            "select substr(content,1,2800) from search where rowid=?", (part,)
        ).fetchone()
        if not excerpt or not excerpt[0].strip():
            continue
        picked.append(
            dict(
                key=key,
                scope=scope,
                path=path,
                stamp=stamp,
                line=line,
                excerpt=excerpt[0],
                review_reason="A source for a previous link has changed",
            )
        )
        paths.add((scope, path))
        if len(picked) >= per_group:
            break
    # Reserve a bounded slot for portfolio notes. Review the first excerpt
    # once per version, with withdrawn or changed findings first.
    queue = finding_review or {}
    latest = dict(db.execute(
        "select path,max(seq) from change_log where scope='integrato' group by path"
    )) if queue else {}
    def priority(path):
        return queue[path].startswith("Portfolio source"), -latest.get(path, 0), path

    for path in sorted(queue, key=priority):
        scope = "integrato"
        if (scope, path) in paths:
            continue
        row = db.execute(
            """select s.stamp,p.line,p.id from src s join part p on p.src=s.id
               where s.scope=? and s.path=? order by p.line,p.id limit 1""", (scope, path)
        ).fetchone()
        if not row:
            continue
        stamp, line, part = row
        key = identity(scope, path, stamp, line, part)
        if key in seen:
            continue
        excerpt = db.execute(
            "select substr(content,1,2800) from search where rowid=?", (part,)
        ).fetchone()
        if not excerpt or not excerpt[0].strip():
            continue
        picked.append(dict(key=key, scope=scope, path=path, stamp=stamp,
                           line=line, excerpt=excerpt[0], review_reason=queue[path]))
        paths.add((scope, path))
        if sum(s["path"] in queue for s in picked) >= min(2, per_group):
            break
    for recent in (True, False):
        where = (
            """and exists(select 1 from change_log c where s.scope=c.scope and
                   s.path=c.path and c.seen >= datetime('now','-1 day'))"""
            if recent
            else ""
        )
        sql = (
            """select s.scope,s.path,s.stamp,p.line,p.id from src s join part p on p.src=s.id
                 where (s.scope='integrato' or s.scope='laboratorio' or s.scope like 'archivio:%')
                 and (s.path like '%.md' or s.path like '%.jsonl')
                 and s.path not like 'files/graph-curation/%' """
            + where
            + """
                 order by case when s.path like '%/RESULT%.md' or s.path like '%/NOTE_ADV_%.md'
                               or s.path like '%/ADV-%_result.md' then 0
                               when s.path like '%DECISIONE.md' then 0
                               when s.path like '%/registries/%' then 1 else 2 end,s.id,p.id"""
        )
        count = 0
        for scope, path, stamp, line, part in db.execute(sql):
            key = identity(scope, path, stamp, line, part)
            if key in seen or (scope, path) in paths:
                continue
            text = db.execute(
                "select substr(content,1,2800) from search where rowid=?", (part,)
            ).fetchone()[0]
            if len(text.strip()) < 100:
                continue
            picked.append(
                dict(
                    key=key,
                    scope=scope,
                    path=path,
                    stamp=stamp,
                    line=line,
                    excerpt=text,
                )
            )
            paths.add((scope, path))
            count += 1
            if count == per_group:
                break
    return picked


def review_inputs(sources):
    """Use short per-review labels while keeping the durable identities outside the prompt."""
    return [dict(source, key="S" + str(i)) for i, source in enumerate(sources, 1)]


def checked_labels(proposal, sources):
    identifiers = {"S" + str(i): source["key"] for i, source in enumerate(sources, 1)}
    if not isinstance(proposal, dict):
        raise ValueError("Invalid review report")
    result = dict(proposal)
    result["reviewed"] = [
        identifiers.get(label) for label in proposal.get("reviewed", [])
    ]
    result["relations"] = [
        dict(edge, key=identifiers.get(edge.get("key")))
        for edge in proposal.get("relations", [])
    ]
    return checked(result, sources)


def checked(result, sources):
    by_key = {source["key"]: source for source in sources}
    if (
        not isinstance(result, dict)
        or not isinstance(result.get("report"), str)
        or not result["report"].strip()
    ):
        raise ValueError("Missing curator report")
    reviewed = result.get("reviewed", [])
    if not isinstance(reviewed, list) or not all(
        isinstance(k, str) and k in by_key for k in reviewed
    ):
        raise ValueError("Unknown excerpt in the report")
    edges = []
    for edge in result.get("relations", []):
        source = by_key.get(edge.get("key"))
        words = [edge.get(k) for k in ("subject", "relation", "object", "anchor")]
        if (
            not source
            or source["key"] not in reviewed
            or not all(isinstance(v, str) and 0 < len(v.strip()) <= 260 for v in words)
        ):
            raise ValueError("Proposal is missing a source or relation")
        subject, relation, obj, anchor = words
        if anchor not in source["excerpt"]:
            raise ValueError("The quote does not match the excerpt")
        locator = source["line"] + source["excerpt"].split(anchor, 1)[0].count("\n")
        edges.append(
            dict(
                scope=source["scope"],
                path=source["path"],
                stamp=source["stamp"],
                line=locator,
                subject=subject,
                relation=relation,
                object=obj,
                anchor=anchor,
            )
        )
    return {"reviewed": reviewed, "edges": edges, "report": result["report"]}


def apply_annotations(graph, db, folder):
    """Only display a proposition while its underlying source version is current."""
    graph = dict(graph, nodes=dict(graph["nodes"]), edges=list(graph["edges"]))
    active, pending = annotation_versions(db, reviews(folder))
    for edge in active:
        scope, path = edge["scope"], edge["path"]
        ids = []
        for name in (edge["subject"], edge["object"]):
            nid = "curatore:" + identity(scope, path, edge["line"], name)
            graph["nodes"][nid] = dict(
                id=nid,
                kind="private curator concept",
                label=name,
                path=path,
                line=edge["line"],
                anchor="line " + str(edge["line"]),
                status="curator annotation",
                details={"source quote": edge["anchor"], "scope": scope},
            )
            ids.append(nid)
        graph["edges"].append(
            (
                *ids,
                edge["relation"],
                f"{path}:{edge['line']}",
                "Curator annotation · verify at source",
            )
        )
    return graph, {"visibili": len(active), "da_rivedere": len(pending)}
