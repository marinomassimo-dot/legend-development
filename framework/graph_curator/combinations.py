"""Publish the dated combination reviews independently of historical single-agent scores."""
from collections import Counter
from datetime import date
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import quote

DIRECTORY = Path("disease-models/wwox/research/resilience_combinations")
GOAL = "Neuronal Resilience & Recovery"
EVIDENCE = ("Compared with singles", "Mixture studied", "Proposed combination")
CHANGES = ("Strengthened", "Weakened", "Stable", "Unresolved", "Carried forward")


def read_reviews(root, revision, nodes):
    history, identities, combinations = {}, {}, {}
    for edition, file in enumerate(sorted((root / DIRECTORY).glob("*.json"), key=lambda f: f.stem)):
        # The bare date is the first review. Allow ordered updates on the same UTC day.
        day, sep, sequence = file.stem.partition(".")
        if sep and (not re.fullmatch(r"[0-9]{2}", sequence) or int(sequence) < 2):
            raise ValueError(f"Invalid intraday edition: {file.name}")
        reviewed = date.fromisoformat(day).isoformat()
        number = int(sequence or 1)
        rows = json.loads(file.read_text())
        seen = set()
        ranks = Counter(row["rank"] for row in rows)
        expected = 1
        for rank in sorted(k for k in ranks if k is not None):
            if type(rank) is not int or rank != expected:
                raise ValueError(f"{file.name}: check tied rank {rank}, expected {expected}")
            expected += ranks[rank]
        for row in rows:
            key, parts = row["id"], row["components"]
            signature = tuple(sorted(s.strip().casefold() for s in parts))
            if (not re.fullmatch(r"[a-z0-9-]+", key) or key in seen or
                    len(parts) not in (2, 3) or len(set(signature)) != len(parts) or not all(signature)
                    or identities.setdefault(key, signature) != signature
                    or combinations.setdefault(signature, key) != key):
                raise ValueError(f"Check combination identity {key}")
            seen.add(key)
            if row["evidence"] not in EVIDENCE or not all(row[k].strip() for k in
                    ("mechanism", "assessment", "limit", "test")):
                raise ValueError(f"Incomplete assessment for {key}")
            if not row["findings"] or not all("finding:" + f in nodes for f in row["findings"]):
                raise ValueError(f"Unresolved graph reference for {key}")
            if not row["papers"] or not all(re.fullmatch(
                    r"[0-9]{6,9}|https://pmc\.ncbi\.nlm\.nih\.gov/articles/PMC[0-9]+/", p)
                    for p in row["papers"]):
                raise ValueError(f"Check study locators for {key}")
            prior = history.setdefault(key, [])
            if prior:
                if row.get("change") not in CHANGES or not row.get("reason", "").strip():
                    raise ValueError(f"Review evidence independently of movement for {key}")
            else:
                row["change"] = "New" if edition else "Baseline"
                row["reason"] = "First recorded assessment."
            row["previous_rank"] = prior[-1]["rank"] if prior else None
            row["history"] = list(prior)
            row["reviewed"] = reviewed
            row["edition"] = number
            types = row.get("component_types", [""] * len(parts))
            if not isinstance(types, list) or len(types) != len(parts) or any(
                    not isinstance(t, str) or ("component_types" in row and not t.strip()) for t in types):
                raise ValueError(f"Check component types for {key}")
            row["label"] = " + ".join(f"{part} ({kind})" if kind else part
                                     for part, kind in zip(parts, types))
            row["record"] = "index.html#combination-" + key
            prior.append({k: row[k] for k in ("reviewed", "edition", "rank", "assessment", "change", "reason",
                                               "evidence", "findings", "papers")})
        if not rows or seen != set(history):
            raise ValueError(f"{file.name}: keep paused combinations with a null rank")
    if not history:
        raise ValueError("Missing combination review")
    rows.sort(key=lambda r: (r["rank"] is None, r["rank"] or 0))
    return {"revision": revision, "reviewed": reviewed, "edition": number, "goal": GOAL, "ranking": rows,
            "scope": "Experimental comparisons only. Equal ranks share priority. Null ranks are on hold."}


def links(row, nodes):
    items = []
    for finding in row["findings"]:
        key = "finding:" + finding
        node = nodes[key]
        items.append(f'<a href="atlante-wwox.html#{quote(key, safe="")}">{escape(node["label"])}</a>')
    sources = []
    for ref in row["papers"]:
        if ref.isdigit():
            url, name = f"https://pubmed.ncbi.nlm.nih.gov/{ref}/", "PMID " + ref
        else:
            url, name = ref, ref.rstrip("/").split("/")[-1]
        sources.append(f'<a href="{url}">{name}</a>')
    return '<ul><li>' + '</li><li>'.join(items) + '</li></ul>' + ' · '.join(sources)


def render(result, nodes):
    e = escape
    rows = result["ranking"]
    ties = Counter(row["rank"] for row in rows)
    cards = []
    for row in rows:
        rank, old, trend = row["rank"], row["previous_rank"], row["change"]
        movement = ""
        if old is not None and old != rank:
            movement = f"Previously #{old}"
        elif old is None and row["history"] and rank:
            movement = "Previously on hold"
        rank_text = f'#{rank}' if rank else 'Hold'
        tied = "Tied" if rank and ties[rank] > 1 else ""
        past = "".join(
            f'<li>{h["reviewed"]} (review {h["edition"]}) · {h["rank"] or "Hold"} · {h["change"]} — {e(h["assessment"])} '
            f'{e(h["reason"])}</li>' for h in reversed(row["history"]))
        if past:
            past = '<h4>Earlier reviews</h4><ol>' + past + '</ol>'
        sign = {"Strengthened": "↑ ", "Weakened": "↓ ", "Stable": "→ ", "Unresolved": "? "}.get(trend, "")
        cards.append(f"""
<article id="combination-{row['id']}" data-size="{len(row['components'])}" data-trend="{trend}"
 data-position="{rank or 'hold'}" data-evidence="{row['evidence']}">
<div class="position">{rank_text}<small>{tied}</small></div>
<div class="identity"><h3><a href="#combination-{row['id']}">{e(row['label'])}</a></h3>
<span>{row['evidence']}</span><small>{sign}{trend} {movement}</small></div>
<div class="action"><b>What it acts on</b>{e(row['mechanism'])}</div>
<div class="assessment"><b>Updated assessment</b>{e(row['assessment'])}</div>
<details><summary>Trade-offs, next test and evidence</summary>
<p><strong>Residual risks and uncertainties</strong> · {e(row['limit'])}</p>
<p><strong>What would change the decision?</strong> {e(row['test'])}</p>
<p><strong>{row['reviewed']} (review {row['edition']}) · {trend}</strong> · {e(row['reason'])}</p>{past}
<h4>Related Atlas findings and study records</h4>
<small>Links can describe individual components, different models or contrary findings. Several entries may reuse one study.</small>
{links(row,nodes)}</details></article>""")
    template = Path(__file__).with_name("combinations.html").read_text()
    return (template.replace("REVIEWED_ON", result["reviewed"] + " · review " + str(result["edition"]))
            .replace("ACTIVE_COUNT", str(len(rows)-ties[None]))
            .replace("HELD_COUNT", str(ties[None]))
            .replace("COMBINATION_ROWS", "".join(cards)))
