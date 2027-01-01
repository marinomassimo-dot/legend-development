#!/usr/bin/env python3
"""Navigate the LEGEND scientific graph. All public inputs come from a single committed Git tree."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
import csv
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import re
import sqlite3
import statistics
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time

import scientific_graph_sources as source
import consultation

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SCOPE = ("Committed WWOX registries, manifest locators, Pathograph, intervention cards, curated chains, "
         "research questions, compound records and the tool catalogue. Unlinked evidence may exist. "
         "A reference, a search hit and a network path do not establish a biological effect or an independent replication.")


def atomic(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        name = temp.name
        try:
            temp.write(payload)
            temp.flush()
            os.fsync(temp.fileno())
        except BaseException:
            os.unlink(name)
            raise
    try:
        os.replace(name, path)
    finally:
        Path(name).unlink(missing_ok=True)


def consultation_sources():
    folder = Path(consultation.__file__).resolve().parent
    return (Path(consultation.__file__), Path(source.consultation_context.__file__),
            HERE / "fulltext_receipts.py", *sorted(folder.glob("memory_*.py")))


def graph_at(root, rev):
    sha, files = source.tree_blobs(root, rev)
    signature = hashlib.sha256()
    for name in ("scientific_graph.py", "scientific_graph_sources.py", "registry_records.py", "repurposing_compound_analyses.py"):
        signature.update((HERE / name).read_bytes())
    for path in consultation_sources():
        signature.update(path.read_bytes())
    # Tool availability depends on the tracked filenames as well as the scientific blobs.
    for path, oid in files.items():
        if (path == source.LEDGER or source.selected(path) or source.TOOL.fullmatch(path)
                or path.startswith(source.RESEARCH) and path.endswith(".md")):
            signature.update((path + "\0" + oid + "\n").encode())
    cache = root / "files/scientific_graph_cache" / (signature.hexdigest() + ".json.gz")
    try:
        data = json.loads(gzip.decompress(cache.read_bytes()))
    except (OSError, EOFError, ValueError):
        data = source.build(root, sha, files)
        try:
            packed = json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode()
            atomic(cache, gzip.compress(packed, compresslevel=2, mtime=0))
        except OSError:  # A read-only checkout remains navigable without the cache.
            pass
    data["commit"] = sha
    return data


def link_index(graph):
    adjacent = defaultdict(list)
    for a, b, kind, basis, note in graph["edges"]:
        adjacent[a].append((b, "out", kind, basis, note))
        adjacent[b].append((a, "in", kind, basis, note))
    return adjacent


def concise(node):
    return {k: node[k] for k in ("id", "label", "kind", "status", "path", "line", "anchor")}


def overview(g, limit=10):
    counts = Counter(n["kind"] for n in g["nodes"].values())
    axes = sorted((n for n in g["nodes"].values() if n["kind"] in ("research strand", "evidence chain")),
                  key=lambda n: (n["kind"] != "evidence chain", n["label"]))
    declared = g.get("memory_views") or ()
    available = [view for view in consultation.VIEWS if view in declared]
    return {"revision": g["commit"], "capabilities": {"reader_views": list(consultation.VIEWS),
            "memory_views": available, "memory_edition": "declared" if "memory_views" in g else "legacy_or_undeclared",
            "comparison_available": True, "comparison_requires": "A Git revision"},
            "scope": SCOPE, "counts": dict(sorted(counts.items())), "edges": len(g["edges"]),
            "sources": g["coverage"], "unresolved_references": g["unresolved"],
            "orientation_total": len(axes), "orientation": [concise(n) for n in axes[:limit]],
            "next": "search WORDS, brief ID, open ID, path FROM TO, impact ID, diff REV, map FILE, rankings"}


def search(g, query, kind="", context="", status=""):
    terms = query.casefold().split()
    matches = []
    for n in g["nodes"].values():
        if kind and n["kind"].casefold() != kind.casefold():
            continue
        if status and status.casefold() not in n["status"].casefold():
            continue
        fields = source.compact(n["details"]).casefold()
        if context and context.casefold() not in fields:
            continue
        title, ident = n["label"].casefold(), n["id"].casefold()
        haystack = " ".join((title, ident, fields, n["status"].casefold(), n["kind"].casefold()))
        if all(t in haystack for t in terms):
            exact = query.casefold() in (title, ident)
            rank = (not exact, -sum(t in title for t in terms), -sum(t in ident for t in terms), ident)
            matches.append((rank, n))
    return [n for _, n in sorted(matches, key=lambda pair: pair[0])]


def walk(g, start, end, hops, limit, impact=False):
    for ident in (start, end):
        if ident and ident not in g["nodes"]:
            raise ValueError("Unknown node: " + ident)
    adjacent = link_index(g)
    queue = deque([(start, [])])
    visited = {start}
    matches = []
    while queue:
        node, route = queue.popleft()
        if impact and node != start and g["nodes"][node]["kind"] in (
                "compound", "compound comparison", "research portfolio", "research need", "open question",
                "intervention card", "evidence chain"):
            matches.append({"node": concise(g["nodes"][node]), "route": route})
        if not impact and node == end:
            return {"route": route, "found": True}
        if len(route) >= hops:
            continue
        for dest, direction, relation, basis, note in adjacent[node]:
            if dest not in visited:
                visited.add(dest)
                step = dict(start=node, end=dest, direction=direction, relation=relation, basis=basis, note=note)
                queue.append((dest, route + [step]))
    if impact:
        return {"within_hops": hops, "matched": len(matches), "items": matches[:limit]}
    return {"found": False, "within_hops": hops, "scope": "declared links in this view only"}


def diff(old, new, limit):
    before, after = old["nodes"], new["nodes"]
    added = sorted(after.keys() - before.keys())
    removed = sorted(before.keys() - after.keys())
    # Source line moves are navigational changes, not changes to the proposition.
    def content(n):
        return {k: v for k, v in n.items() if k != "line"}
    changed = sorted(k for k in before.keys() & after.keys() if content(before[k]) != content(after[k]))
    def edges(g):
        return set(map(tuple, g["edges"]))
    left, right = edges(old), edges(new)
    groups = dict(added=added, removed=removed, revised=changed,
                  added_edges=sorted(right-left), removed_edges=sorted(left-right))
    return {"from": old["commit"], "to": new["commit"],
            **{k: {"total": len(v), "items": v[:limit]} for k, v in groups.items()}}


RANKING_COMPOUND_LABELS = {
    "2-deossi-D-glucosio": "2-deoxy-D-glucose",
    "Acadesina": "Acadesine",
    "Acetil-L-carnitina": "Acetyl-L-carnitine",
    "Acido folinico": "Folinic acid",
    "Ambroxolo": "Ambroxol",
    "Cannabidiolo purificato": "Purified cannabidiol",
    "Cenobamato": "Cenobamate",
    "Citicolina": "Citicoline",
    "Clemastina": "Clemastine",
    "Creatina": "Creatine",
    "D-biotina": "D-biotin",
    "D-ribosio": "D-ribose",
    "D-serina": "D-serine",
    "D-β-idrossibutirrato": "D-β-hydroxybutyrate",
    "DHA non esterificato": "Unesterified DHA",
    "Destrometorfano": "Dextromethorphan",
    "Dicloroacetato": "Dichloroacetate",
    "Etosuccimide": "Ethosuximide",
    "Felbamato": "Felbamate",
    "Fenfluramina": "Fenfluramine",
    "Fenilbutirrato sodico": "Sodium phenylbutyrate",
    "Fenitoina": "Phenytoin",
    "Geranilgeraniolo": "Geranylgeraniol",
    "Glicerolo fenilbutirrato": "Glycerol phenylbutyrate",
    "Glicina": "Glycine",
    "Ketamina": "Ketamine",
    "L-citrullina": "L-citrulline",
    "L-serina": "L-serine",
    "Lamotrigina": "Lamotrigine",
    "Litio": "Lithium",
    "Mecasermina": "Mecasermin",
    "Memantina": "Memantine",
    "Metformina": "Metformin",
    "Minociclina": "Minocycline",
    "N-acetilcisteina": "N-acetylcysteine",
    "Nicotinamide riboside cloruro": "Nicotinamide riboside chloride",
    "Oxcarbazepina": "Oxcarbazepine",
    "Piperina": "Piperine",
    "Piruvato sodico": "Sodium pyruvate",
    "Pridopidina": "Pridopidine",
    "Retigabina": "Retigabine",
    "Ribitolo": "Ribitol",
    "Riluzolo": "Riluzole",
    "Stiripentolo": "Stiripentol",
    "Taurina": "Taurine",
    "Tiagabina": "Tiagabine",
    "Tiamina": "Thiamine",
    "Tipepidina": "Tipepidine",
    "Topiramato": "Topiramate",
    "Trealosio": "Trehalose",
    "Trieptanoina": "Triheptanoin",
    "Ubichinolo-10": "Ubiquinol-10",
    "Uridina triacetato": "Uridine triacetate",
    "Valproato": "Valproate",
    "eNRG1 ricombinante": "Recombinant eNRG1",
    "γ-L-glutammil-L-cisteina": "γ-L-glutamyl-L-cysteine",
}


def ranking_compound_label(compound):
    """Use English display names while retaining the ranking and catalogue keys."""
    return RANKING_COMPOUND_LABELS.get(compound, compound)


def ranking_table(root, directory):
    directory = directory or (root / "files/coordination/adv-codex-loop/wooree_sab_ranking_dinamico_20261204")
    snapshots = [(int(m[1]), p) for p in directory.glob("snapshot_*.tsv")
                 if (m := re.fullmatch(r"snapshot_(\d+)\.tsv", p.name))]
    if not snapshots:
        raise ValueError("No local SCI_CODEX ranking snapshots available at " + str(directory))
    iteration, path = max(snapshots)
    raw = path.read_bytes()
    table = list(csv.DictReader(io.StringIO(raw.decode()), delimiter="\t"))
    if not table or not {"goal", "compound", "scenario", "score", "decision", "qualified"}.issubset(table[0]):
        raise ValueError("Incomplete or unsupported SCI_CODEX ranking snapshot")
    return iteration, path, hashlib.sha256(raw).hexdigest(), table


def rankings(root, directory, goal, scenario, term, limit):
    iteration, path, digest, table = ranking_table(root, directory)
    rows = [r for r in table if (not goal or r["goal"] == goal) and r["scenario"] == scenario
            and any(term.casefold() in name.casefold() for name in
                    (r["compound"], ranking_compound_label(r["compound"])))]
    return {"scope": "private working snapshot; research priorities", "iteration": iteration,
            "source": str(path), "sha256": digest, "matched": len(rows),
            "available_goals": sorted({r["goal"] for r in table}), "items": rows[:limit]}


def catalog_links(g, root, snapshot, iteration, compounds):
    """Only follow associations explicitly recorded in the same numbered SCI_CODEX catalogue."""
    catalog = snapshot.with_name("catalogo_" + str(iteration) + ".tsv")
    if not catalog.is_file():
        return {}, {}
    raw = catalog.read_bytes()
    rows = csv.DictReader(io.StringIO(raw.decode()), delimiter="\t")
    required = {"file", "composto iniziale associato", "stato indice"}
    if not required.issubset(rows.fieldnames or []):
        raise ValueError("Unsupported ranking catalogue: " + catalog.name)
    declared = defaultdict(set)
    _, tracked = source.tree_blobs(root, g["commit"])
    for number, row in enumerate(rows, 2):
        name, path = row["composto iniziale associato"], row["file"]
        if row["stato indice"] != "associato" or name not in compounds:
            continue
        parts = Path(path).parts
        if not parts or ".." in parts or Path(path).is_absolute():
            continue
        if path.startswith(source.BASE) and path in tracked:
            target = next((prefix + path for prefix in ("doc:", "source:") if prefix + path in g["nodes"]),
                          "source:" + path)
            kind = "source document"
        elif path.startswith("files/coordination/adv-codex-loop/") and path.endswith(".md"):
            target, kind = "working-source:" + path, "private dossier reference"
        else:
            continue
        if target not in g["nodes"]:
            g["nodes"][target] = dict(id=target, kind=kind, label=path, path=path, line=1,
                                      anchor="", status="catalogued reference", details={})
        declared[name].add((target, catalog.name + ":row " + str(number)))
    return declared, {"catalogue": catalog.name, "catalogue_sha256": hashlib.sha256(raw).hexdigest(),
                      "names_with_catalogued_sources": len(declared)}


def link_research_context(graph):
    """Expose related questions without changing the rank or its decision evidence.

    Only join via a unique, explicitly catalogued compound README. Labels,
    translations, text matches and graph distance cannot establish the link.
    """
    nodes = graph["nodes"]
    # Registered compounds can point at the aggregate register instead of a folder.
    # Join through the same document node on both sides, using only the top README.
    owners = defaultdict(set)
    for cid, doc, kind, _, _ in graph["edges"]:
        if kind == "dossier" and nodes[cid]["kind"] == "compound":
            expected = source.DRUG + "continuous_compounds/" + cid.removeprefix("compound:") + "/README.md"
            if nodes[doc].get("path") == expected:
                owners[doc].add(cid)
    dossiers, findings = defaultdict(set), defaultdict(dict)
    for a, b, kind, basis, note in graph["edges"]:
        if kind == "catalogued dossier association":
            dossiers[a].update(owners.get(b, ()))
        if kind == "related question only" and nodes[a]["kind"] == "classified finding":
            findings[b][a] = basis
    for group, targets in sorted(dossiers.items()):
        if len(targets) != 1:
            continue
        target = next(iter(targets))
        for fid, basis in sorted(findings.get(target, {}).items()):
            graph["edges"].append((group, fid, "related research", basis,
                                   "Via " + target + ". Check limits before interpreting the rank."))


def working_layer(graph, root, directory):
    iteration, path, digest, table = ranking_table(root, directory)
    g = dict(graph, nodes=dict(graph["nodes"]), edges=list(graph["edges"]))
    # Bind names only when an authoritative spelling matches. The others remain searchable.
    aliases = defaultdict(set)
    for n in g["nodes"].values():
        if n["kind"] in ("compound", "compound comparison"):
            cid = "compound:" + n["id"].split(":", 1)[1]
            aliases[source.slug(n["label"])].add(cid)
            aliases[source.slug(cid.split(":", 1)[1])].add(cid)
    linked, meta = catalog_links(g, root, path, iteration, {r["compound"] for r in table})
    for index, r in enumerate(table, 2):
        nid = "working:" + ":".join([r["scenario"], r["goal"], r["compound"]])
        name = r["compound"]
        targets = aliases[source.slug(name)]
        evidence = {"outcome": r.get("decision", ""), "availability": "unrecorded"}
        if len(targets) == 1:
            compound_id = next(iter(targets))
            comparison = g["nodes"].get(compound_id.replace("compound:", "comparison:", 1), {})
            reviewed = comparison.get("details", {}).get("decision_evidence", {})
            goal = {"crisi": "post-spasm epilepsy", "sviluppo": "development"}.get(r["goal"])
            if reviewed.get("source") and reviewed.get("goal") == goal:
                evidence = reviewed
        g["nodes"][nid] = dict(id=nid, kind="private working rank", label=ranking_compound_label(name),
            line=index, path=path.name, anchor="row " + str(index), status=r["goal"] + " · " + r["scenario"],
            details={**r, "SCI_CODEX iteration": iteration, "snapshot digest": digest, "decision_evidence": evidence})
        if linked.get(name):
            group = "working-compound:" + name
            if group not in g["nodes"]:
                g["nodes"][group] = dict(id=group, kind="private ranked compound", label=ranking_compound_label(name),
                    path=meta["catalogue"], line=1, anchor=name, status="SCI_CODEX catalogue",
                    details={"linked references": len(linked[name])})
                for target, basis in sorted(linked[name]):
                    g["edges"].append((group, target, "catalogued dossier association", basis,
                                       "Association recorded by SCI_CODEX; no inference of efficacy"))
            g["edges"].append((nid, group, "working evaluation of", path.name, ""))
        if len(targets) == 1:
            g["edges"].append((nid, compound_id, "same registered name", path.name, "working priority"))
    link_research_context(g)
    g["working"] = {"iteration": iteration, "source": path.name, "sha256": digest, "rank_rows": len(table), **meta}
    return g



def map_bytes(g):
    template = (HERE / "scientific_graph_view.html").read_text()
    for slot, ext in (("NAVIGATOR_STYLE_SLOT", "css"), ("NAVIGATOR_SCRIPT_SLOT", "js")):
        template = template.replace(slot, (HERE / f"scientific_graph_navigator.{ext}").read_text())
    # Source prose remains data even for strings containing a closing script tag.
    data = json.dumps(g, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    hints = json.dumps(dict(names=consultation.ALIASES, measures=consultation.MEASURES),
                       ensure_ascii=False).replace("<", "\\u003c")
    return template.replace("HINTS_DATA_SLOT", hints).replace("GRAPH_DATA_SLOT", data).encode()


def serve(root, rev, port):
    """Serve the public-scope view only. A change of revision is visible on refresh."""
    class LocalView(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path not in ("/", "/revision"):
                self.send_error(404)
                return
            try:
                sha = subprocess.check_output(["git", "rev-parse", "--verify", "--end-of-options",
                                               rev + "^{commit}"], cwd=root, text=True).strip()
                if self.path == "/revision":
                    payload, mime = sha.encode(), "text/plain"
                elif self.headers.get("If-None-Match") == '"' + sha + '"':
                    self.send_response(304)
                    self.end_headers()
                    return
                else:
                    payload, mime = map_bytes(graph_at(root, sha)), "text/html"
                self.send_response(200)
                self.send_header("Content-Type", mime + "; charset=utf-8")
                self.send_header("Content-Length", str(len(payload)))
                self.send_header("Cache-Control", "no-cache")
                self.send_header("ETag", '"' + sha + '"')
                self.end_headers()
                self.wfile.write(payload)
            except (OSError, ValueError, subprocess.CalledProcessError):
                self.send_error(503, "Graph unavailable")
    with ThreadingHTTPServer(("127.0.0.1", port), LocalView) as server:
        print("Local view: http://127.0.0.1:" + str(server.server_port), flush=True)
        server.serve_forever()


def brief_signature(revision):
    digest = hashlib.sha256(revision.encode())
    for name in ("scientific_graph.py", "scientific_graph_sources.py", "registry_records.py",
                 "repurposing_compound_analyses.py"):
        digest.update((HERE / name).read_bytes())
    for path in consultation_sources():
        digest.update(path.read_bytes())
    return digest.hexdigest()


def read_brief_index(path, signature, node=None):
    """Match both the exact committed revision and the reader before reusing a lab index."""
    if not path.is_file() or path.is_symlink():
        return None
    try:
        db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)
        try:
            if db.execute("select signature from version").fetchone() != (signature,):
                return None
            if node is None:
                return True
            row = db.execute("select payload from brief where id=?", (node,)).fetchone()
            return json.loads(row[0]) if row else {"found": False}
        finally:
            db.close()
    except (OSError, sqlite3.Error, ValueError):
        return None


NUMBERED_HEADING = re.compile(r"\b(ADV-\d+)\s+\d{4}-\d{2}-\d{2}\b")
# A boundary the numbered form does not show (2026-12-15, ADV STRATEGY-47): after a `|` or `||` separator, `ADV <date> (ADV-n ...)`, a bare `ADV <date>` or another author's `IT55 <date>`.
SEPARATED_HEADING = re.compile(r"(?:^|\|\|?)\s*(?P<head>(?P<who>[A-Z][A-Za-z_]*\d*)\s+\d{4}-\d{2}-\d{2}(?!\d)(?:\s*\((?P<paren>[^)]*)\))?)")


def note_spans(text):
    """Every dated-note boundary of a `next_action` as (ref, label, start, end), in order; the one place that cuts it.

    A numbered heading `ADV-n <date>` is indexed under that id. A separated heading `| ADV <date> (ADV-n, tags)` is indexed under n when the parenthesis holds exactly one ADV id; with none or several
    (`ADV-242, ADV-244`), or for another author's heading (`|| IT55 <date>`) or a bare `| ADV <date>`, it ends the previous note and is kept UNINDEXED (ref None): the text stays reachable by its offset and is
    never credited to a neighbour. A bare mention of an id is not a heading. Text and offsets are the source's own."""
    marks = [(m.start(), m[1], m[0]) for m in NUMBERED_HEADING.finditer(text)]
    taken = {start for start, _, _ in marks}
    for m in SEPARATED_HEADING.finditer(text):
        start = m.start("head")
        if start in taken or not re.fullmatch(r"ADV|[A-Z]{2,}[A-Za-z_]*\d*", m["who"]):
            continue
        ids = re.findall(r"ADV-\d+", m["paren"] or "") if m["who"] == "ADV" else []
        marks.append((start, ids[0] if len(ids) == 1 else None, m["head"]))
    marks.sort(key=lambda mark: mark[0])
    return [(ref, label, start, marks[i + 1][0] if i + 1 < len(marks) else len(text)) for i, (start, ref, label) in enumerate(marks)]


def review_notes(text):
    """The indexed notes of a `next_action`: (id, text) cut at every boundary `note_spans` knows, so a later author's text never spills into the note before it."""
    for ref, _, start, end in note_spans(text):
        if ref:
            yield ref, text[start:end].strip()


def unindexed_headers(text):
    """Headings that bound a note but name no single ADV id: label and character offset only."""
    return [f"{label} at character {start}" for ref, label, start, _ in note_spans(text) if not ref]


CORRECTION_WORD = re.compile(r"(?i)\b(?:correct(?:ion|ions|ed|s)|withdr(?:aw|awn|awal|ew)|supersed(?:ed|es)|retract(?:ed|ion|ions)|erratum)\b")
PREVIEW_CHARS = 270          # what `brief` shows of a field


def correction_pointers(details):
    """Where correction language sits OUTSIDE what the brief shows, as a field and a character offset only (2026-12-15, ADV STRATEGY-44).

    A lexical match is a place to look, never a finding: no text is copied, no verdict is drawn, and a bare ADV identifier matches nothing. `why_now` is not shown at all; `outcome` is
    shown to PREVIEW_CHARS; `next_action` is shown through its dated notes, and a note already flagged in `correction_flags` is not pointed at twice."""
    out = []
    for field in ("why_now", "next_action", "outcome"):
        text = details.get(field) or ""
        shown = PREVIEW_CHARS if field == "outcome" else 0
        flagged = []
        if field == "next_action":
            for ref, _, start, stop in note_spans(text):
                if ref and re.search(r"\bcorrect(?:ion|ed|s)\b", text[start:stop], re.I):
                    flagged.append((start, stop))
        hits = [m.start() for m in CORRECTION_WORD.finditer(text) if m.start() >= shown and not any(a <= m.start() < b for a, b in flagged)]
        if hits:
            out.append(f"{field}: {len(hits)} match(es), first at character {hits[0]} of {len(text)}")
    return out


EXCERPT_MARK = "… [excerpt]"
# The field that decides when the work is due. `outcome` keeps its own preview and offset pointers (correction_pointers), so it is not restored here.
PORTFOLIO_CONDITION_FIELDS = ("resume_when",)


def portfolio_row(root, commit, node):
    raw = subprocess.check_output(["git", "show", commit + ":" + source.PORTFOLIO], cwd=root)
    return next((r for r in csv.DictReader(io.StringIO(raw.decode()), delimiter="\t") if r["id"] == node), None)


def brief_rows(graph):
    """Navigation only. Preserve complete limits on findings, keep large fields out of previews."""
    links = link_index(graph)
    nodes = graph["nodes"]
    priority = {"contradicts": 0, "qualifies": 1, "corrects interpretation": 2, "classified finding": 2,
                "analysis linked to study": 2, "indexed under topic": 2, "related question only": 2,
                "dossier evidence": 3, "documented in": 3, "paper identity": 3}
    disputed = {end for a, b, rel, _, _ in graph["edges"]
                if rel in ("contradicts", "qualifies") for end in (a, b)}

    def order(edge):
        other, _, relation, _, _ = edge
        return priority.get(relation, 4 if other in disputed else 5), other

    def short(value, length):
        value = source.compact(value)
        return value if len(value) <= length else value[:length] + EXCERPT_MARK

    for key, n in nodes.items():
        d = n["details"]
        path = n["path"]
        result = dict(found=True, id=key, kind=n["kind"], status=short(n["status"], 120),
                      source=path if "://" in path else f"{path}:{n['line']}")
        if d.get("reviewed_correction"):
            result["reviewed_correction"] = d["reviewed_correction"]
        if n["kind"] == "reviewed correction":
            result.update(label=n["label"], source_fields=d["source_fields"])
        elif n["kind"] == "intervention card":
            result.update(label=n["label"])
            result.update({k: d[k] for k in ("directional_summary", "assessment", "limits", "input_sha256") if k in d})
        elif n["kind"] in ("disease assertions", "drug assertions"):
            # A change in the measurement or its provenance need not change its direction.
            raw = json.dumps(d, ensure_ascii=False, sort_keys=True, allow_nan=False).encode()
            result.update(label=n["label"], assertion_sha256=hashlib.sha256(raw).hexdigest())
            result.update({k: d[k] for k in ("shared_origin", "receipt", "receipt_reference",
                          "evidence_scope", "reading_depth", "epistemic_status", "endpoint") if k in d})
            for field in ("note", "measured_result_note"):
                if d.get(field):
                    result[field] = short(d[field], 270)
        elif n["kind"] == "classified finding":
            result.update({k: d[k] for k in ("attribution", "version", "evidence_sets") if k in d})
            result.update(label=n["label"], limits=d["evidence_scope"], context=d["context"],
                          endpoint=d["endpoint"], reading_depth=d["reading_depth"])
        else:
            result["label"] = short(n["label"], 180)
            for field in ("decision", "decision_at_stake_max200", "resume_when", "uncertainty",
                          "what changes the decision", "evidence_scope", "outcome"):
                if d.get(field):
                    result[field] = short(d[field], 270)
        if n["kind"] == "research portfolio":
            entries = list(review_notes(d.get("next_action", "")))
            if entries:
                result["dated_notes"] = [ref for ref, _ in entries]
                result["correction_flags"] = [
                    ref for ref, note in entries if re.search(r"\bcorrect(?:ion|ed|s)\b", note, re.I)
                ]
        if n["kind"] == "research portfolio":
            outside = correction_pointers(d)
            if outside:
                result["correction_language_outside_preview"] = outside
        near = sorted(links.get(key, ()), key=order)
        result["total_links"] = len(near)
        result["links"] = [[direction, relation, other] for other, direction, relation, _, _ in near[:10]]
        yield key, json.dumps(result, ensure_ascii=False, separators=(",", ":"))


BRIEF_INDEX = Path("files/scientific_graph_cache/brief.sqlite")


def prepare_briefs(root, graph, wanted=None):
    """One replaceable file per checkout. A read-only checkout can still answer directly."""
    path = root / BRIEF_INDEX
    signature = brief_signature(graph["commit"])
    if wanted is None and read_brief_index(path, signature):
        return
    answer = {"found": False}
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=path.parent) as temp:
            stage = Path(temp) / "index"
            db = sqlite3.connect(stage)
            try:
                db.execute("create table version(signature text)")
                db.execute("insert into version values (?)", (signature,))
                db.execute("create table brief(id text primary key, payload text)")
                for key, payload in brief_rows(graph):
                    if wanted == key:
                        answer = json.loads(payload)
                    db.execute("insert into brief values (?,?)", (key, payload))
                db.commit()
            finally:
                db.close()
            os.replace(stage, path)
    except (OSError, sqlite3.Error):
        if wanted is not None:
            for key, payload in brief_rows(graph):
                if key == wanted:
                    return json.loads(payload)
    return answer


def brief(root, rev, node, limit, notes=(), locators=False):
    commit = subprocess.check_output(
        ["git", "rev-parse", "--verify", "--end-of-options", rev + "^{commit}"],
        cwd=root, text=True).strip()
    signature = brief_signature(commit)
    result = read_brief_index(root / BRIEF_INDEX, signature, node)
    if result is None:
        # Linked worktrees can use the curator's prebuilt snapshot, never a different revision.
        common = Path(subprocess.check_output(
            ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
            cwd=root, text=True).strip())
        if common.name == ".git" and common.parent != root.resolve():
            result = read_brief_index(common.parent / BRIEF_INDEX, signature, node)
    if result is None:
        result = prepare_briefs(root, graph_at(root, commit), node)
    if result["found"] and result["kind"] == "research portfolio":
        # The stored brief cuts a long field; the condition that schedules the work is restored from the row at this commit.
        clipped = [f for f in PORTFOLIO_CONDITION_FIELDS if str(result.get(f, "")).endswith(EXCERPT_MARK)]
        row = portfolio_row(root, commit, node) if clipped else None
        if row:
            for field in clipped:
                result[field] = source.compact(row[field])
            result["restored_in_full"] = clipped
    if notes:
        if not result["found"] or result["kind"] != "research portfolio":
            raise ValueError("Select a portfolio node to read dated notes")
        row = portfolio_row(root, commit, node)
        excerpts = list(review_notes(row.get("next_action") or ""))
        result["selected_notes"] = [note for ref, note in excerpts if ref in notes]
        result["missing_notes"] = sorted(set(notes) - {ref for ref, _ in excerpts})
        loose = unindexed_headers(row.get("next_action") or "")
        if loose:
            result["unindexed_headers"] = loose            # a note id listed in missing_notes may sit under one of these: absent from the index is not absent from the row
    if result["found"]:
        result["links"] = result["links"][:limit]
        result["omitted_links"] = result["total_links"] - len(result["links"])
    if locators and result["found"]:
        result["locators"] = consult(root, commit, "locators", node, limit=min(limit, 3))
    return {"commit": commit, **result,
            "scope": "Navigation only. Verify the source, limits and contrary records. Missing links are inconclusive."}


def combination_review(root, graph, *, history=False):
    """Load only versioned review files, even when the checkout has newer work."""
    from combinations import DIRECTORY, read_reviews
    _, files = source.tree_blobs(root, graph["commit"])
    prefix = DIRECTORY.as_posix() + "/"
    def included(name):
        return name.startswith(prefix) and re.fullmatch(
            r"(?:delivery/)?\d{4}-\d{2}-\d{2}(?:\.\d{2})?\.json", name[len(prefix):])

    with tempfile.TemporaryDirectory() as directory:
        folder = Path(directory)
        for name, body in source.blobs(root, files, included):
            path = folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding="utf-8")
        review = read_reviews(folder, graph["commit"], graph["nodes"])
        if history:
            review["consultation_history"] = consultation.history_limits(folder / DIRECTORY, review)
        return review


def consult(root, rev, view="brief", node_id="", query="", family="", since="", offset=0, limit=3):
    graph = graph_at(root, rev)
    previous = review = None
    combo = view == "combination" or (view in ("brief", "history", "changes", "turning_points")
                                      and node_id.startswith("combination:"))
    if view == "changes" and since:
        old = graph_at(root, since)
        previous = combination_review(root, old) if combo else old["nodes"]
        since = old["commit"]
    if combo:
        review = combination_review(root, graph, history=view in ("history", "turning_points"))
    return consultation.consult(graph["nodes"], graph["commit"], view, node_id, query, family,
                                since, offset, limit, previous, review, graph.get("inactive"))


def usage_file(root):
    return root / "files/scientific_graph_cache/usage.jsonl"


def record_usage(root, action, elapsed, size, *, measured=False, matched=None):
    # No terms, names, ranking values or provider estimates enter the event stream.
    event = dict(utc=datetime.now(timezone.utc).isoformat(), action=action,
                 wall_seconds=round(elapsed, 4), output_bytes=size, measured=measured, matched=matched)
    path = usage_file(root)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as log:
            log.write(json.dumps(event) + "\n")
    except OSError:
        pass


def usage(root, worktrees=False, since=""):
    """Local CLI counts only. No prompts, identities or file names in the returned aggregate."""
    roots = [root]
    if worktrees:
        entries = subprocess.check_output(
            ["git", "worktree", "list", "--porcelain", "-z"], cwd=root
        ).decode().split("\0")
        roots = [Path(s[9:]) for s in entries if s.startswith("worktree ")]
    if since:
        since = datetime.strptime(since, "%Y-%m-%d").date().isoformat()
    rows = []
    skipped = measured = logs = 0
    for checkout in roots:
        path = usage_file(checkout)
        if not path.is_file() or path.is_symlink():
            continue
        logs += 1
        for line in path.read_text(errors="replace").splitlines():
            try:
                row = json.loads(line)
                if (not isinstance(row, dict) or not isinstance(row.get("utc"), str)
                        or not isinstance(row.get("action"), str)
                        or not isinstance(row.get("wall_seconds"), (int, float))
                        or not isinstance(row.get("output_bytes"), int)):
                    raise ValueError
            except ValueError:
                skipped += 1
                continue
            if row["utc"][:10] < since:
                continue
            if row.get("measured"):
                measured += 1
                continue
            rows.append(row)
    groups = defaultdict(list)
    for row in rows:
        groups[row["action"]].append(row)
    return {"observations": len(rows), "logs": logs, "invalid_rows": skipped,
        "measurements_excluded": measured,
        "scope": "Local CLI only. Older tests may be included. Calls cannot establish scientific use.",
        "actions": {k: {
        "uses": len(rs), "empty": sum(r.get("matched") is False for r in rs),
        "median_wall_seconds": statistics.median(r["wall_seconds"] for r in rs),
        "median_output_bytes": statistics.median(r["output_bytes"] for r in rs)}
        for k, rs in sorted(groups.items())},
        "provider_tokens": None, "scientific_comprehension": "requires independent outcome review"}



def render_text(result):
    lines = []
    for name, value in result.items():
        if name in {"dated_notes", "correction_flags", "missing_notes"}:
            lines.append(name + " · " + ", ".join(value))
        elif name == "unindexed_headers":
            lines.append(name + " (headings with no single ADV id; read the row at `source`) · " + "; ".join(value))
        elif name == "correction_language_outside_preview":
            lines.append(name + " (read the field in the row at `source`) · " + "; ".join(value))
        elif isinstance(value, list):
            lines.append(f"{name} ({len(value)})")
            for v in value:
                if isinstance(v, dict) and "id" in v:
                    lines.append(f"  {v['id']} | {v['label']} | {v['kind']} | {v['path']}:{v['line']}")
                else:
                    lines.append("  " + source.compact(v))
        elif name == "details" and isinstance(value, dict):
            for field, item in value.items():
                lines.append(field + " · " + source.compact(item))
        else:
            lines.append(name + " · " + source.compact(value))
    return "\n".join(lines)


def cli():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=ROOT)
    p.add_argument("--rev", default="HEAD", help="committed tree; defaults to current checkout")
    p.add_argument("--json", action="store_true")
    p.add_argument("--limit", type=int, default=None)
    p.add_argument("--measure", action="store_true", help="report wall time and output bytes; provider tokens unknown")
    sub = p.add_subparsers(dest="action")
    sub.add_parser("overview")
    report = sub.add_parser("usage")
    report.add_argument("--worktrees", action="store_true", help="Aggregate local worktree logs")
    report.add_argument("--since", default="", help="First UTC day, YYYY-MM-DD")
    short = sub.add_parser("brief", help="Short navigation record for an exact node")
    short.add_argument("node")
    short.add_argument("--note", action="append", default=[], help="Dated ADV note in a portfolio row (repeatable)")
    short.add_argument("--locators", action="store_true", help="Expand up to three explicit references")
    view = sub.add_parser("consult", help="Optional public consultation views")
    view.add_argument("view", choices=consultation.VIEWS)
    view.add_argument("node_id", nargs="?", default="")
    view.add_argument("--query", default="")
    view.add_argument("--family", default="")
    view.add_argument("--since", default="")
    view.add_argument("--offset", type=int, default=0)
    view.add_argument("--limit", type=int, default=argparse.SUPPRESS)
    sub.add_parser("serve").add_argument("--port", type=int, default=8765)
    s = sub.add_parser("search")
    s.add_argument("question")
    s.add_argument("--kind", default="")
    s.add_argument("--context", default="")
    s.add_argument("--status", default="")
    for action in ("open", "impact", "path"):
        s = sub.add_parser(action)
        s.add_argument("node")
        if action == "path":
            s.add_argument("to")
        if action != "open":
            s.add_argument("--hops", type=int, default=3)
    sub.add_parser("diff").add_argument("previous")
    m = sub.add_parser("map")
    m.add_argument("output", type=Path)
    m.add_argument("--since", help="compare with an earlier committed snapshot")
    m.add_argument("--with-working-rankings", action="store_true")
    m.add_argument("--ranking-directory", type=Path)
    s = sub.add_parser("rankings")
    s.add_argument("compound", default="", nargs="?")
    s.add_argument("--directory", type=Path)
    s.add_argument("--goal", default="")
    s.add_argument("--scenario", default="base")
    a = p.parse_args()
    if a.limit is None:
        a.limit = 3 if a.action == "consult" else 10
    if a.limit < 1 or getattr(a, "hops", 1) < 0:
        p.error("Limit must be positive and hops non-negative")
    start = time.monotonic()
    if a.action == "serve":
        return serve(a.root, a.rev, a.port)
    if a.action == "usage":
        result = usage(a.root, a.worktrees, a.since)
    elif a.action == "brief":
        result = brief(a.root, a.rev, a.node, a.limit, a.note, a.locators)
    elif a.action == "consult":
        result = consult(a.root, a.rev, a.view, a.node_id, a.query, a.family, a.since, a.offset, a.limit)
    elif a.action == "rankings":
        result = rankings(a.root, a.directory, a.goal, a.scenario, a.compound, a.limit)
    else:
        g = graph_at(a.root, a.rev)
        if a.action in (None, "overview"):
            result = overview(g, a.limit)
        elif a.action == "search":
            items = search(g, a.question, a.kind, a.context, a.status)
            result = {"matched": len(items), "shown": min(len(items), a.limit),
                      "items": [concise(n) for n in items[:a.limit]], "scope": SCOPE}
        elif a.action == "open":
            if a.node not in g["nodes"]:
                raise ValueError("Unknown node: " + a.node)
            n = g["nodes"][a.node]
            adjacent = link_index(g)[a.node]
            result = {**n, "total_links": len(adjacent),
                      "links_by_type": dict(sorted(Counter(edge[2] for edge in adjacent).items())),
                      "links": adjacent[:a.limit]}
        elif a.action in ("impact", "path"):
            result = walk(g, a.node, getattr(a, "to", None), a.hops, a.limit, a.action == "impact")
        elif a.action == "diff":
            result = diff(graph_at(a.root, a.previous), g, a.limit)
        else:
            if a.output.suffix.lower() != ".html":
                raise ValueError("Choose an HTML output file")
            if a.since:
                g["changes"] = diff(graph_at(a.root, a.since), g, len(g["nodes"]) + len(g["edges"]))
            if a.with_working_rankings:
                if not a.output.resolve().is_relative_to((a.root / "files").resolve()):
                    raise ValueError("Save maps carrying private working scores under this checkout's files directory")
                g = working_layer(g, a.root, a.ranking_directory)
            if a.ranking_directory and not a.with_working_rankings:
                raise ValueError("--ranking-directory requires --with-working-rankings")
            atomic(a.output, map_bytes(g))
            result = {"map": str(a.output.resolve()), "scope": "private working view" if a.with_working_rankings else "committed sources"}
        result = {"commit": g["commit"], **result}
    output = json.dumps(result, ensure_ascii=False, indent=2) if a.json or a.action == "consult" else render_text(result)
    print(output)
    if a.action != "usage":
        matched = result.get("found")
        if "matched" in result:
            matched = bool(result["matched"])
        record_usage(a.root, a.action or "overview", time.monotonic()-start,
                     len((output + "\n").encode()), measured=a.measure, matched=matched)
    if a.measure:
        print(json.dumps({"wall_seconds": round(time.monotonic()-start, 4),
                          "output_bytes": len((output + "\n").encode()), "provider_tokens": None}), file=sys.stderr)


if __name__ == "__main__":
    try:
        cli()
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as err:
        sys.exit("Graph unavailable: " + str(err) + ". Open the original registry or use registry_records.py.")
