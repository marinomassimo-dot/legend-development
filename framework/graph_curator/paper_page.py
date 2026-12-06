"""Display declared paper locators and their status without inferring an experimental result."""

from collections import Counter
from html import escape
import re

SURFACES = {
    "body": "Testo principale",
    "figure": "Figura",
    "table": "Tabella",
    "supplement": "Supplemento",
    "abstract": "Abstract",
}
PANEL = {
    "text_only": "Solo testo",
    "panel_only": "Solo pannello",
    "text_confirmed_by_panel": "Il pannello conferma il testo",
    "panel_qualifies_text": "Il pannello precisa il testo",
    "panel_contradicts_text": "Il pannello contraddice il testo",
}
STATUS = {
    "found": "Indicato come trovato",
    "sought": "Indicato come cercato",
    "other": "Altra annotazione di lettura",
    "unspecified": "Stato di lettura non indicato",
}


def locate(node, record):
    fields = node["details"]
    tag = str(fields.get("found_or_sought", "")).strip()
    match = re.match(r"^(found|sought)\b", tag, re.I)
    return {
        "finding": node["label"],
        "anchor": node["anchor"],
        "record": record,
        "surface": fields.get("surface", ""),
        "panel_text_relation": fields.get("panel_text_relation", ""),
        "reading_status": match[1].lower()
        if match
        else "other"
        if tag
        else "unspecified",
    }


def summarize(rows):
    return {
        field: dict(Counter(row[field] or "unspecified" for row in rows))
        for field in ("reading_status", "surface", "panel_text_relation")
    }


def page(number, rows, url):
    e = escape
    groups = {}
    for row in rows:
        groups.setdefault(row["surface"], []).append(row)
    parts = []
    for key, group in groups.items():
        name = SURFACES.get(key, key or "Sezione non indicata")
        entries = []
        for item in group:
            anchor = item["anchor"] or "Passaggio registrato"
            labels = [STATUS[item["reading_status"]]]
            if item["panel_text_relation"]:
                labels.append(
                    PANEL.get(item["panel_text_relation"], item["panel_text_relation"])
                )
            entries.append(
                '<li><a href="../'
                + e(item["record"])
                + '">'
                + e(anchor)
                + "</a> · "
                + e(" · ".join(labels))
                + "<p>"
                + e(item["finding"])
                + "</p></li>"
            )
        parts.append(
            "<details><summary>"
            + e(name)
            + f" ({len(entries)})</summary><ol>"
            + "".join(entries)
            + "</ol></details>"
        )
    total = summarize(rows)["reading_status"]
    counts = " · ".join(e(STATUS[k]) + ": " + str(v) for k, v in total.items())
    return f"""<!doctype html><html lang="it"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>PMID {e(number)} · Atlante LEGEND</title>
<style>body{{max-width:860px;margin:2rem auto;padding:0 1rem;background:#f6f7f3;color:#172e28;font:16px/1.5 system-ui}}a{{color:#135e4b}}h1,h2{{font-family:Georgia,serif;font-weight:500}}summary{{cursor:pointer;font-weight:600}}details{{padding:.75rem;background:white;border:1px solid #c3d5cb;margin:.5rem 0;border-radius:4px}}li{{padding:.5rem 0;overflow-wrap:anywhere}}li p{{margin:.25rem 0}}</style>
<a href="../">Atlante LEGEND</a><main><h1>Studio PMID {e(number)}</h1><p><a href="{e(url)}">Apri lo studio su PubMed</a> · <a href="../atlante-wwox.html#PMID%3A{e(number)}">Apri il nodo nel grafo</a></p>
<h2>Passaggi registrati ({len(rows)})</h2><p>{counts}</p><p>Lo stato indica come il laboratorio ha registrato il passaggio. Per stabilire il risultato sperimentale, consulta il modello, le condizioni e il pannello citati.</p>{"".join(parts)}</main></html>"""
