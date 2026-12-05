"""Build the static LEGEND atlas from a committed revision and its published research records."""

import argparse
from collections import defaultdict
import hashlib
import html
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
from urllib.parse import quote

from catalog import Blobs, classify, keys, tree
from portal import publish
from published_inputs import DATA
from records import declared_relations

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "framework/scripts"))
import scientific_graph as science

sys.path.insert(0, str(ROOT / "scripts"))
from public_release_gate import PARENT_ORIGIN, scan_privacy_and_secrets


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )


def index_sources(db, root, files, lab):
    db.executescript("""
        create table src(id integer primary key,scope,path,mode,bytes,base);
        create table ref(src integer,key text,firstline integer);
        create table part(src integer,line integer,title text);
        create table directed(src integer,line integer,subject,predicate,object,qualifiers);
        create table change_log(seq,scope,path,seen,before_stamp,after_stamp);
    """)
    notes = {}
    blobs = Blobs(root)
    try:
        for path, src in sorted(files.items()):
            mode = classify(src)
            idx = db.execute(
                "insert into src values(null,?,?,?,?,?)",
                ("integrato", path, mode, src.size, ""),
            ).lastrowid
            if mode != "testo" or path.startswith(DATA.as_posix() + "/"):
                continue
            body = blobs.read(src).decode("utf-8-sig", errors="replace")
            refs = dict.fromkeys(keys(path), 1)
            register = (
                "/registries/" in path
                or path.startswith("ledger/")
                or path.endswith("_current.md")
            )
            for line, text in enumerate(body.splitlines(), 1):
                for key in keys(text):
                    refs.setdefault(key, line)
                if register and text.startswith(("# ", "## ", "### ", "#### ")):
                    db.execute(
                        "insert into part values(?,?,?)",
                        (idx, line, text.strip("# ").strip()[:240]),
                    )
            db.executemany(
                "insert into ref values(?,?,?)", ((idx, k, v) for k, v in refs.items())
            )
            if path.startswith("disease-models/wwox/") and path.endswith(
                (".tsv", ".csv")
            ):
                # Expose the declared triple with its line. The original table carries all additional columns.
                for line, sub, pred, target, _ in declared_relations(path, body):
                    db.execute(
                        "insert into directed values(?,?,?,?,?,?)",
                        (idx, line, sub, pred, target, "{}"),
                    )
    finally:
        blobs.close()
    for text in lab.read_text().splitlines():
        scope, path, mode, refs, note = json.loads(text)
        idx = db.execute(
            "insert into src values(null,?,?,?,?,?)", (scope, path, mode, 0, "")
        ).lastrowid
        db.executemany("insert into ref values(?,?,?)", ((idx, key, 1) for key in refs))
        if note and not PARENT_ORIGIN.search(note):
            notes[idx] = note
    return notes


def source_url(node):
    return "atlante-wwox.html#" + quote(node["id"], safe="")


def dashboard(out, state, graph):
    e = html.escape
    goals = {"crisi": "Epilessia post-spasmi", "sviluppo": "Sviluppo"}
    grouped = defaultdict(dict)
    for n in graph["nodes"].values():
        r = n["details"]
        if n["kind"] == "private working rank" and r["scenario"] == "base":
            grouped[r["compound"]][r["goal"]] = n
    groups = {}
    names = []
    for compound, items in sorted(grouped.items()):
        name = hashlib.sha256(compound.encode()).hexdigest()[:16] + ".json"
        names.append({"compound": compound, "record": "composti/" + name})
        rows = {}
        for goal, node in items.items():
            rows[goal] = {**node["details"], "record": source_url(node)}
        write_json(
            out / "composti" / name,
            {
                "compound": compound,
                "iteration": graph["working"]["iteration"],
                "goals": rows,
            },
        )
    tables = []
    for key, title in goals.items():
        nodes = sorted(
            (xs[key] for xs in grouped.values() if key in xs),
            key=lambda n: int(n["details"]["rank"]),
        )
        groups[key] = [
            {
                "compound": n["label"],
                "rank": n["details"]["rank"],
                "score": n["details"]["score"],
                "qualified": n["details"]["qualified"],
                "record": source_url(n),
            }
            for n in nodes
        ]
        rows = "".join(
            "<tr><td>"
            + e(str(row["rank"]))
            + '</td><th scope="row"><a href="'
            + row["record"]
            + '">'
            + e(row["compound"])
            + "</a></th><td>"
            + e(str(row["score"]))
            + "</td></tr>"
            for row in groups[key]
        )
        tables.append(
            "<section><h2>"
            + title
            + "</h2><table><thead><tr><th>Pos.</th><th>Composto</th><th>Score / 100</th></tr></thead><tbody>"
            + rows
            + "</tbody></table></section>"
        )
    brief = {
        "revision": state["revision"],
        "date": state["checked"],
        "iteration": graph["working"]["iteration"],
        "sources": state["scopes"],
        "nodes": len(graph["nodes"]),
        "edges": len(graph["edges"]),
        "ranking": groups,
        "compounds": names,
    }
    write_json(out / "indice.json", brief)
    template = (Path(__file__).parent / "pages.html").read_text()
    (out / "index.html").write_text(
        template.replace("RANKING_TABLES", "".join(tables))
        .replace("UPDATE_DATE", e(state["checked"][:10]))
        .replace("ROUND_NUMBER", str(brief["iteration"]))
        .replace("NODE_COUNT", format(brief["nodes"], ",").replace(",", "."))
        .replace("EDGE_COUNT", format(brief["edges"], ",").replace(",", "."))
    )


def build(root, out):
    out.mkdir(parents=True, exist_ok=True)
    commit, files = tree(root, "HEAD")
    data = root / DATA
    graph = science.working_layer(science.graph_at(root, commit), root, data)
    graph.update(public_atlas=True, private_catalogue="catalogo.html")
    graph["working"]["directory"] = DATA.as_posix()
    for node in graph["nodes"].values():
        # Retain the finding, locator, qualifiers and route to the original source.
        for field in ("snippet", "excerpt"):
            node["details"].pop(field, None)
        if PARENT_ORIGIN.search(node["label"]):
            node["label"] = (
                "Osservazione genetica · "
                + node["path"].rsplit("/", 1)[-1]
                + " · "
                + node["anchor"]
            )
        node["details"] = {
            k: v
            for k, v in node["details"].items()
            if not PARENT_ORIGIN.search(json.dumps([k, v], ensure_ascii=False))
        }
    map_html = science.map_bytes(graph).replace(
        b"</header>",
        b'<a style="color:white" href="./">Atlante LEGEND</a><a style="color:white" href="catalogo.html">Catalogo delle fonti</a></header>',
        1,
    )
    (out / "atlante-wwox.html").write_bytes(map_html)
    with sqlite3.connect(":memory:") as db:
        notes = index_sources(db, root, files, data / "laboratory.jsonl")
        state = {
            "public": True,
            "revision": commit,
            "semantic_nodes": len(graph["nodes"]),
            "errors": [],
            "checked": subprocess.check_output(
                ["git", "show", "-s", "--format=%cI", commit], cwd=root, text=True
            ).strip(),
            "coverage": dict(db.execute("select mode,count(*) from src group by mode")),
            "scopes": dict(db.execute("select scope,count(*) from src group by scope")),
        }
        publish(
            db, root, out, graph, state, public_page=out / "catalogo.html", notes=notes
        )
    dashboard(out, state, graph)
    findings = []
    scan_privacy_and_secrets(out, findings)
    blocks = [(f.code, f.path) for f in findings if f.severity == "BLOCK"]
    if blocks:
        raise ValueError(f"Public atlas release check: {blocks}")
    print(
        f"Atlas: {sum(state['scopes'].values())} sources, {len(graph['nodes'])} nodes, {len(graph['edges'])} edges, round {graph['working']['iteration']}",
        flush=True,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    build(args.root.resolve(), args.output.resolve())
