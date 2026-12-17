#!/usr/bin/env python3
"""Refresh and query the internal LEGEND atlas. Generated data stay in files/."""

from __future__ import annotations
import argparse
import fcntl
import html
import secrets
from http.cookies import SimpleCookie, CookieError
import hashlib
import json
import os
import re
import sqlite3
import subprocess
import sys
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from annotations import apply_annotations
from catalog import SCHEMA, update
from attachments import enrich
from portal import atomic, publish

HERE = Path(__file__).resolve().parent


def stamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def counts(db, query):
    return dict(db.execute(query))


def search_expression(q):
    words = re.findall(r"\w+", q, re.UNICODE)
    return " AND ".join('"' + word + '"' for word in words)


def matching_sources(db, query):
    expression = search_expression(query)
    if not expression:
        return []
    return [
        row[0]
        for row in db.execute(
            "select distinct p.src from search join part p on p.id=search.rowid where search match ?",
            (expression,),
        )
    ]


def search(db, q, limit):
    hit = search_expression(q)
    if not hit:
        return []
    return db.execute(
        """select s.id,s.scope,s.path,p.line,p.title,snippet(search,0,'[',']',' … ',18)
        from search join part p on p.id=search.rowid join src s on s.id=p.src
        where search match ? limit ?""",
        (hit, limit),
    ).fetchall()


def refresh(args, out):
    extras = []
    for value in args.include:
        label, sep, raw = value.partition("=")
        if not sep or not label or not raw:
            raise ValueError("--include requires label=/absolute/path")
        extras.append(("archivio:" + label, Path(raw).resolve()))
    with (out / "lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        db = sqlite3.connect(out / "catalog.sqlite", timeout=60)
        db.execute("pragma journal_mode=wal")
        db.executescript(SCHEMA)
        if args.fetch:
            # Normal authenticated fetch of a single configured remote; no source data are uploaded.
            try:
                fetched = subprocess.run(
                    [
                        "git",
                        "-C",
                        str(args.root),
                        "fetch",
                        "--quiet",
                        "--no-tags",
                        "development",
                        "refs/heads/main:refs/remotes/development/main",
                    ],
                    capture_output=True,
                    timeout=90,
                    check=False,
                )
                remote_ok = fetched.returncode == 0
            except subprocess.TimeoutExpired:
                remote_ok = False
        configured = db.execute("select v from state where k='extra_scopes'").fetchone()
        archives = json.loads(configured[0]) if configured else {}
        archives.update({label: str(path) for label, path in extras})
        db.execute(
            "insert or replace into state values('extra_scopes', ?)",
            (json.dumps(archives),),
        )
        db.commit()
        sha, delta, errors, excluded = update(
            db,
            args.root,
            args.rev,
            [(label, Path(path)) for label, path in archives.items()],
        )
        if args.fetch and not remote_ok:
            errors.append(
                ("Git", "development/main", "remote update failed")
            )
        extracted = enrich(db, args.root, args.attachment_seconds)
        sys.path.insert(0, str(HERE.parent / "scripts"))
        import scientific_graph

        graph = scientific_graph.graph_at(args.root, sha)
        # Precompute from the committed graph before attaching any private material.
        scientific_graph.prepare_briefs(args.root, graph)
        working_root = args.root / "files/coordination/adv-codex-loop"
        ranks = sorted(working_root.glob("wooree_sab_ranking_dinamico_*"), reverse=True)
        for directory in ranks:
            if not any(directory.glob("snapshot_*.tsv")):
                continue
            try:
                graph = scientific_graph.working_layer(graph, args.root, directory)
                graph["working"]["directory"] = str(directory.relative_to(args.root))
                break
            except (ValueError, OSError) as exc:
                errors.append(
                    ("SCI_CODEX", str(directory.relative_to(args.root)), str(exc))
                )
        graph, curation = apply_annotations(graph, db, out / "reviews")
        state = {
            "curation": curation,
            "checked": stamp(),
            "revision": sha,
            "changes": delta,
            "extracted": extracted,
            "errors": errors,
            "boundary": excluded,
            "coverage": counts(db, "select mode,count(*) from src group by mode"),
            "scopes": counts(db, "select scope,count(*) from src group by scope"),
            "sources": db.execute("select count(*) from src").fetchone()[0],
            "fragments": db.execute("select count(*) from part").fetchone()[0],
            "references": db.execute("select count(*) from ref").fetchone()[0],
            "semantic_nodes": len(graph["nodes"]),
            "semantic_edges": len(graph["edges"]),
            "declared_table_edges": db.execute(
                "select count(*) from directed"
            ).fetchone()[0],
            "scientific_inputs": graph["coverage"],
            "finding_review": graph.pop("finding_review", {}),
            "unresolved_scientific": graph["unresolved"],
            "working": graph.get("working", {}),
            "public_reader": public_reader_status(args.root, sha),
            "registered_sources": db.execute(
                "select count(*) from src where scope='integrato' and (path like '%/registries/%' or path like '%_current.md' or path like 'ledger/%')"
            ).fetchone()[0],
        }
        graph["private_catalogue"] = "atlante-legend.html"
        payload = scientific_graph.map_bytes(graph).replace(
            b"</header>",
            b'<a style="color:white" href="atlante-legend.html">Full catalog</a></header>',
            1,
        )
        atomic(args.root / "files/atlante-wwox.html", payload)
        publish(db, args.root, out, graph, state)
        atomic(
            out / "status.json",
            json.dumps(state, ensure_ascii=False, indent=2).encode(),
        )
        with (out / "history.jsonl").open("a") as f:
            f.write(
                json.dumps(
                    {
                        k: state[k]
                        for k in (
                            "checked",
                            "revision",
                            "sources",
                            "changes",
                            "extracted",
                            "coverage",
                            "errors",
                        )
                    },
                    ensure_ascii=False,
                )
                + "\n"
            )
        db.close()
        print(
            json.dumps(
                {
                    k: state[k]
                    for k in (
                        "checked",
                        "sources",
                        "fragments",
                        "references",
                        "semantic_nodes",
                        "semantic_edges",
                        "coverage",
                        "errors",
                    )
                },
                ensure_ascii=False,
            )
        )


def serve(root, out, port):
    token = secrets.token_urlsafe(48)
    # This file is the private entry point; the capability never appears in a URL or a log.
    entry = (
        '<!doctype html><html lang="en"><meta charset=utf-8><title>LEGEND private search</title>'
        '<meta name="referrer" content="no-referrer"><form method="post" '
        f'action="http://127.0.0.1:{port}/access"><input type="hidden" name="access" '
        f'value="{token}"><button>Open private text search</button></form></html>'
    )
    atomic(out / "ricerca-locale.html", entry.encode())

    class View(BaseHTTPRequestHandler):
        def local_host(self):
            return self.headers.get("Host") in {
                f"127.0.0.1:{port}",
                f"localhost:{port}",
            }

        def do_POST(self):
            try:
                size = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                size = 0
            if not self.local_host() or self.path != "/access" or not 0 < size < 256:
                self.send_error(403)
                return
            value = parse_qs(self.rfile.read(size)).get(b"access", [b""])[0]
            if not secrets.compare_digest(value, token.encode()):
                self.send_error(403)
                return
            self.send_response(303)
            self.send_header(
                "Set-Cookie",
                "legend_graph=" + token + "; HttpOnly; SameSite=Lax; Path=/",
            )
            self.send_header("Location", "/")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()

        def do_GET(self):
            cookie = SimpleCookie()
            try:
                cookie.load(self.headers.get("Cookie", ""))
            except CookieError:
                pass
            key = cookie.get("legend_graph")
            if (
                not self.local_host()
                or not key
                or not secrets.compare_digest(key.value.encode(), token.encode())
            ):
                self.send_error(403)
                return
            url = urlsplit(self.path)
            q = parse_qs(url.query)
            try:
                if url.path in {"/search", "/source"}:
                    with sqlite3.connect(
                        "file:" + str(out / "catalog.sqlite") + "?mode=ro", uri=True
                    ) as db:
                        if url.path == "/search":
                            data = json.dumps(
                                matching_sources(db, q.get("q", [""])[0])
                            ).encode()
                            mime = "application/json"
                        else:
                            idx = int(q["id"][0])
                            item = db.execute(
                                "select path,mode from src where id=?", (idx,)
                            ).fetchone()
                            if not item:
                                self.send_error(404)
                                return
                            rows = db.execute(
                                "select p.line,s.content from part p join search s on s.rowid=p.id where p.src=? order by p.id",
                                (idx,),
                            )
                            fragments = "".join(
                                '<pre style="white-space:pre-wrap" id="L'
                                + str(n)
                                + '">'
                                + html.escape(txt)
                                + "</pre>"
                                for n, txt in rows
                            )
                            data = (
                                '<!doctype html><html lang="en"><meta charset=utf-8><title>'
                                + html.escape(item[0])
                                + '</title><a href="/">LEGEND Atlas</a><h1>'
                                + html.escape(item[0])
                                + "</h1><p>"
                                + html.escape(item[1])
                                + "</p>"
                                + fragments
                                + "</html>"
                            ).encode()
                            mime = "text/html"
                else:
                    if url.path in {"/", "/atlante-legend.html", "/atlante-wwox.html"}:
                        p = root / "files" / (url.path[1:] or "atlante-legend.html")
                        mime = "text/html"
                    elif re.fullmatch(
                        r"/graph-curation/output/nav/[0-9a-f]{64}\.js", url.path
                    ):
                        p = out / "nav" / Path(url.path).name
                        mime = "text/javascript"
                    else:
                        self.send_error(404)
                        return
                    data = p.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", mime + "; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.send_header("X-Content-Type-Options", "nosniff")
                self.send_header("Referrer-Policy", "no-referrer")
                self.send_header("Cross-Origin-Resource-Policy", "same-origin")
                self.send_header("Cache-Control", "private, no-store")
                self.end_headers()
                self.wfile.write(data)
            except (OSError, sqlite3.Error, KeyError, ValueError):
                self.send_error(503, "Resource unavailable")

        def log_message(self, *args):
            pass

    ThreadingHTTPServer(("127.0.0.1", port), View).serve_forever()


READER = "framework/graph_curator/agent_access.py"


def public_reader_status(root, sha):
    """2026-12-16 (ADV STRATEGY-61/62): the MCP tool runs the INSTALLED copy of agent_access.py, which stayed on an old blob after the source changed. The installed blob is compared with the Git blob of
    the source AT THE REVISION THIS REFRESH DESCRIBES (the `sha` it passes to graph_at), never with a file beside this script: the worker runs from an installed layout with no sibling. `current` is
    True or False when both are known; None means the target blob could not be resolved (git or the revision missing), which is not a mismatch. Read-only."""
    try:
        data = (Path(root) / "files/graph-curation/bin/public-atlas/agent_access.py").read_bytes()
        installed = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
    except OSError:
        installed = None
    try:
        intended = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", "--quiet", f"{sha}:{READER}"],
                                  capture_output=True, text=True, timeout=30).stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        intended = None
    current = None if intended is None else (installed is not None and installed == intended)
    return {"installed": installed, "intended": intended, "revision": str(sha)[:12], "current": current}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=Path.cwd())
    ap.add_argument("--rev", default="HEAD")
    sub = ap.add_subparsers(dest="op", required=True)
    sync = sub.add_parser("refresh")
    sync.add_argument("--attachment-seconds", type=int, default=60)
    sync.add_argument("--include", action="append", default=[])
    sync.add_argument("--fetch", action="store_true")
    sub.add_parser("status")
    f = sub.add_parser("find")
    f.add_argument("query")
    f.add_argument("--limit", type=int, default=12)
    s = sub.add_parser("serve")
    s.add_argument("--port", type=int, default=8775)
    a = ap.parse_args()
    a.root = a.root.resolve()
    os.umask(0o077)
    out = a.root / "files/graph-curation/output"
    out.mkdir(mode=0o700, parents=True, exist_ok=True)
    if a.op == "refresh":
        refresh(a, out)
    elif a.op == "status":
        print((out / "status.json").read_text())
    elif a.op == "serve":
        serve(a.root, out, a.port)
    elif a.op == "find":
        with sqlite3.connect(
            "file:" + str(out / "catalog.sqlite") + "?mode=ro", uri=True
        ) as db:
            print(
                json.dumps(search(db, a.query, a.limit), ensure_ascii=False, indent=2)
            )


if __name__ == "__main__":
    main()
