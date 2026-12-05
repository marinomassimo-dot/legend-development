"""Project the measured outcomes of atlas evaluations into a public progress report."""

import html
import json
import re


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
                revision=check.get("published_revision"),
                examined=review.get("examined", 0),
                supported_links=review.get("supported_links", 0),
                complete=not bool(raw.get("issues")),
            )
        )
    return rows


def render(rows, benchmark, links):
    e = html.escape
    measured = (
        f"<p>Il controllo del giro {int(benchmark['round'])} ha confrontato "
        f"{int(benchmark['verified_graph_rows'])} righe del grafo con la graduatoria sorgente, "
        f"incluse {int(benchmark['verified_base_answers'])} valutazioni di base per {int(benchmark['compounds'])} composti. "
        f"La scheda di un composto occupa in mediana {int(benchmark['median_answer_bytes'])} byte. "
        '<a href="benchmark.json">Risultati riproducibili</a>.</p>'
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
            "<details><summary>Relazioni del curatore con fonte verificabile ("
            + str(len(entries))
            + ")</summary><ul>"
            + "".join(entries)
            + "</ul></details>"
        )
    items = []
    for r in reversed(rows):
        outcome = (
            "Punteggio e barriera verificati sui due obiettivi"
            if r["checked_score"]
            else "Assenza in graduatoria verificata"
            if r["checked_absence"]
            else "Verifica del sito da completare"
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
            + " estratti esaminati, "
            + str(int(r["supported_links"]))
            + " relazioni con riscontro nel testo.</p></article>"
        )
    return (
        '<!doctype html><html lang="it"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Verifiche del curatore · LEGEND</title>'
        "<style>body{max-width:800px;margin:2rem auto;padding:0 1rem;background:#f6f7f3;color:#163d33;font:17px/1.55 system-ui}a{color:#125a46}h1,h2{font-family:Georgia,serif}article{border-top:1px solid #b9c8be;padding:.5rem 0}small{color:#506459}</style>"
        '<a href="./">Torna all’atlante</a><h1>Verifiche del curatore</h1><p>'
        + str(len(rows))
        + " verifiche registrate. Ogni verifica segue una domanda scientifica fino alla fonte e registra gli eventuali collegamenti sostenuti dal testo.</p>"
        + measured
        + annotated
        + "".join(items)
        + '<p><a href="verifiche.json">Dati delle verifiche</a></p></html>'
    )
