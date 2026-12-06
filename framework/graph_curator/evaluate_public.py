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
    checked_scenarios = set()
    cited_pmids = set()
    for entry in index["compounds"]:
        raw_card = (out / entry["record"]).read_bytes()
        card = json.loads(raw_card)
        if card["revision"] != graph["commit"] or card["iteration"] != iteration:
            raise ValueError("Compound from a different atlas edition")
        scenarios = json.loads(
            (out / "scenari" / entry["record"].split("/")[-1]).read_bytes()
        )
        if scenarios["revision"] != card["revision"]:
            raise ValueError("Scenario record from a different source edition")
        for scenario, scenario_goals in scenarios["scenarios"].items():
            for goal, scores in scenario_goals.items():
                k = (scenario, goal, entry["compound"])
                original = reference[k]
                for field in (
                    "rank",
                    "score",
                    "low",
                    "high",
                    "qualified",
                    "specificita",
                    "funzione",
                    "copertura",
                    "esposizione",
                    "sicurezza",
                    "fattibilita",
                ):
                    if scores[field] != original[field]:
                        raise ValueError(
                            "The sensitivity record differs from the source register"
                        )
                checked_scenarios.add(k)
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
    if checked_scenarios != set(reference):
        raise ValueError("Incomplete scenario comparison")
    history = json.loads((out / "storia/fonti.json").read_bytes())["rounds"]
    expected_observations = sum(source["base_rows"] for source in history.values())
    observed = 0
    for record in json.loads((out / "storia/indice.json").read_bytes())[
        "compounds"
    ].values():
        card = json.loads((out / record).read_bytes())
        for periods in card["goals"].values():
            last = 0
            for start, end, *_ in periods:
                if (
                    not (last < start <= end)
                    or str(start) not in history
                    or str(end) not in history
                ):
                    raise ValueError("Overlapping or out-of-bounds ranking history")
                observed += end - start + 1
                last = end
    if observed != expected_observations:
        raise ValueError("Historical answer coverage differs from the archived rounds")
    paper_count = 0
    locator_total = 0
    for paper in (
        n
        for n in graph["nodes"].values()
        if n["kind"] == "paper evidence" and re.fullmatch(r"PMID:\d{6,9}", n["id"])
    ):
        document = json.loads(
            (out / "fonti" / (paper["id"].replace(":", "") + ".json")).read_bytes()
        )
        full = json.loads((out / document["all_locators"]).read_bytes())
        if (
            full["revision"] != graph["commit"]
            or not (out / document["page"]).is_file()
        ):
            raise ValueError("Paper view from a different edition")
        counts = document["locator_counts"]["reading_status"]
        if len(full["locators"]) != document["locators_total"] or sum(
            counts.values()
        ) != len(full["locators"]):
            raise ValueError("Missing or duplicated locator in the paper view")
        paper_count += 1
        locator_total += len(full["locators"])
    return dict(
        revision=graph["commit"],
        round=iteration,
        source_rows=len(rows),
        verified_graph_rows=len(ranks),
        verified_scenario_answers=len(checked_scenarios),
        verified_base_answers=len(seen),
        compounds=len(sizes),
        with_catalogued_dossier=with_dossier,
        indexed_paper_cards=paper_count,
        published_paper_locators=locator_total,
        archived_rounds=len(history),
        historical_base_rows=observed,
        linked_dossiers=len(checked_dossiers),
        indexed_linked_dossiers=sum(checked_dossiers.values()),
        distinct_cited_pmids=len(cited_pmids),
        median_brief_bytes=statistics.median_low(brief_sizes),
        median_answer_bytes=statistics.median_low(sizes),
        whole_map_html_bytes=len(raw),
        orientation_bytes=(out / "orientamento.json").stat().st_size,
    )
