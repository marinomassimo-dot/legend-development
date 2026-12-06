"""Project the measured outcomes of atlas evaluations into a public progress report."""

import html
import json
import re
import statistics


def reading_trials(path, compound):
    if not path.is_file():
        return {}
    raw = json.loads(path.read_text())
    if raw.get("compound") != compound or not raw.get("eligible"):
        return {}
    safe = {}
    for mode in ("registro", "atlante", "sintesi"):
        trial = raw.get("trials", {}).get(mode)
        if trial:
            usage = trial["usage"]
            safe[mode] = {
                "correct": int(trial["correct"]),
                "possible": int(trial["possible"]),
                "seconds": float(trial["seconds"]),
                "bytes": int(trial["material_bytes"]),
                "input_tokens": int(usage["input_tokens"]),
                "cached_input_tokens": int(usage.get("cached_input_tokens", 0)),
                "output_tokens": int(usage["output_tokens"]),
            }
    return {"revision": raw["revision"], "results": safe} if safe else {}


def public_runs(output):
    rows = []
    for path in sorted(output.glob("evaluations-*/hour-*.json")):
        if not re.fullmatch(r"evaluations-\d{8}", path.parent.name) or not re.fullmatch(
            r"hour-\d{2}\.json", path.name
        ):
            continue
        raw = json.loads(path.read_text())
        check = raw.get("evaluation", {})
        review = raw.get("review", {})
        # Include observed metrics. The full private review stays in the local audit log.
        rows.append(
            dict(
                hour=int(raw["slot"]),
                started=raw["started"],
                finished=raw["finished"],
                compound=raw["compound"],
                question=raw["focus"],
                checked_score=bool(check.get("score_and_barrier_verified")),
                checked_absence=bool(check.get("explicit_absence_verified")),
                answer_bytes=check.get("answer_bytes"),
                reading_comparison=reading_trials(
                    path.with_name(path.name.replace("hour-", "comparison-")),
                    raw["compound"],
                ),
                revision=check.get("published_revision"),
                examined=review.get("examined", 0),
                supported_links=review.get("supported_links", 0),
                complete=not bool(raw.get("issues")),
            )
        )
    return rows


def report_totals(rows):
    if not rows:
        return ""
    # An overnight review spans midnight; identify its series by its slot sequence.
    start = next((i for i in range(len(rows) - 1, -1, -1) if rows[i]["hour"] == 1), 0)
    batch = rows[start:]
    completed = sum(r["complete"] for r in batch)
    examined = sum(r["examined"] for r in batch)
    anchored = sum(r["supported_links"] for r in batch)
    text = f"<h2>Review round summary</h2><p>{completed} of {len(batch)} reviews completed. The curator reviewed {examined} excerpts and recorded {anchored} links supported by the text.</p>"
    comparable = [
        r["reading_comparison"]["results"]
        for r in batch
        if {"registro", "atlante", "sintesi"}.issubset(
            r.get("reading_comparison", {}).get("results", {})
        )
    ]
    if not comparable:
        return text
    formulas = (
        ("registro", "Filtered register"),
        ("atlante", "Full record"),
        ("sintesi", "Summary"),
    )
    lines = []
    for mode, label in formulas:
        trials = [r[mode] for r in comparable]
        correct = sum(r["correct"] for r in trials)
        total = sum(r["possible"] for r in trials)
        tokens = round(statistics.median(r["input_tokens"] for r in trials))
        secs = statistics.median(r["seconds"] for r in trials)
        lines.append(
            f"<li>{label} · {correct}/{total} exact fields · {tokens} median input tokens · {secs:.1f} s median</li>"
        )
    return (
        text
        + f"<p>Comparison on the same questions across {len(comparable)} compounds in all three formats. "
        "The comparison measures recovery of eight fields after the sources were found. "
        "The scientist’s navigation time remains to be measured.</p><ul>"
        + "".join(lines)
        + "</ul>"
    )


def render(rows, benchmark, links):
    e = html.escape
    measured = (
        f"<p>The check for round {int(benchmark['round'])} compared "
        f"{int(benchmark['verified_graph_rows'])} graph rows with the source rankings, "
        f"including {int(benchmark['verified_base_answers'])} base assessments for {int(benchmark['compounds'])} compounds. "
        f"The median compound record size is {int(benchmark['median_answer_bytes'])} bytes. "
        '<a href="benchmark.json">Reproducible results</a>.</p>'
    )
    annotated = ""
    if links:
        entries = []
        for link in links:
            label = f"{link['subject']} · {link['relation']} · {link['object']}"
            entries.append(
                '<li><a href="'
                + e(link["record"])
                + '">'
                + e(label)
                + "</a><br><small>"
                + e(link["source"])
                + "</small></li>"
            )
        annotated = (
            "<details><summary>Curator relationships with verifiable sources ("
            + str(len(entries))
            + ")</summary><ul>"
            + "".join(entries)
            + "</ul></details>"
        )
    items = []
    for r in reversed(rows):
        outcome = (
            "Score and barrier verified for both goals"
            if r["checked_score"]
            else "Absence from the rankings verified"
            if r["checked_absence"]
            else "Site verification pending"
        )
        comparison = r.get("reading_comparison", {}).get("results", {})
        test = ""
        if comparison:
            formats = {
                "registro": "Filtered register",
                "atlante": "Full record",
                "sintesi": "Summary",
            }
            cases = []
            for mode, result in comparison.items():
                cases.append(
                    f"<tr><th>{formats[mode]}</th><td>{int(result['correct'])}/{int(result['possible'])}</td>"
                    f"<td>{int(result['input_tokens'])} ({int(result['cached_input_tokens'])})</td>"
                    f"<td>{int(result['output_tokens'])}</td><td>{float(result['seconds']):.1f} s</td></tr>"
                )
            test = (
                "<details><summary>Reading comparison with the same model</summary><p>The comparison begins with the documents already identified. "
                "Eight fields are checked against the source. Token counts include session context. "
                'Time includes startup.</p><div style="overflow:auto"><table><thead><tr><th>Format</th><th>Exact fields</th>'
                "<th>Input tokens (cached)</th><th>Output tokens</th><th>Time</th></tr></thead><tbody>"
                + "".join(cases)
                + "</tbody></table></div></details>"
            )
        items.append(
            "<article><h2>"
            + e(str(r["hour"]) + ". " + r["compound"])
            + "</h2><small>"
            + e(r["finished"][:16].replace("T", " ") + " UTC")
            + "</small><p>"
            + e(r["question"])
            + "</p><p>"
            + e(outcome)
            + ". "
            + str(int(r["examined"]))
            + " excerpts reviewed, "
            + str(int(r["supported_links"]))
            + " relationships supported by the text.</p>"
            + test
            + "</article>"
        )
    return (
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Curator reviews · LEGEND</title>'
        "<style>body{max-width:800px;margin:2rem auto;padding:0 1rem;background:#f6f7f3;color:#163d33;font:17px/1.55 system-ui}a{color:#125a46}h1,h2{font-family:Georgia,serif}article{border-top:1px solid #b9c8be;padding:.5rem 0}small{color:#506459}</style>"
        '<a href="./">Back to the atlas</a><h1>Curator reviews</h1><p>'
        + str(len(rows))
        + " reviews recorded. Each review follows a scientific question to its source and documents relationships supported by the text.</p>"
        + report_totals(rows)
        + measured
        + annotated
        + "".join(items)
        + '<p><a href="verifiche.json">Review data</a></p></html>'
    )
