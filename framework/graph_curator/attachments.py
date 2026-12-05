"""Searchable layers for selected attachments; the original always stays addressable."""

import gzip
import shutil
import subprocess
import tempfile
import time
import zipfile
from pathlib import Path
from xml.etree import ElementTree

from catalog import Blobs, Source, excerpts, keys

FORMATS = {".pdf", ".docx", ".xlsx", ".zip", ".pptx", ".gz"}
LIMIT = 12 * 1024 * 1024


def extract(path, ext):
    if ext == ".gz":
        with gzip.open(path, "rb") as stream:
            raw = stream.read(LIMIT + 1)
        if len(raw) > LIMIT:
            return "dati voluminosi", ""
        if b"\x00" in raw[:2048]:
            return "archivio binario", ""
        try:
            return "testo estratto", raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            return "codifica da verificare", ""
    if ext == ".pdf":
        if not shutil.which("pdftotext"):
            return "estrattore assente", ""
        with tempfile.TemporaryFile() as result:
            subprocess.run(
                ["pdftotext", "-layout", str(path), "-"],
                stdout=result,
                stderr=subprocess.DEVNULL,
                timeout=25,
                check=True,
            )
            if result.tell() > LIMIT:
                return "dati voluminosi", ""
            result.seek(0)
            text = result.read().decode("utf-8", "replace")
        return (
            ("testo estratto", text) if text.strip() else ("immagine senza testo", "")
        )
    with zipfile.ZipFile(path) as book:
        if ext == ".zip":
            return "indice archivio", "\n".join(
                entry.filename for entry in book.infolist()
            )
        members = []
        for item in book.infolist():
            name = item.filename
            if (
                (
                    ext == ".docx"
                    and name.startswith("word/")
                    and name.endswith(".xml")
                    and any(
                        k in name
                        for k in (
                            "document.xml",
                            "footnotes",
                            "endnotes",
                            "header",
                            "footer",
                        )
                    )
                )
                or (
                    ext == ".pptx"
                    and name.startswith("ppt/slides/slide")
                    and name.endswith(".xml")
                )
                or (
                    ext == ".xlsx"
                    and (
                        name in {"xl/workbook.xml", "xl/sharedStrings.xml"}
                        or name.startswith("xl/worksheets/sheet")
                        and name.endswith(".xml")
                    )
                )
            ):
                members.append(item)
        if sum(x.file_size for x in members) > LIMIT:
            return "dati voluminosi", ""
        rows = []
        for item in members:
            root = ElementTree.fromstring(book.read(item))
            rows.append(item.filename)
            for el in root.iter():
                tag = el.tag.rsplit("}", 1)[-1]
                if tag == "sheet":
                    rows.append(el.get("name", ""))
                elif tag in {"t", "v", "f"} and el.text:
                    rows.append(el.text)
        return ("testo estratto", "\n".join(rows)) if members else ("allegato", "")


def enrich(db, root, seconds):
    until = time.monotonic() + seconds
    tasks = db.execute(
        "select id,scope,path,stamp,bytes,base from src where mode='allegato' order by bytes,id"
    ).fetchall()
    done = 0
    blobs = Blobs(root)
    try:
        for idx, scope, rel, stamp, size, base in tasks:
            if time.monotonic() >= until:
                break
            ext = Path(rel).suffix.lower()
            if ext not in FORMATS:
                continue
            try:
                src = Source(
                    scope, rel, stamp, size, Path(base), local=scope != "integrato"
                )
                if size > 100 * 1024 * 1024:
                    mode, body = "dati voluminosi", ""
                else:
                    with tempfile.NamedTemporaryFile(suffix=ext) as f:
                        f.write(blobs.read(src))
                        f.flush()
                        mode, body = extract(Path(f.name), ext)
                if mode == "allegato":
                    mode = "formato senza estratto"
            except (
                OSError,
                ValueError,
                EOFError,
                zipfile.BadZipFile,
                ElementTree.ParseError,
                subprocess.SubprocessError,
                RuntimeError,
            ):
                mode, body = "estrazione da verificare", ""
            for line, title, txt in excerpts(rel, body):
                part = db.execute(
                    "insert into part(src,line,title) values(?,?,?)", (idx, line, title)
                ).lastrowid
                db.execute("insert into search(rowid,content) values(?,?)", (part, txt))
                db.executemany(
                    "insert or ignore into ref values(?,?,?)",
                    ((idx, k, line) for k in set(keys(txt))),
                )
            db.execute("update src set mode=? where id=?", (mode, idx))
            done += 1
        db.commit()
    finally:
        blobs.close()
    return done
