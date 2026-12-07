"""Export the scientific index of the laboratory for the public atlas.

The publication contains the numeric ranking, the declared associations, and
bibliographic pointers. Full texts, private coordination and machine paths
are never inputs to the website builder.
"""

import argparse
import csv
import hashlib
import io
import json
import re
import sqlite3
from pathlib import Path

from portal import atomic
from evaluation_log import public_runs
from rank_history import collect as collect_history

DATA = Path("disease-models/wwox/research/scientific_atlas")
LOOP = Path("files/coordination/adv-codex-loop")
DECISION = re.compile(
    r"files/coordination/adv-codex-loop/wooree_sab_[A-Za-z0-9_]+/DECISIONE\.md"
)
MDT = re.compile(
    r"files/coordination/adv-codex-loop/mdt_[0-9]{8}/MDT_[0-9]{2}[a-z]?_[\w.-]+\.md"
)
PAPER = re.compile(r"(?:PMID|PMC|GSE)[_-]?\d{4,9}", re.I)
PAPER_DIRS = {
    "fulltext",
    "figures",
    "figure_renders",
    "supplement",
    "supplements",
    "page_renders",
    "deepening_downloads",
    "geo",
}
RANK_FIELDS = "scenario goal rank compound score raw low high specificita funzione copertura esposizione sicurezza fattibilita category fit barrier advancement decision qualified qualification_basis".split()
BIB_ID = re.compile(
    r"(?:PMID:\d{6,9}|PMC\d{4,10}|GSE\d{4,10}|MDT-\d{1,6}|(?:MONDO|GO|HP):\d{7}|HGNC:\d{1,7})\Z"
)


def checked_tsv(path, fields):
    raw = path.read_bytes()
    reader = csv.DictReader(io.StringIO(raw.decode()), delimiter="\t")
    if reader.fieldnames != fields or not list(reader):
        raise ValueError("Unexpected or empty table: " + path.name)
    return raw


RANK_TEXT_FIELDS = ("category", "fit", "barrier", "advancement", "decision", "qualification_basis")
RANK_ENGLISH = "rank_notes_en.json"


def english_ranking(raw, directory):
    """Project reviewed English wording onto an immutable source snapshot."""
    path = directory / RANK_ENGLISH
    if not path.is_file():
        return raw
    translations = json.loads(path.read_text(encoding="utf-8"))
    output = io.StringIO()
    writer = csv.DictWriter(output, RANK_FIELDS, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    for row in csv.DictReader(io.StringIO(raw.decode()), delimiter="\t"):
        for field in RANK_TEXT_FIELDS:
            digest = hashlib.sha256(row[field].encode()).hexdigest()
            row[field] = translations[field].get(digest, row[field])
        writer.writerow(row)
    return output.getvalue().encode()


def english_laboratory_note(note, translations):
    """Use reviewed English text for the exact published source passage."""
    title, separator, body = note.partition("\n")
    title = translations.get(hashlib.sha256(title.encode()).hexdigest(), title)
    body = translations.get(hashlib.sha256(body.encode()).hexdigest(), body)
    return title + separator + body


def export(root, output):
    translations_file = output / "laboratory_notes_en.json"
    laboratory_translations = (
        json.loads(translations_file.read_text(encoding="utf-8"))
        if translations_file.is_file()
        else {}
    )
    bundles = sorted((root / LOOP).glob("wooree_sab_ranking_dinamico_*"), reverse=True)
    for bundle in bundles:
        rounds = [
            int(m[1])
            for p in bundle.glob("snapshot_*.tsv")
            if (m := re.fullmatch(r"snapshot_(\d+)\.tsv", p.name))
        ]
        if rounds:
            break
    else:
        raise ValueError("No ranking snapshot")
    n = max(rounds)
    ranking = bundle / f"snapshot_{n}.tsv"
    catalogue = bundle / f"catalogo_{n}.tsv"
    scores = english_ranking(checked_tsv(ranking, RANK_FIELDS), output)
    associations = checked_tsv(
        catalogue, ["origine", "file", "composto iniziale associato", "stato indice"]
    )
    for row in csv.DictReader(io.StringIO(associations.decode()), delimiter="\t"):
        path = row["file"]
        if ".." in Path(path).parts or not (
            path.startswith("disease-models/wwox/") or DECISION.fullmatch(path)
        ):
            raise ValueError("Unexpected source in the ranking catalogue")
    dbpath = root / "files/graph-curation/output/catalog.sqlite"
    records = []
    with sqlite3.connect(dbpath.resolve().as_uri() + "?mode=ro", uri=True) as db:
        db.execute("begin")
        for i, path, mode in db.execute(
            "select id,path,mode from src where scope='laboratorio' order by path"
        ):
            parts = Path(path).parts
            if DECISION.fullmatch(path) or MDT.fullmatch(path):
                label = path
                group = "SCI_CODEX" if DECISION.fullmatch(path) else "ADV"
            elif (
                len(parts) >= 3
                and parts[0] == "files"
                and parts[1] in PAPER_DIRS
                and (match := PAPER.search(path))
            ):
                # Index scientific attachments by accession without distributing filenames or the papers.
                label = (
                    match[0].upper().replace("_", "").replace("-", "")
                    + "/"
                    + parts[1]
                    + "/"
                    + str(i)
                )
                group = "bibliografia"
            else:
                continue
            refs = [
                key
                for (key,) in db.execute(
                    "select key from ref where src=? order by key", (i,)
                )
                if BIB_ID.fullmatch(key)
            ]
            note = ""
            version = ""
            if group == "SCI_CODEX" or (group == "ADV" and "Nota_critica" in path):
                body = (root / path).read_bytes()
                version = hashlib.sha256(body).hexdigest()
                document = body.decode()
                paragraphs = [
                    p.strip() for p in re.split(r"\n\s*\n", document) if p.strip()
                ]
                if paragraphs:
                    note = paragraphs[0].strip("# ") + "\n"
                    if len(paragraphs) > 1 and not paragraphs[1].startswith(("#", "|")):
                        note += paragraphs[1]
                    note = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", note).replace(
                        "**", ""
                    )
                    note = note[:1300].strip()
            note = english_laboratory_note(note, laboratory_translations)
            records.append([group, label, mode, refs, note, version])
        from shared_annotations import exportable

        annotations_file = output / "annotations_en.json"
        annotation_translations = (
            json.loads(annotations_file.read_text(encoding="utf-8"))
            if annotations_file.is_file()
            else {}
        )
        annotations = exportable(root, db, annotation_translations)
    output.mkdir(parents=True, exist_ok=True)
    for name, raw in ((ranking.name, scores), (catalogue.name, associations)):
        atomic(output / name, raw)
    history = collect_history(bundle, rounds)
    atomic(
        output / "rank_history.json",
        (
            json.dumps(history, ensure_ascii=False, separators=(",", ":")) + "\n"
        ).encode(),
    )
    atomic(
        output / "laboratory.jsonl",
        "".join(
            json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n"
            for r in records
        ).encode(),
    )
    atomic(
        output / "annotations.jsonl",
        "".join(
            json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n"
            for r in annotations
        ).encode(),
    )
    atomic(
        output / "evaluations.json",
        (
            json.dumps(public_runs(dbpath.parent), ensure_ascii=False, indent=2) + "\n"
        ).encode(),
    )
    return len(records)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("laboratory", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    print(export(a.laboratory.resolve(), a.output), "scientific catalogue records")
