"""Display declared paper locators and their status without inferring an experimental result."""

from collections import Counter
from html import escape
from map_assets import credit_line
import re

SURFACES = {
    "body": "Main text",
    "figure": "Figure",
    "table": "Table",
    "supplement": "Supplement",
    "abstract": "Abstract",
    "rendered_text": "Text read from the rendered page",
}
PANEL = {
    "text_only": "Text only",
    "panel_only": "Panel only",
    "text_confirmed_by_panel": "The panel confirms the text",
    "panel_qualifies_text": "The panel qualifies the text",
    "text_contradicted_by_panel": "The panel contradicts the text",
    "text_not_consulted": "Panel read; text not yet compared",
    "unknown_legacy": "Text and panel relation not recorded",
}
STATUS = {
    "found": "Marked as found",
    "sought": "Marked as sought",
    "other": "Other reading annotation",
    "unspecified": "Reading status unspecified",
}


def locate(node, record, publisher_source=None, corrected_by=None):
    fields = node["details"]
    tag = str(fields.get("found_or_sought", "")).strip()
    match = re.match(r"^(found|sought)\b", tag, re.I)
    result = {
        "id": node.get("id", ""),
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
    if publisher_source:
        result["publisher_source"] = publisher_source
    if corrected_by:
        result["corrected_by"] = corrected_by
    return result


def summarize(rows):
    return {
        field: dict(Counter(row[field] or "unspecified" for row in rows))
        for field in ("reading_status", "surface", "panel_text_relation")
    }


def page(number, rows, url, derived=()):
    e = escape
    findings = ""
    if derived:
        findings = f'<details class="interpretation"><summary>Linked analyses ({len(derived)})</summary><p>These analyses may share samples. A cited panel needs its own reading record.</p>'
        for result in derived:
            citations = [
                loc["citation"] for loc in result.get("consultation", {}).get("locators", [])
                if loc.get("pmid") == str(number) and loc.get("citation") and loc.get("status") == "cited"
            ]
            depth = result.get("reading_depth", "").replace("_", " ")
            provenance = " · ".join(filter(None, (depth, *dict.fromkeys(citations))))
            findings += (
                f'<article><p class="depth">Analysis scope · {e(provenance or "unspecified")}</p>'
                f'<p><strong>{e(result["epistemic_status"])}</strong> · {e(result["target_id"])}</p>'
                f'<p>{e(credit_line(result))}</p>'
                f'<p>{e(result["context"])} {e(result["endpoint"])}</p>'
                f'<p>{e(result["finding"])}</p><p>{e(result["evidence_scope"])}</p>'
                f'<a href="{e(result["source"])}">Read the analysis</a> · '
                f'<a href="../{e(result["record"])}">Open the graph</a></article>'
            )
    findings += "</details>" if derived else ""
    groups = {}
    for row in rows:
        groups.setdefault(row["surface"], []).append(row)
    parts = []
    for key, group in groups.items():
        name = SURFACES.get(key, key or "Section unspecified")
        entries = []
        for item in group:
            anchor = item["anchor"] or "Recorded passage"
            labels = [STATUS[item["reading_status"]]]
            if item["panel_text_relation"]:
                labels.append(PANEL.get(item["panel_text_relation"], item["panel_text_relation"]))
            locator_id = item.get("id")
            fragment = ' id="' + e(locator_id) + '"' if locator_id else ""
            publisher = item.get("publisher_source")
            primary = (
                '<p><a href="' + e(publisher["url"]) + '">' + e(publisher["label"]) + "</a></p>"
                if publisher else ""
            )
            notice = "".join(
                '<p class="corrected"><strong>Corrected by a later entry (' + e(c["anchor"]) + "):</strong> "
                + e(c["words"]) + ' <a href="#' + e(c["id"]) + '">Read the correction</a></p>'
                for c in item.get("corrected_by", [])
            )
            caution = '<strong> · Correction recorded</strong>' if notice else ""
            entries.append(
                f'<li{fragment}><a href="../{e(item["record"])}">{e(anchor)}</a> · {e(labels[0])}'
                + caution + primary
                + '<div class="interpretation">'
                + (f'<small>{e(labels[1])}</small>' if len(labels) > 1 else "")
                + f'<p>{e(item["finding"])}</p>' + notice + "</div></li>"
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
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>PMID {e(number)} · LEGEND Atlas</title>
<style>body{{max-width:860px;margin:2rem auto;padding:0 1rem;background:#f6f7f3;color:#172e28;font:16px/1.5 system-ui}}a{{color:#135e4b}}h1,h2{{font-family:Georgia,serif;font-weight:500}}summary{{cursor:pointer;font-weight:600}}.corrected{{border-left:4px solid #a4341e;padding:.4rem .7rem;background:#fff4ef}}details{{padding:.75rem;background:white;border:1px solid #c3d5cb;margin:.5rem 0;border-radius:4px}}li{{padding:.5rem 0;overflow-wrap:anywhere}}li p{{margin:.25rem 0}}li:target{{background:#e2eee7;outline:2px solid #135e4b}}.first .interpretation,.evidence-only{{display:none}}.first .evidence-only{{display:block}}
.depth{{color:#245444;font-weight:600}}article{{border-top:1px solid #d5e0dc;padding:.3rem;overflow-wrap:anywhere}}
.mode{{background:#e2eee7;padding:.7rem 1rem;margin:1rem 0}}.mode a{{font-weight:600}}
</style>
<script>if(new URLSearchParams(location.search).get("view")==="evidence") document.documentElement.classList.add("first")</script>
<a href="../">LEGEND Atlas</a><main><h1>Study PMID {e(number)}</h1><p><a href="{e(url)}">Open the study on PubMed</a> · <a href="../atlante-wwox.html#PMID%3A{e(number)}">Open the graph node</a></p>
<div class="mode"><a class="interpretation" href="?view=evidence">Evidence first · hide prior interpretations</a>
<span class="evidence-only">Showing the recorded index in source groups. Selection and labels can still give clues. <a href="?">Show interpretations</a></span></div>
{findings}<h2>Recorded passages ({len(rows)})</h2><p>{counts or "No indexed passages. Check the original study and any linked analyses."}</p><p>The status reflects how the lab recorded the passage. Consult the cited model, conditions, and panel to establish the experimental result.</p>{"".join(parts)}</main>
<script>
function showLocator() {{
  const row = document.getElementById(location.hash.slice(1).replace(/%3a/ig, ":"));
  const group = row?.closest('details');
  if (group) {{
    group.open = true;
    row.scrollIntoView();
  }}
}}
showLocator();
window.addEventListener('hashchange', showLocator);
</script></html>"""
