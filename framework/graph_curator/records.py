"""Read explicitly directed tables. Preserve source terminology, qualifiers and row location."""

import csv
import io
import json
from pathlib import Path


LAYOUTS = (
    ("subject", "relation", "object"),
    ("subject", "predicate", "object"),
    ("source_node", "edge_type", "target_node"),
    ("source", "interaction", "target"),
    ("source", "relation", "target"),
    ("source", "sign", "target"),
)


def declared_relations(relpath, body):
    ext = Path(relpath).suffix.lower()
    if ext not in (".tsv", ".csv") or not body:
        return
    reader = csv.DictReader(io.StringIO(body), delimiter="\t" if ext == ".tsv" else ",")
    names = set(reader.fieldnames or [])
    layout = next((layout for layout in LAYOUTS if set(layout) <= names), None)
    if layout is None:
        return
    for row in reader:
        subject, predicate, target = [(row.get(k) or "").strip() for k in layout]
        if not all((subject, predicate, target)):
            continue
        qualifiers = {
            key: value
            for key, value in row.items()
            if key and value and key not in layout
        }
        yield (
            reader.line_num,
            subject,
            predicate,
            target,
            json.dumps(qualifiers, ensure_ascii=False),
        )
