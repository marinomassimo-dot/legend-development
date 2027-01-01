"""Publish a file-readable, local-only navigator; its data shards need no running web server."""

import hashlib
import html
import json
import os
import re
import time
import tempfile
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def pack(obj):
    return json.dumps(obj, ensure_ascii=True, separators=(",", ":"))


def atomic(path, data):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        try:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        except BaseException:
            os.unlink(f.name)
            raise
    os.replace(f.name, path)


def asset(folder, payload):
    name = hashlib.sha256(payload).hexdigest() + ".js"
    if not (folder / name).exists():
        atomic(folder / name, payload)
    return name


GRACE = 7 * 86400
BOOTSTRAP = b"window.LEGEND_CATALOG="
SCRIPT_TAG = '<script src="ASSET_PREFIX/CATALOG_SCRIPT"></script>'


def private_page(page, assets, used, template, url, meta):
    """The curator holds its output lock. Only the current private HTML needs the index."""
    if template.count(SCRIPT_TAG) != 1:
        raise ValueError("Missing or ambiguous catalogue bootstrap")
    # Replace placeholders only in the template. HTML parsers recognize </script>
    # even in a JS string. JSON escapes preserve the value and the synchronous load.
    before, after = template.split(SCRIPT_TAG)
    data = pack(meta).replace("<", r"\u003c")
    html_page = (before.replace("ASSET_PREFIX", url) +
                 "<script>window.LEGEND_CATALOG=" + data + ";</script>" +
                 after.replace("ASSET_PREFIX", url))

    ledger = assets.parent / "nav-retired.json"
    migration = not ledger.exists()
    previous = {} if migration else json.loads(ledger.read_bytes())
    if not isinstance(previous, dict) or any(type(t) is not int or t <= 0 for t in previous.values()):
        raise ValueError("Invalid catalogue retirement dates")
    # A returning shard must lose its former expiry BEFORE it becomes reachable.
    # An interruption here can extend its lifetime, never shorten it.
    if used.intersection(previous):
        previous = {k: v for k, v in previous.items() if k not in used}
        atomic(ledger, pack(previous).encode())

    outgoing = set()
    if migration and page.exists():
        outgoing = set(re.findall(r"nav/([0-9a-f]{64}\.js)", page.read_text()))
    atomic(page, html_page.encode())
    now = int(time.time()) + 1
    retired = {}
    legacy = []
    for item in assets.glob("*.js"):
        if (item.name in used or not re.fullmatch(r"[a-f0-9]{64}\.js", item.name)
                or item.is_symlink() or not item.is_file()):
            continue
        if migration:
            # One-time migration. Preserve every surviving lazy shard for at
            # least another week, including those from incomplete old editions.
            with item.open("rb") as f:
                if f.read(len(BOOTSTRAP)) == BOOTSTRAP:
                    legacy.append((item.stat().st_mtime, item.name))
                    continue
        since = previous.get(item.name, now)
        if now - since > GRACE:
            item.unlink()
        else:
            retired[item.name] = since
    # Old synchronous indexes were written once per scan. Age each from
    # the next scan, protecting the final external index for a full week.
    legacy.sort()
    for pos, (_, name) in enumerate(legacy):
        retired[name] = int(legacy[pos + 1][0]) + 1 if pos + 1 < len(legacy) else now
    for name in outgoing.intersection(retired):
        retired[name] = now
    if retired != previous or migration:
        atomic(ledger, pack(retired).encode())


def partition(key):
    # Browser uses the same 8-bit polynomial on ASCII identifiers.
    v = 0
    for ch in key:
        v = (v * 31 + ord(ch)) % 128
    return v


def publish(db, root, folder, semantic, status, *, public_page=None, notes=None):
    assets = folder / "nav"
    assets.mkdir(mode=0o700, parents=True, exist_ok=True)
    sources = []
    indexed = {}
    refs = defaultdict(list)
    targets = defaultdict(lambda: defaultdict(list))
    sections = defaultdict(list)
    semantic_ids = defaultdict(list)
    for row in db.execute(
        "select id,scope,path,mode,bytes,base from src order by scope,path"
    ):
        i, scope, path, mode, size, base = row
        sources.append([i, scope, path, mode, size, "" if public_page else base])
        indexed[scope, path] = i
    rank_source = semantic.get("working", {}).get("directory", "")
    for n in semantic["nodes"].values():
        i = indexed.get(("integrato", n["path"])) or indexed.get(
            ("laboratorio", n["path"])
        )
        if not i and public_page:
            i = indexed.get(("SCI_CODEX", n["path"])) or indexed.get(("ADV", n["path"]))
        if not i and rank_source and "/" not in n["path"]:
            i = indexed.get(
                (
                    "integrato" if public_page else "laboratorio",
                    rank_source + "/" + n["path"],
                )
            )
        if i:
            semantic_ids[i].append([n["id"], n["label"], n["kind"]])
    for i, key, line in db.execute(
        "select src,key,firstline from ref order by src,key"
    ):
        refs[i].append([key, line])
        targets[partition(key)][key].append(i)
    # Keep register navigation record-level even when offline. The complete text is in the FTS index.
    for i, line, title in db.execute(
        "select p.src,p.line,p.title from part p join src on src.id=p.src where (src.path like '%/registries/%' or src.path like '%/ledger/%' or src.path like '%_current.md' or src.path like '%/mdt_%') and p.title not like '%.md' order by p.src,p.line"
    ):
        sections[i].append([line, title])
    history = defaultdict(list)
    for idx, seen, before, after in db.execute("""
        select id,seen,before_stamp,after_stamp from (
            select s.id,c.seen,c.before_stamp,c.after_stamp,
                   row_number() over (partition by s.id order by c.seq desc) as position
            from change_log c join src s on s.scope=c.scope and s.path=c.path
        ) where position<=12 order by id,position
    """):
        history[idx].append([seen, before, after])
    groups = defaultdict(dict)
    for i, scope, path, mode, size, base in sources:
        if (
            i in refs
            or i in semantic_ids
            or i in sections
            or i in history
            or (notes and i in notes)
        ):
            groups[i // 100][i] = [refs[i], semantic_ids[i], sections[i], history[i]]
            if notes and i in notes:
                groups[i // 100][i].append(notes[i])
    used = set()

    def shard(table):
        out = {}
        for bucket, values in table.items():
            name = asset(assets, ("window.GRAPH_CHUNK(" + pack(values) + ");").encode())
            out[bucket] = name
            used.add(name)
        return out

    edge_pages = defaultdict(list)
    entries = []
    last_id = None

    def flush_edges():
        if entries:
            name = asset(
                assets, ("window.GRAPH_CHUNK(" + pack(entries) + ");").encode()
            )
            edge_pages[last_id].append(name)
            used.add(name)
            entries.clear()

    for i, line, subj, pred, obj, quals in db.execute(
        "select src,line,subject,predicate,object,qualifiers from directed order by src,line"
    ):
        if i != last_id or len(entries) == 80:
            flush_edges()
        last_id = i
        entries.append([line, subj, pred, obj, json.loads(quals)])
    flush_edges()
    meta = {
        "edge_pages": edge_pages,
        "groups": shard(groups),
        "identities": shard(targets),
        "sources": sources,
        "state": status,
    }
    template = (HERE / "portal.html").read_text()
    page = public_page or root / "files" / "atlante-legend.html"
    url = html.escape(os.path.relpath(assets, page.parent))
    if not public_page:
        private_page(page, assets, used, template, url, meta)
        return page

    # Public readers validate the separately hashed index against this pointer.
    script = asset(assets, BOOTSTRAP + pack(meta).encode() + b";")
    used.add(script)
    atomic(
        folder / "catalogue-index.json",
        pack({"revision": status["revision"], "asset": script}).encode(),
    )
    atomic(
        page,
        template.replace("ASSET_PREFIX", url).replace("CATALOG_SCRIPT", script).encode(),
    )
    for item in assets.glob("*.js"):
        if item.name not in used and time.time() - item.stat().st_mtime > GRACE:
            item.unlink()
    return page
