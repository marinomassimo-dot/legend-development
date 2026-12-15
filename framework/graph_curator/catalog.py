"""Local source inventory. The integrated tree and private laboratory material keep distinct identities."""

from __future__ import annotations

import os
import csv
import json
from records import declared_relations
import re
import stat
import subprocess
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

MAX_TEXT = 12 * 1024 * 1024
TEXT = set(
    ".md .txt .rst .tsv .csv .json .jsonl .yaml .yml .xml .html .py .sh .js .sql .dot .mmd .ttl .toml .log .patch .diff .cff .tex .bib .ini .r .ipynb".split()
)
EXCLUDED = {
    ".git",
    ".aws",
    ".ssh",
    ".gnupg",
    ".codex",
    ".playwright-mcp",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    ".pytest_cache",
}
GENERATED = {
    "files/graph-curation/output",
    "files/graph-curation/bin",
    "files/scientific_graph_cache",
    "files/atlante-wwox.html",
    "files/atlante-legend.html",
    ".claude/worktrees",
    ".claude/jobs",
}
IDENTITY = re.compile(
    r'\b(?:PMID["\s:#-]*(\d{6,9})|(?:pubmed\.ncbi\.nlm\.nih\.gov/)(\d{6,9})|((?:(?:GO|MONDO|HP):\d{7}|HGNC:\d{1,7}))|((?:GSE|PMC)\d{4,10})|((?:MDT|CLAIM|INV|META)[ _:-]+\d{1,6})\b|(10\.\d{4,9}/[-._;()/:\w]+))',
    re.I,
)


def keys(text):
    for match in IDENTITY.finditer(text):
        a, b, ontology, accession, local, doi = match.groups()
        if a or b:
            yield "PMID:" + (a or b)
        elif local:
            yield re.sub(r"[ _:-]+", "-", local.upper())
        elif doi:
            yield "DOI:" + doi.rstrip(".,;:)").lower()
        else:
            yield (ontology or accession).upper()


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def names(data):
    return [os.fsdecode(x) for x in data.split(b"\0") if x]


def hidden(path):
    parts = Path(path).parts
    low = parts[-1].lower()
    return (
        any(d in EXCLUDED for d in parts)
        or any(path == g or path.startswith(g + "/") for g in GENERATED)
        or low.startswith(".env")
        or low
        in {
            "credentials",
            "credentials.json",
            "settings.local.json",
            "id_rsa",
            "id_ed25519",
        }
        or low.endswith((".key", ".pem", ".p12", ".pfx", ".sqlite-wal", ".sqlite-shm"))
    )


@dataclass
class Source:
    scope: str
    path: str
    stamp: str
    size: int
    base: Path
    sha: str = ""
    local: bool = False
    mode: str = ""


def tree(root, revision):
    sha = (
        git(root, "rev-parse", "--verify", "--end-of-options", revision + "^{commit}")
        .decode()
        .strip()
    )
    result = {}
    for entry in git(root, "ls-tree", "-rzl", sha).split(b"\0"):
        if not entry:
            continue
        meta, name = entry.split(b"\t", 1)
        mode, kind, oid, size = meta.split()
        path = os.fsdecode(name)
        if hidden(path):
            continue
        result[path] = Source(
            "integrato",
            path,
            oid.decode(),
            int(size) if size != b"-" else 0,
            root,
            sha,
            mode="" if mode in (b"100644", b"100755") else "collegamento",
        )
    return sha, result


def file_source(base, rel, scope):
    st = (base / rel).lstat()
    mode = "" if stat.S_ISREG(st.st_mode) else "collegamento"
    return Source(
        scope,
        rel,
        f"{st.st_dev}:{st.st_ino}:{st.st_size}:{st.st_mtime_ns}:{st.st_ctime_ns}",
        st.st_size,
        base,
        local=True,
        mode=mode,
    )


def scan_dir(base, start, scope, errors, excluded):
    def failed(exc):
        errors.append((scope, str(exc.filename), type(exc).__name__))

    if not (base / start).exists():
        return
    for directory, dirs, files in os.walk(
        base / start, followlinks=False, onerror=failed
    ):
        prefix = Path(directory).relative_to(base)
        for d in dirs.copy():
            rel = (prefix / d).as_posix()
            if hidden(rel) or (Path(directory) / d).is_symlink():
                dirs.remove(d)
                excluded[rel if rel in GENERATED else "runtime / link a directory"] += 1
        for name in files:
            rel = (prefix / name).as_posix()
            if hidden(rel):
                excluded["derivati / configurazione protetta"] += 1
                continue
            try:
                yield file_source(base, rel, scope)
            except OSError as exc:
                failed(exc)


def inventory(root, revision, extra):
    sha, canonical = tree(root, revision)
    sources = {("integrato", k): v for k, v in canonical.items()}
    errors = []
    excluded = Counter()
    # Local changes have independent provenance. A branch based on an older main does not shadow it.
    worktrees = [
        Path(x[9:])
        for x in names(git(root, "worktree", "list", "--porcelain", "-z"))
        if x.startswith("worktree ")
    ]
    private_roots = set()
    scanned = []
    for base in dict.fromkeys([root, *worktrees]):
        if not base.is_dir():
            errors.append(("worktree", str(base), "inaccessibile"))
            continue
        scope = "lavoro:" + str(base)
        scanned.append(base)
        try:
            head = git(base, "rev-parse", "HEAD").strip().decode()
            ancestor = git(base, "merge-base", sha, head).strip().decode()
            changes = names(
                git(base, "diff", "--name-only", "-z", ancestor, "--")
            ) + names(git(base, "ls-files", "--others", "--exclude-standard", "-z"))
            for rel in set(changes):
                if hidden(rel) or not (base / rel).is_file():
                    continue
                if (scope, rel) not in sources:
                    sources[scope, rel] = file_source(base, rel, scope)
        except (OSError, subprocess.CalledProcessError) as exc:
            errors.append((scope, "", str(exc)))
        roots = (
            ("files", "staging", "overlay", "backup", "tmp")
            if base == root
            else ("files", "overlay", "staging")
        )
        for name in roots:
            private = base / name
            if (
                not private.is_dir()
                or private.is_symlink()
                or private.resolve() in private_roots
            ):
                continue
            private_roots.add(private.resolve())
            label = "laboratorio" if base == root else scope
            for src in scan_dir(base, name, label, errors, excluded):
                sources[src.scope, src.path] = src
    for label, base in extra:
        if not base.is_dir():
            errors.append((label, str(base), "inaccessibile"))
            continue
        for src in scan_dir(base, ".", label, errors, excluded):
            sources[src.scope, src.path] = src
    return sha, *vanished_worktrees_dropped(root, scanned, sources, errors, excluded), excluded


def vanished_worktrees_dropped(root, scanned, sources, errors, excluded):
    """A worktree that existed when its scan began and is gone, and unlisted, when it ends was removed by someone else (2026-12-15: sync_pages.py deletes its temporary checkout of a published
    commit; one scan counted 14,924 file errors under it, the rerun on the same revision none). What it held can no longer be read, so its sources and errors are dropped and one line in `excluded` says
    how many worktrees went. A worktree that was never reachable stays an error ("inaccessibile"), and so does any error under a worktree that still exists."""
    if not scanned:
        return sources, errors
    try:
        listed = {Path(x[9:]) for x in names(git(root, "worktree", "list", "--porcelain", "-z")) if x.startswith("worktree ")}
    except (OSError, subprocess.CalledProcessError):
        return sources, errors
    gone = {"lavoro:" + str(base) for base in scanned if not base.is_dir() and base not in listed}
    if not gone:
        return sources, errors
    excluded["worktree rimosso durante la scansione"] += len(gone)
    return ({k: v for k, v in sources.items() if k[0] not in gone}, [e for e in errors if e[0] not in gone])


class Blobs:
    def __init__(self, root):
        self.proc = subprocess.Popen(
            ["git", "-C", str(root), "cat-file", "--batch"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
        )

    def read(self, src):
        if src.local:
            with os.fdopen(
                os.open(src.base / src.path, os.O_RDONLY | os.O_NOFOLLOW), "rb"
            ) as f:
                info = os.fstat(f.fileno())
                if (
                    not stat.S_ISREG(info.st_mode)
                    or file_source(src.base, src.path, src.scope).stamp != src.stamp
                ):
                    raise OSError("fonte cambiata durante la scansione")
                data = f.read(src.size + 1)
                after = os.fstat(f.fileno())
                if after.st_ctime_ns != info.st_ctime_ns or len(data) != src.size:
                    raise OSError("fonte cambiata durante la lettura")
                return data
        self.proc.stdin.write(src.stamp.encode() + b"\n")
        self.proc.stdin.flush()
        oid, kind, size = self.proc.stdout.readline().split()
        if oid.decode() != src.stamp or kind != b"blob":
            raise ValueError("oggetto Git incoerente")
        data = self.proc.stdout.read(int(size))
        if self.proc.stdout.read(1) != b"\n":
            raise ValueError("oggetto Git incompleto")
        return data

    def close(self):
        self.proc.stdin.close()
        self.proc.stdout.close()
        self.proc.wait()


def excerpts(path, body):
    """Keep the entire searchable text, bounded fragments, and original source line locators."""
    block = []
    size = 0
    start = 1
    title = Path(path).name
    for number, line in enumerate(body.splitlines(), 1):
        heading = line.startswith(("# ", "## ", "### ", "#### ", "##### "))
        if block and (heading or size + len(line) > 4800):
            yield start, title, "\n".join(block)
            block = []
            size = 0
            start = number
        if heading:
            title = line.strip("# ").strip()[:240]
        if len(line) > 16000:
            for pos in range(0, len(line), 12000):
                yield number, title, line[pos : pos + 12000]
            start = number + 1
        else:
            block.append(line)
            size += len(line) + 1
    if block:
        yield start, title, "\n".join(block)


def classify(src):
    if src.mode:
        return src.mode
    ext = Path(src.path).suffix.lower()
    if ext not in TEXT and Path(src.path).name not in {"LICENSE", "README", "Makefile"}:
        return "allegato"
    if src.size > MAX_TEXT and not re.search(
        r"/registr(?:y|ies)/|/ledger/|_current\.", src.path
    ):
        return "dati voluminosi"
    return "testo"


SCHEMA = """
CREATE TABLE IF NOT EXISTS src(id INTEGER PRIMARY KEY,scope TEXT,path TEXT, stamp TEXT,bytes INT,base TEXT, mode TEXT, UNIQUE(scope,path));
CREATE TABLE IF NOT EXISTS part(id INTEGER PRIMARY KEY,src INT REFERENCES src(id) ON DELETE CASCADE, line INT,title TEXT);
CREATE INDEX IF NOT EXISTS part_src ON part(src);
CREATE VIRTUAL TABLE IF NOT EXISTS search USING fts5(content, tokenize='unicode61');
CREATE TABLE IF NOT EXISTS ref(src INT REFERENCES src(id) ON DELETE CASCADE,key TEXT,firstline INT,PRIMARY KEY(src,key)) WITHOUT ROWID;
CREATE INDEX IF NOT EXISTS ref_key ON ref(key);
CREATE TABLE IF NOT EXISTS directed(src INT REFERENCES src(id) ON DELETE CASCADE,line INT,subject TEXT,predicate TEXT,object TEXT,qualifiers TEXT);
CREATE INDEX IF NOT EXISTS directed_src ON directed(src);
CREATE TABLE IF NOT EXISTS change_log(seq INTEGER PRIMARY KEY,seen TEXT DEFAULT CURRENT_TIMESTAMP,scope TEXT,path TEXT,before_stamp TEXT,after_stamp TEXT);
CREATE INDEX IF NOT EXISTS change_source ON change_log(scope,path,seen);
CREATE TABLE IF NOT EXISTS state(k TEXT PRIMARY KEY,v TEXT);
"""


def update(db, root, rev, extra):
    sha, sources, errors, excluded = inventory(root, rev, extra)
    blobs = Blobs(root)
    db.execute("PRAGMA foreign_keys=ON")
    old = {
        (scope, p): (i, stamp, mode)
        for i, scope, p, stamp, mode in db.execute(
            "select id,scope,path,stamp,mode from src"
        )
    }
    old_parser = not db.execute(
        "select 1 from state where k='parser' and v='3'"
    ).fetchone()
    delta = Counter()

    def remove(i):
        db.execute(
            "delete from search where rowid in (select id from part where src=?)", (i,)
        )
        db.execute("delete from src where id=?", (i,))

    try:
        for ident, src in sources.items():
            prior = old.pop(ident, None)
            reparse = (
                old_parser
                and prior
                and prior[2] == "testo"
                and Path(src.path).suffix.lower() in {".csv", ".tsv", ".json", ".jsonl"}
            )
            if (
                prior
                and prior[1] == src.stamp
                and prior[2] != "inaccessibile"
                and not reparse
            ):
                continue
            mode = classify(src)
            body = ""
            if mode == "testo":
                try:
                    data = blobs.read(src)
                    if b"\0" in data[:2048]:
                        mode = "allegato"
                    else:
                        body = data.decode("utf-8-sig")
                except UnicodeDecodeError:
                    mode = "codifica da verificare"
                except (OSError, ValueError) as exc:
                    mode = "inaccessibile"
                    errors.append((src.scope, src.path, str(exc)))
            if not prior or prior[1] != src.stamp:
                db.execute(
                    "insert into change_log(scope,path,before_stamp,after_stamp) values(?,?,?,?)",
                    (*ident, prior[1] if prior else None, src.stamp),
                )
            if prior:
                remove(prior[0])
            idx = db.execute(
                "insert into src(id,scope,path,stamp,bytes,base,mode) values(?,?,?,?,?,?,?)",
                (
                    prior[0] if prior else None,
                    src.scope,
                    src.path,
                    src.stamp,
                    src.size,
                    str(src.base),
                    mode,
                ),
            ).lastrowid
            refs = {k: 1 for k in keys(src.path)}
            for line, title, txt in excerpts(src.path, body):
                part = db.execute(
                    "insert into part(src,line,title) values(?,?,?)", (idx, line, title)
                ).lastrowid
                db.execute("insert into search(rowid,content) values(?,?)", (part, txt))
                for k in keys(txt):
                    refs.setdefault(k, line)
            db.executemany(
                "insert into ref values(?,?,?)",
                ((idx, k, line) for k, line in refs.items()),
            )
            try:
                for edge in declared_relations(src.path, body):
                    db.execute("insert into directed values(?,?,?,?,?,?)", (idx, *edge))
                    line, _, _, _, qualifications = edge
                    pmids = json.loads(qualifications).get("source_pmid", "")
                    for number in re.findall(r"\b\d{6,9}\b", pmids):
                        db.execute(
                            "insert or ignore into ref values(?,?,?)",
                            (idx, "PMID:" + number, line),
                        )
            except csv.Error as exc:
                errors.append((src.scope, src.path, str(exc)))
            delta[
                "reindicizzate" if reparse else ("riviste" if prior else "aggiunte")
            ] += 1
        # Incomplete discovery must not convert a missing mount into a deletion.
        if not errors:
            for ident, (i, stamp, mode) in old.items():
                db.execute(
                    "insert into change_log(scope,path,before_stamp) values(?,?,?)",
                    (*ident, stamp),
                )
                remove(i)
                delta["ritirate"] += 1
        db.execute("insert or replace into state values('revision',?)", (sha,))
        db.execute("insert or replace into state values('parser','3')")
        db.commit()
    finally:
        blobs.close()
    return sha, dict(delta), errors, dict(excluded)
