"""Accessible, standalone compound view of the two priorities and their documentary sources."""

from html import escape
from urllib.parse import quote

from map_assets import credit_line, locator_page


def decision_link(row):
    e = escape
    evidence = row.get("decision_evidence") or {"outcome": row["decision"]}
    source = evidence.get("source", {})
    locator = source.get("locator")
    if locator:
        href = "../" + locator_page(locator)
    else:
        href = source.get("url") or "../" + row["record"]
    status = {
        "available": "Data available",
        "partial": "Partial evidence",
        "unavailable": "Decisive data unavailable",
    }.get(evidence.get("availability"), "Availability not recorded")
    outcome = evidence.get("outcome") or "No decision-changing result is specified."
    note = evidence.get("note") or "No exact evidence link is recorded here."
    return (
        '<div class="decision-evidence"><a href="' + e(href) + '">What evidence would change the decision?</a>'
        '<p><strong>' + e(status) + '</strong> · ' + e(note) + '</p><p>' + e(outcome) + '</p></div>'
    )


def related_section(research):
    if not research:
        return ""
    e = escape
    parts = ['<section id="related"><h2>Related analyses and limits</h2>',
             '<p>These links describe related research questions. They do not establish an effect on the score.</p>']
    summary = research["research_context"]
    shared = summary["shared_inputs"]
    if summary.get("findings_with_inputs"):
        parts.append(f'<p>Input identifiers are available for {summary["findings_with_inputs"]} '
                     f'of {summary["finding_count"]} findings. '
                     f'Distinct identifiers recorded here: {summary["declared_input_count"]}.</p>')
    if summary.get("findings_without_inputs"):
        parts.append(f'<p>Inputs undeclared for {summary["findings_without_inputs"]} findings. '
                     'Sample overlap remains unknown for these records.</p>')
    if shared:
        parts.append('<p><strong>Several records use the same material.</strong> '
                     + e(", ".join(shared)) + '. Count biological replication separately.</p>')
    for key, names in research.get("also_used_for", {}).items():
        parts.append(f'<p>{e(key)} also used for {e(", ".join(names))}.</p>')
    for item in research["related_findings"]:
        parts.append(
            f'<details><summary>{e(item["epistemic_status"])} · {e(item["endpoint"])}</summary>'
            f'<p>{e(credit_line(item))}</p>'
            + ('' if item.get("evidence_sets") else '<p>Inputs not declared.</p>')
            + f'<p>{e(item["context"])}</p>'
            f'<p>{e(item["finding"])}</p><p><strong>Limits</strong> · {e(item["evidence_scope"])}</p>'
            f'<a href="{e(item["source"])}">Source</a> · '
            f'<a href="../{e(item["record"])}">Map</a></details>'
        )
    return "".join(parts) + "</section>"


def compound_page(
    compound, goals, dossiers, bibliography, iteration, history=None, scenarios=None, research=None
):
    e = escape
    panels = []
    for key, label in (("crisi", "Post-spasm epilepsy"), ("sviluppo", "Development")):
        if key not in goals:
            continue
        row = goals[key]
        fields = (
            ("Main limitation", row["barrier"]),
            ("Basis for qualification", row["qualification_basis"]),
        )
        details = "".join(
            "<dt>" + title + "</dt><dd>" + e(str(value)) + "</dd>"
            for title, value in fields
        )
        panels.append(
            f'<section><h2>{label}</h2><p><strong>{e(str(row["score"]))}/100</strong> · rank {e(str(row["rank"]))} · qualified: {e(str(row["qualified"]))}</p>{decision_link(row)}<dl>{details}</dl><a href="../{e(row["record"])}">View the decision in the graph</a></section>'
        )
    sensitivity = ""
    if scenarios:
        labels = {
            "base": "Base",
            "meccanismo_preclinico": "Preclinical mechanism",
            "accesso_e_fattibilita": "Access and feasibility",
        }
        criteria = (
            ("specificita", "WWOX specificity"),
            ("funzione", "Function"),
            ("copertura", "Coverage"),
            ("esposizione", "Exposure"),
            ("sicurezza", "Safety"),
            ("fattibilita", "Feasibility"),
        )
        headers = "".join("<th>" + label + "</th>" for _, label in criteria)
        tables = []
        for goal, title in (
            ("crisi", "Post-spasm epilepsy"),
            ("sviluppo", "Development"),
        ):
            lines = []
            for scenario, results in sorted(
                scenarios.items(), key=lambda x: (x[0] != "base", x[0])
            ):
                if goal not in results:
                    continue
                row = results[goal]
                weights = "".join(
                    "<td>" + e(str(row[k])) + "</td>" for k, _ in criteria
                )
                lines.append(
                    '<tr><th><a href="../'
                    + e(row["record"])
                    + '">'
                    + e(labels.get(scenario, scenario))
                    + "</a></th>"
                    + "<td>"
                    + e(str(row["rank"]))
                    + "</td><td>"
                    + e(str(row["score"]))
                    + "</td><td>"
                    + e(str(row["low"]))
                    + "–"
                    + e(str(row["high"]))
                    + "</td>"
                    + weights
                    + "</tr>"
                )
            tables.append(
                "<h3>"
                + title
                + '</h3><div style="overflow:auto"><table><thead><tr><th>Scenario</th><th>Rank</th><th>Score</th><th>Plausible range</th>'
                + headers
                + "</tr></thead><tbody>"
                + "".join(lines)
                + "</tbody></table></div>"
            )
        sensitivity = (
            "<details><summary>Score breakdown</summary><p>Each row shows the contribution of the SCI_CODEX criteria. "
            "The range reflects plausible assessments for the criteria. Open a scenario to see its graph record.</p>"
            + "".join(tables)
            + "</details>"
        )
    timeline = ""
    if history:
        headings = {"crisi": "Post-spasm epilepsy", "sviluppo": "Development"}
        tables = []
        for goal, spans in history.items():
            rows = []
            for first, last, rank, score, qualified in reversed(spans):
                period = str(first) if first == last else f"{first}–{last}"
                rows.append(
                    f"<tr><td>{period}</td><td>{int(rank)}</td><td>{float(score):g}</td><td>{e(qualified)}</td></tr>"
                )
            tables.append(
                "<h3>"
                + headings[goal]
                + "</h3><table><thead><tr><th>Rounds</th><th>Rank</th><th>Score</th><th>Qualified</th></tr></thead><tbody>"
                + "".join(rows)
                + "</tbody></table>"
            )
        timeline = (
            "<details><summary>Priority over time</summary><p>Consecutive periods with the same values are grouped. "
            "Rank also depends on the other compounds assessed in each round. "
            '<a href="../storia/fonti.json">Source snapshots with checksums</a>.</p>'
            + "".join(tables)
            + "</details>"
        )
    documents = []
    for dossier in dossiers:
        path = dossier["path"]
        links = []
        for reference in bibliography[path]:
            number = e(reference["pmid"])
            link = f'<a href="{e(reference["pubmed"])}">PMID {number}</a>'
            if "source" in reference:
                link += f' · <a href="{e(reference["source"])}">citation at line {int(reference["line"])}</a>'
            if "evidence" in reference:
                link += (
                    f' · <a href="../fonti/PMID{number}.html">graph evidence</a>'
                )
            links.append("<li>" + link + "</li>")
        label = path.rsplit("/", 2)
        title = label[-2] if label[-1].lower() == "readme.md" else label[-1]
        citations = (
            "<ul>" + "".join(links) + "</ul>"
            if links
            else "<p>The catalog lists no PMID for this document.</p>"
        )
        documents.append(
            f'<details><summary>{e(title)} · {len(links)} PMID</summary><p><a href="../{e(dossier["catalogue"])}">Open the dossier in the catalog</a> · {e(dossier["basis"])}</p>{citations}</details>'
        )
    if not documents:
        documents.append(
            '<p>An explicit SCI_CODEX catalog link is pending for this compound. <a href="../catalogo.html?q='
            + quote(compound, safe="")
            + '">Search sources for this compound</a>.</p>'
        )
    title = e(compound)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · LEGEND Atlas</title>
<style>:root{{font:16px/1.5 system-ui,sans-serif;color:#172e28;background:#f6f7f3}}*{{box-sizing:border-box}}body{{margin:0}}header,main{{padding:1rem max(5vw,calc((100vw - 1080px)/2))}}header{{background:#163d33;color:white}}header a{{color:white}}h1,h2{{font-family:Georgia,serif;font-weight:500;line-height:1.12}}h1{{font-size:clamp(2rem,5vw,3.5rem)}}a{{color:#135e4b;text-underline-offset:3px}}.goals{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:1rem}}section,details{{background:white;border:1px solid #c3d5cb;padding:1rem;border-radius:4px}}section h2{{margin-top:0}}.decision-evidence{{background:#edf4ee;border-left:3px solid #135e4b;padding:.75rem;overflow-wrap:anywhere}}.decision-evidence p{{margin:.4rem 0 0}}.decision-evidence a{{font-weight:600}}dt,summary{{font-weight:600}}table{{border-collapse:collapse}}th,td{{padding:.25rem .65rem;text-align:left;border-bottom:1px solid #d8e1dc}}dd{{margin:0 0 .8rem}}details{{margin:.5rem 0;overflow-wrap:anywhere}}summary{{cursor:pointer}}a:focus-visible,summary:focus-visible{{outline:3px solid #cc7800;outline-offset:2px}}</style></head>
<body><header><a href="../">LEGEND Atlas</a></header><main><h1>{title}</h1><p>SCI_CODEX research priority · round {int(iteration)} · base scenario</p><div class="goals">{"".join(panels)}</div>{related_section(research)}{sensitivity}{timeline}<h2>Dossiers and cited studies</h2><p>Each PMID opens the original study. Where available, the graph record documents how the study was used.</p>{"".join(documents)}</main></body></html>"""
