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


def sample(db, folder, per_group=3):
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
                review_reason="La fonte di un collegamento precedente ha cambiato versione",
            )
        )
        paths.add((scope, path))
        if len(picked) >= per_group:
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
                 order by case when s.path like '%DECISIONE.md' then 0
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
        raise ValueError("Verbale non valido")
    result = dict(proposal)
    result["esaminati"] = [
        identifiers.get(label) for label in proposal.get("esaminati", [])
    ]
    result["relazioni"] = [
        dict(edge, key=identifiers.get(edge.get("key")))
        for edge in proposal.get("relazioni", [])
    ]
    return checked(result, sources)


def checked(result, sources):
    by_key = {source["key"]: source for source in sources}
    if (
        not isinstance(result, dict)
        or not isinstance(result.get("verbale"), str)
        or not result["verbale"].strip()
    ):
        raise ValueError("Manca il verbale del curatore")
    reviewed = result.get("esaminati", [])
    if not isinstance(reviewed, list) or not all(
        isinstance(k, str) and k in by_key for k in reviewed
    ):
        raise ValueError("Estratto sconosciuto nel verbale")
    edges = []
    for edge in result.get("relazioni", []):
        source = by_key.get(edge.get("key"))
        words = [edge.get(k) for k in ("subject", "relation", "object", "anchor")]
        if (
            not source
            or source["key"] not in reviewed
            or not all(isinstance(v, str) and 0 < len(v.strip()) <= 260 for v in words)
        ):
            raise ValueError("Proposta priva di fonte o relazione")
        subject, relation, obj, anchor = words
        if anchor not in source["excerpt"]:
            raise ValueError("La citazione non corrisponde all'estratto")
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
    return {"reviewed": reviewed, "edges": edges, "verbale": result["verbale"]}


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
                anchor="riga " + str(edge["line"]),
                status="annotazione del curatore",
                details={"citazione": edge["anchor"], "ambito": scope},
            )
            ids.append(nid)
        graph["edges"].append(
            (
                *ids,
                edge["relation"],
                f"{path}:{edge['line']}",
                "Annotazione del curatore · verificare la fonte",
            )
        )
    return graph, {"visibili": len(active), "da_rivedere": len(pending)}
