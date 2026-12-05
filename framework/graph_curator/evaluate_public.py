"""Compare the emitted graph and every per-compound answer to the source TSV."""

import csv
import json
import re
import statistics


def evaluate(out, data, iteration):
    with (data / f"snapshot_{iteration}.tsv").open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    def key(r):
        return (r["scenario"], r["goal"], r["compound"])

    reference = {key(r): r for r in rows}
    if len(reference) != len(rows):
        raise ValueError("Duplicate ranking entry")
    raw = (out / "atlante-wwox.html").read_bytes()
    match = re.search(
        rb'<script id="graph-data" type="application/json">(.*?)</script>', raw, re.S
    )
    if not match:
        raise ValueError("Missing scientific graph payload")
    graph = json.loads(match[1])
    ranks = {
        key(n["details"]): n["details"]
        for n in graph["nodes"].values()
        if n["kind"] == "private working rank"
    }
    if set(reference) != set(ranks):
        raise ValueError("Graph differs from the source ranking census")

    def verify(row, expected):
        if any(str(row.get(k)) != v for k, v in expected.items()):
            raise ValueError(
                "Ranking entry disagrees with its source: " + expected["compound"]
            )

    for k, original in reference.items():
        verify(ranks[k], original)
    index = json.loads((out / "indice.json").read_bytes())
    seen = set()
    sizes = []
    brief_sizes = []
    with_dossier = 0
    checked_dossiers = {}
    cited_pmids = set()
    for entry in index["compounds"]:
        raw_card = (out / entry["record"]).read_bytes()
        card = json.loads(raw_card)
        if card["revision"] != graph["commit"] or card["iteration"] != iteration:
            raise ValueError("Compound from a different atlas edition")
        sizes.append(len(raw_card))
        brief_raw = (out / "sintesi" / entry["record"].split("/")[-1]).read_bytes()
        brief = json.loads(brief_raw)
        if (
            brief["revision"] != card["revision"]
            or brief["full_record"] != entry["record"]
        ):
            raise ValueError("Invalid compact card revision or record")
        for goal in ("crisi", "sviluppo"):
            for field in ("rank", "score", "qualified", "barrier", "decision"):
                if (
                    brief["goals"][goal][field]
                    != reference["base", goal, entry["compound"]][field]
                ):
                    raise ValueError("Compact answer differs from source register")
        brief_sizes.append(len(brief_raw))
        with_dossier += bool(card.get("dossiers"))
        if not (out / entry["record"]).with_suffix(".html").is_file():
            raise ValueError("Missing human-readable compound card")
        for link in card["dossiers"]:
            record = link["record"]
            if record not in checked_dossiers:
                dossier = json.loads((out / record).read_bytes())
                if (
                    dossier["revision"] != graph["commit"]
                    or link["path"] != dossier["path"]
                ):
                    raise ValueError(
                        "Dossier differs from its declared path or revision"
                    )
                checked_dossiers[record] = dossier["source_indexed"]
                for citation in dossier["references"]:
                    if (
                        "evidence" in citation
                        and not (out / citation["evidence"]).is_file()
                    ):
                        raise ValueError(
                            "Missing evidence card for " + citation["pmid"]
                        )
                    cited_pmids.add(citation["pmid"])
        for goal, row in card["goals"].items():
            k = "base", goal, entry["compound"]
            if k in seen:
                raise ValueError("Duplicate compound-goal answer")
            verify(row, reference[k])
            seen.add(k)
    if seen != set(k for k in reference if k[0] == "base"):
        raise ValueError("Incomplete compound-goal answers")
    return dict(
        revision=graph["commit"],
        round=iteration,
        source_rows=len(rows),
        verified_graph_rows=len(ranks),
        verified_base_answers=len(seen),
        compounds=len(sizes),
        with_catalogued_dossier=with_dossier,
        linked_dossiers=len(checked_dossiers),
        indexed_linked_dossiers=sum(checked_dossiers.values()),
        distinct_cited_pmids=len(cited_pmids),
        median_brief_bytes=statistics.median_low(brief_sizes),
        median_answer_bytes=statistics.median_low(sizes),
        whole_map_html_bytes=len(raw),
        orientation_bytes=(out / "orientamento.json").stat().st_size,
    )
