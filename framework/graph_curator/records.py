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
QUALIFIERS = (
    "status",
    "sign",
    "direction_status",
    "system",
    "system_id",
    "genotype",
    "stage",
    "tissue_or_cell",
    "source_state",
    "target_readout",
    "endpoint",
    "time",
    "context",
    "source_pmid",
    "source_id",
    "locator",
    "evidence_ids",
    "counter_evidence_ids",
    "depth",
    "limit",
    "note",
    "reason",
    "premise_switch",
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
        qualifiers = {k: row[k] for k in QUALIFIERS if row.get(k)}
        if "source" not in layout and row.get("source"):
            qualifiers["source"] = row["source"]
        yield (
            reader.line_num,
            subject,
            predicate,
            target,
            json.dumps(qualifiers, ensure_ascii=False),
        )
