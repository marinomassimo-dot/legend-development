"""Accessible, standalone compound view of the two priorities and their documentary sources."""

from html import escape
from urllib.parse import quote


def compound_page(
    compound, goals, dossiers, bibliography, iteration, history=None, scenarios=None
):
    e = escape
    panels = []
    for key, label in (("crisi", "Epilessia post-spasmi"), ("sviluppo", "Sviluppo")):
        if key not in goals:
            continue
        row = goals[key]
        fields = (
            ("Limite principale", row["barrier"]),
            ("Prova che potrebbe cambiare la priorità", row["decision"]),
            ("Motivo della qualificazione", row["qualification_basis"]),
        )
        details = "".join(
            "<dt>" + title + "</dt><dd>" + e(str(value)) + "</dd>"
            for title, value in fields
        )
        panels.append(
            f'<section><h2>{label}</h2><p><strong>{e(str(row["score"]))}/100</strong> · posizione {e(str(row["rank"]))} · qualificato: {e(str(row["qualified"]))}</p><dl>{details}</dl><a href="../{e(row["record"])}">Vedi la decisione nel grafo</a></section>'
        )
    sensitivity = ""
    if scenarios:
        labels = {
            "base": "Base",
            "meccanismo_preclinico": "Meccanismo preclinico",
            "accesso_e_fattibilita": "Accesso e fattibilità",
        }
        criteria = (
            ("specificita", "Specificità WWOX"),
            ("funzione", "Funzione"),
            ("copertura", "Copertura"),
            ("esposizione", "Esposizione"),
            ("sicurezza", "Sicurezza"),
            ("fattibilita", "Fattibilità"),
        )
        headers = "".join("<th>" + label + "</th>" for _, label in criteria)
        tables = []
        for goal, title in (
            ("crisi", "Epilessia post-spasmi"),
            ("sviluppo", "Sviluppo"),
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
                + '</h3><div style="overflow:auto"><table><thead><tr><th>Scenario</th><th>Pos.</th><th>Score</th><th>Estremi plausibili</th>'
                + headers
                + "</tr></thead><tbody>"
                + "".join(lines)
                + "</tbody></table></div>"
            )
        sensitivity = (
            "<details><summary>Da cosa dipende il punteggio</summary><p>Ogni riga riporta i contributi in punti della rubrica SCI_CODEX. "
            "Gli estremi accostano i giudizi plausibili sui criteri. Il nome dello scenario apre la valutazione nel grafo.</p>"
            + "".join(tables)
            + "</details>"
        )
    timeline = ""
    if history:
        headings = {"crisi": "Epilessia post-spasmi", "sviluppo": "Sviluppo"}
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
                + "</h3><table><thead><tr><th>Giri</th><th>Posizione</th><th>Score</th><th>Qualificato</th></tr></thead><tbody>"
                + "".join(rows)
                + "</tbody></table>"
            )
        timeline = (
            "<details><summary>Come è cambiata la priorità</summary><p>I periodi consecutivi con gli stessi valori sono raggruppati. "
            "La posizione dipende anche dagli altri composti presenti in quel giro. "
            '<a href="../storia/fonti.json">Istantanee con impronta della fonte</a>.</p>'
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
                link += f' · <a href="{e(reference["source"])}">citazione alla riga {int(reference["line"])}</a>'
            if "evidence" in reference:
                link += (
                    f' · <a href="../fonti/PMID{number}.html">riscontri nel grafo</a>'
                )
            links.append("<li>" + link + "</li>")
        label = path.rsplit("/", 2)
        title = label[-2] if label[-1].lower() == "readme.md" else label[-1]
        citations = (
            "<ul>" + "".join(links) + "</ul>"
            if links
            else "<p>Il catalogo non riporta PMID per questo documento.</p>"
        )
        documents.append(
            f'<details><summary>{e(title)} · {len(links)} PMID</summary><p><a href="../{e(dossier["catalogue"])}">Apri il dossier nel catalogo</a> · {e(dossier["basis"])}</p>{citations}</details>'
        )
    if not documents:
        documents.append(
            '<p>Per questo composto manca un collegamento esplicito nel catalogo SCI_CODEX. <a href="../catalogo.html?q='
            + quote(compound, safe="")
            + '">Cerca il composto nelle fonti</a>.</p>'
        )
    title = e(compound)
    return f"""<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · Atlante LEGEND</title>
<style>:root{{font:16px/1.5 system-ui,sans-serif;color:#172e28;background:#f6f7f3}}*{{box-sizing:border-box}}body{{margin:0}}header,main{{padding:1rem max(5vw,calc((100vw - 1080px)/2))}}header{{background:#163d33;color:white}}header a{{color:white}}h1,h2{{font-family:Georgia,serif;font-weight:500;line-height:1.12}}h1{{font-size:clamp(2rem,5vw,3.5rem)}}a{{color:#135e4b;text-underline-offset:3px}}.goals{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:1rem}}section,details{{background:white;border:1px solid #c3d5cb;padding:1rem;border-radius:4px}}section h2{{margin-top:0}}dt,summary{{font-weight:600}}table{{border-collapse:collapse}}th,td{{padding:.25rem .65rem;text-align:left;border-bottom:1px solid #d8e1dc}}dd{{margin:0 0 .8rem}}details{{margin:.5rem 0;overflow-wrap:anywhere}}summary{{cursor:pointer}}a:focus-visible,summary:focus-visible{{outline:3px solid #cc7800;outline-offset:2px}}</style></head>
<body><header><a href="../">Atlante LEGEND</a></header><main><h1>{title}</h1><p>Priorità di ricerca SCI_CODEX · giro {int(iteration)} · scenario base</p><div class="goals">{"".join(panels)}</div>{sensitivity}{timeline}<h2>Dossier e studi citati</h2><p>Ogni PMID apre lo studio originale. I riscontri nel grafo permettono di verificarne il ruolo quando è disponibile una scheda.</p>{"".join(documents)}</main></body></html>"""
