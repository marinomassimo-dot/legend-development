"""Publish the dated combination reviews independently of historical single-agent scores."""
from collections import Counter
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo
from html import escape
from itertools import combinations as subsets
import json
from pathlib import Path
import re
from urllib.parse import quote

DIRECTORY = Path("disease-models/wwox/research/resilience_combinations")
GOAL = "Neuronal Resilience & Recovery"
EVIDENCE = ("Compared with singles", "Mixture studied", "Proposed combination")
CHANGES = ("Strengthened", "Weakened", "Stable", "Unresolved", "Carried forward")


DIMENSIONS = ("protection", "activation", "endurance", "recovery", "stability")
BASIS = ("Direct", "Indirect", "Mixed", "Inconclusive", "Gap")


def check_profile(row):
    """The five observations belong to the comparison, not to the delivery scenario."""
    profile = row.get("functional_profile", {})
    for label in DIMENSIONS:
        effect = profile.get(label, {})
        if effect.get("basis") not in BASIS or not effect.get("note", "").strip():
            raise ValueError(f"{row['id']}: check functional review of {label}")
    if not all(profile.get(k, "").strip() for k in ("timing", "comparison", "group")):
        raise ValueError(f"{row['id']}: check timing, comparator and research group")


def comparator_arms(row, pairs):
    """Exact component labels only. Listed arms need not have been studied together."""
    parts = row["components"]
    return [{"components": list(pair), "id": pairs.get(frozenset(pair))}
            for pair in subsets(parts, 2)] if len(parts) == 3 else []


def format_rank(value):
    return f"#{value}" if value else "Hold"


def functional_details(row):
    profile = row.get("functional_profile")
    if not profile:
        return ""
    e = escape
    parts = ['<div class="functional"><h4>Five dimensions · '+e(profile["group"])+'</h4><dl>']
    for label in DIMENSIONS:
        effect = profile[label]
        parts.append(f'<dt>{label.title()}</dt><dd><strong>{e(effect["basis"])}</strong> · {e(effect["note"])}</dd>')
    parts.append('</dl><p><strong>Timing precision</strong> · '+e(profile["timing"])+'</p>')
    parts.append('<p><strong>Evidence behind this comparison</strong> · '+e(row["assessment"])+'</p>')
    parts.append('<p>Compare with control and each single agent at comparable useful work.</p>')
    return "".join(parts) + "</div>"


def decision_preview(row, entry):
    """Reuse the two reviews, including holds. Only exact pairs link to other cards."""
    e = escape
    parts = ['<div class="decision-preview">']
    parts.append('<p><strong>What would change the decision?</strong> '+e(row["test"])+'</p>')
    if entry:
        if "delivery_penalty" in entry:
            value = entry["delivery_penalty"]
            penalty = "On hold" if value is None else str(value)
            parts.append('<p><strong>Additional delivery penalty</strong> · '+e(penalty)+'</p>')
        parts.append('<p class="base-only"><strong>Delivery constraint</strong> · '+e(entry["reason"])+'</p>')
        if entry["test"] != row["test"]:
            parts.append('<p><strong>Exposure or comparison needed</strong> · '+e(entry["test"])+'</p>')
    if row.get("omissions"):
        parts.append('<h4>Compare with all three pairs, including the best pair</h4><ul>')
        for arm in row.get("omissions"):
            name = e(" + ".join(arm["components"]))
            link = (f'<a href="#combination-{arm["id"]}">{name}</a>' if arm["id"]
                    else name+" · No separate entry")
            parts.append('<li>'+link+'</li>')
        parts.append('</ul><p>Listing a pair does not establish that an omission experiment exists.</p>')
    return "".join(parts) + "</div>"


def clock_label(stamp):
    """Show the instant in Rome and UTC, independent of the build host."""
    dt = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("An Atlas timestamp needs a timezone")
    local = dt.astimezone(ZoneInfo("Europe/Rome"))
    utc = dt.astimezone(timezone.utc)
    return f"{local:%Y-%m-%d %H:%M:%S %Z} · {utc:%Y-%m-%d %H:%M:%S UTC}"


def review_label(row):
    return clock_label(row["updated_at"]) if row.get("updated_at") else row["reviewed"]


def read_reviews(root, revision, nodes):
    history, identities, combinations = {}, {}, {}
    previous_stamp = None
    profiles = False
    last_delivery = {}
    for edition, file in enumerate(sorted((root / DIRECTORY).glob("*.json"), key=lambda f: f.stem)):
        # The bare date is the first review. Allow ordered updates on the same UTC day.
        day, sep, sequence = file.stem.partition(".")
        if sep and (not re.fullmatch(r"[0-9]{2}", sequence) or int(sequence) < 2):
            raise ValueError(f"Invalid intraday edition: {file.name}")
        reviewed = date.fromisoformat(day).isoformat()
        number = int(sequence or 1)
        # Both orders are assessed together. Older reviews only recorded the day.
        sidecar = file.parent / "delivery" / file.name
        review = json.loads(sidecar.read_text()) if sidecar.exists() else None
        stamp = review["method"].get("updated_at") if review else None
        if stamp is not None:
            instant = datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ")
            if instant.date().isoformat() != day or (previous_stamp and instant <= previous_stamp):
                raise ValueError("Check UTC ranking date and sequence")
            previous_stamp = instant
        elif previous_stamp or (day, number) >= ("2026-12-26", 55):
            raise ValueError("Both ranking orders need a shared UTC updated_at")
        rows = json.loads(file.read_text())
        profiles = profiles or any("functional_profile" in row for row in rows)
        seen = set()
        ranks = Counter(row["rank"] for row in rows)
        expected = 1
        for rank in sorted(k for k in ranks if k is not None):
            if type(rank) is not int or rank != expected:
                raise ValueError(f"{file.name}: check tied rank {rank}, expected {expected}")
            expected += ranks[rank]
        for row in rows:
            if profiles:
                check_profile(row)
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
            row["updated_at"] = stamp
            types = row.get("component_types", [""] * len(parts))
            if not isinstance(types, list) or len(types) != len(parts) or any(
                    not isinstance(t, str) or ("component_types" in row and not t.strip()) for t in types):
                raise ValueError(f"Check component types for {key}")
            row["label"] = " + ".join(f"{part} ({kind})" if kind else part
                                     for part, kind in zip(parts, types))
            row["record"] = "index.html#combination-" + key
            prior.append({k: row[k] for k in ("reviewed", "updated_at", "edition", "rank", "assessment", "change", "reason",
                                               "evidence", "findings", "papers")})
        if profiles and review:
            for item in review["rows"]:
                prior = last_delivery.get(item["id"])
                if prior and (item.get("previous_delivery_rank"), item.get("previous_tier")) != prior:
                    raise ValueError(f"{item['id']}: check previous delivery rank and tier")
        if review:
            last_delivery = {item["id"]: (item["rank"], item["tier"]) for item in review["rows"]}
        if not rows or seen != set(history):
            raise ValueError(f"{file.name}: keep paused combinations with a null rank")
    if not history:
        raise ValueError("Missing combination review")
    rows.sort(key=lambda r: (r["rank"] is None, r["rank"] or 0))
    report = {"revision": revision, "reviewed": reviewed, "edition": number, "goal": GOAL, "ranking": rows,
            "scope": "Experimental comparisons only. Equal ranks share priority. Null ranks are on hold."}

    if profiles:
        pairs = {frozenset(row["components"]): row["id"] for row in rows if len(row["components"]) == 2}
        for row in rows:
            row["omissions"] = comparator_arms(row, pairs)
    report["updated_at"] = stamp
    if review:
        validate_delivery(review, rows, file.stem)
        report["delivery"] = review
    return report


def validate_delivery(review, rows, version):
    """Check that the dated feasibility review can be joined without changing base identities."""
    base = {r["id"]: r for r in rows}
    order = review["rows"]
    if review["method"]["version"] != version or Counter(r["id"] for r in order) != Counter(base.keys()):
        raise ValueError("Check delivery review coverage and date")
    previous, first = "", {}
    for i, item in enumerate(order, 1):
        key, tier = item["id"], item["tier"]
        row = base[key]
        if (item["components"] != row["components"] or item["base_rank"] != row["rank"]
                or tier not in ("A", "B", "C", "D", "H") or tier < previous
                or (tier == "H") != (row["rank"] is None)
                or item["rank"] != (None if tier == "H" else first.setdefault(tier, i))
                or not all(item[k].strip() for k in ("reason", "test", "delivery"))):
            raise ValueError(f"Check delivery rank, identity or hold for {key}")
        if "mechanism_change" in item:
            band, penalty = item["mechanism_band"], item["delivery_penalty"]
            if (item["mechanism_change"] != row["change"] or not item["impact"].strip()
                    or (tier == "H" and (band is not None or penalty is not None))
                    or (tier != "H" and (band not in (0, 1, 2) or penalty not in (0, 1, 2, 3)
                                         or "ABCD"[min(3, band + penalty)] != tier))):
                raise ValueError(f"Check mechanism and delivery reassessment for {key}")
        previous = tier
        for name in item["components"]:
            part = review["components"].get(name, {})
            if not part.get("sources") or not all(part.get(k, "").strip() for k in
                    ("form", "route", "exposure", "bottleneck", "pediatric", "evidence")):
                raise ValueError(f"Incomplete delivery evidence for {name}")
            for ref in part["sources"]:
                src = review["sources"].get(ref, {})
                if not (src.get("url", "").startswith("https://") and src.get("locator") and src.get("note")):
                    raise ValueError(f"Check delivery citation {ref}")


def delivery_details(review, entry):
    blocks = [f'<h4>Delivery assessment · {escape(entry["delivery"])}</h4>']
    if entry.get("transfer_sources"):
        blocks.append('<details><summary>Exposure references for this review</summary><p>'
                      + escape(entry["transfer_sources"]) + '</p></details>')
    if entry.get("delivery_history"):
        blocks.append("<details><summary>How the research decision affected delivery priority</summary><ul>")
        for event in reversed(entry["delivery_history"]):
            before = "New" if event["status"] == "New" else event["prior"] or "Hold"
            when = clock_label(event["updated_at"]) + " · " if event.get("updated_at") else ""
            blocks.append(f'<li>{when}Review {event["edition"]} · {escape(event["status"])} · '
                          f'{before} → {event["rank"] or "Hold"} · {escape(event["impact"])}</li>')
        blocks.append("</ul></details>")
    for name in entry["components"]:
        part = review["components"][name]
        blocks.append('<details class="component"><summary>' + ' · '.join(
            escape(part[k]) for k in ("form", "route", "evidence")) + '</summary>')
        blocks.append('<p>' + ' '.join(escape(part[k]) for k in ("exposure", "bottleneck", "pediatric")) + '</p><ul>')
        for ref in part["sources"]:
            src = review["sources"][ref]
            blocks.append(f'<li><a href="{escape(src["url"])}">{escape(src["locator"])}</a> {escape(src["note"])}</li>')
        blocks.append('</ul></details>')
    return ''.join(blocks)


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


def review_changes(result, row):
    """Reuse the same dated transitions as the agent reader. Keep full history below."""
    from memory_turns import turning_points
    if not result.get("consultation_history"):
        return ""
    changes = turning_points(result, row, 0, 6)
    items = []
    moves = {e["history_offset"]: e for e in changes["recent_rank_changes"]}
    selected = list(changes["items"])
    for move in [*moves.values(), *changes.get("recent_delivery_only_changes", [])]:
        idx = move["history_offset"]
        if not any(e.get("history_offset") == idx for e in selected):
            selected.append(move)
    selected.sort(key=lambda e: e.get("history_offset", float("inf")))
    for event in selected:
        delivery = event.get("delivery") or {}
        date = event.get("updated_at") or delivery.get("updated_at") or event.get("reviewed") or "Date incomplete"
        parts = []
        if "rank" in event:
            if event.get("rank_changed"):
                parts.append(f'Mechanism {event["previous_rank"] or "Hold"} → {event["rank"] or "Hold"}')
                parts.append(event.get("change") or "Judgment unavailable")
                new = moves.get(event.get("history_offset"), {}).get("new_tie")
                if new:
                    parts.append(f'Catalogue change · {new["label"]} entered at joint rank {new["tied_rank"]}')
            parts.append(event.get("reason") or "Reason unavailable")
            for field in event.get("before", {}):
                parts.append(f'{field.title()} · {event["before"][field]} → {event.get(field)}')
        if delivery or event.get("delivery_impact"):
            impact = event.get("delivery_impact") or delivery.get("impact") or delivery.get("reason")
            movement = ""
            if delivery.get("match") == "exact" and delivery.get("rank_changed"):
                movement = f'{delivery["previous_rank"] or "Hold"} → {delivery["rank"] or "Hold"} · '
            parts.append("Delivery · " + movement + (impact or "See delivery review"))
        items.append("<li><strong>" + escape(str(date)) + "</strong> · " +
                     " · ".join(escape(str(p)) for p in parts) + "</li>")
    return ('<details><summary>Decision history · selected changes</summary>'
            '<p>Field edits or rank movements alone cannot establish new evidence. '
            'Delivery reviews without matching timestamps are separate.</p><ol>' +
            "".join(items) + f'</ol><small>{changes["total"] - len(selected)} other entries outside this preview.</small></details>')


def render(result, nodes):
    e = escape
    rows = result["ranking"]
    ties = Counter(row["rank"] for row in rows)
    delivery = result.get("delivery", {})
    entries = {item["id"]: item for item in delivery.get("rows", [])}
    controls = ""
    if entries:
        method = delivery["method"]
        controls = ('<div class="orders" role="group" aria-label="Research order">'
                    '<button type="button" aria-pressed="true" id="combo-base">Mechanism priority</button>'
                    '<button type="button" aria-pressed="false" id="combo-delivery">Galeno · Delivery-adjusted priority</button></div>'
                    '<p>Galeno adjusts mechanism priority for absorption, route and evidence of brain exposure. Both rankings share the review time above. '
                    'Strengthened and Weakened describe the research case. Delivery constraints enter once.</p>'
                    '<details class="method"><summary>How delivery changes priority</summary>'
                    + ''.join('<p>'+e(method[k])+'</p>' for k in ("base","rule","delivery","ranking","limitations","sensitivity"))
                    + '</details>')
    cards = []
    for row in rows:
        rank, old, trend = row["rank"], row["previous_rank"], row["change"]
        movement = ""
        if old is not None and old != rank:
            movement = f"Previously #{old}"
        elif old is None and row["history"] and rank:
            movement = "Previously on hold"
        rank_text = format_rank(rank)
        tied = "Tied" if rank and ties[rank] > 1 else ""
        past = "".join(
            f'<li>{review_label(h)} (review {h["edition"]}) · {h["rank"] or "Hold"} · {h["change"]} — {e(h["assessment"])} '
            f'{e(h["reason"]) if h["reason"] != h["assessment"] else ""}</li>' for h in reversed(row["history"]))
        if past:
            past = '<details><summary>Earlier reviews</summary><ol>' + past + '</ol></details>'
        sign = {"Strengthened": "↑ ", "Weakened": "↓ ", "Stable": "→ ", "Unresolved": "? "}.get(trend, "")
        item = entries.get(row["id"])
        detail = badge = adjusted = ""
        if item:
            other = item["rank"]
            badge = (f'<small>Mechanism {rank_text} · Delivery #{other} · {item["tier"]}</small>'
                     if other else '<small>On hold in both orders</small>')
            adjusted = (f'<div class="route"><strong>{e(item["delivery"])}</strong> · {e(item["reason"])}</div>')
            if item.get("delivery_history"):
                last = item["delivery_history"][-1]
                adjusted += f'<small class="route">Delivery review {last["edition"]} · {e(last["impact"])}</small>'
            detail = delivery_details(delivery, item)
        profile = functional_details(row)
        assessment = row["assessment"]
        if profile:
            assessment = row["functional_profile"]["comparison"]
            movement = ""
            if item and row["history"] and (rank or old):
                badge = (f'<small>Mechanism {format_rank(old)} → {rank_text}<br>'
                         f'Galeno {format_rank(item.get("previous_delivery_rank"))} → '
                         f'{format_rank(other)} · {item["tier"]}</small>')
        summary = "Five dimensions, timing and evidence" if profile else "Trade-offs, next test and evidence"
        cards.append(f"""
<article id="combination-{row['id']}" data-size="{len(row['components'])}" data-trend="{trend}"
 data-old-position="{old or 0}" data-old-delivery="{(item or {}).get('previous_delivery_rank') or 0}"
 data-delivery="{item['rank'] if item and item['rank'] else 'hold'}" data-position="{rank or 'hold'}" data-evidence="{row['evidence']}">
<div class="position">{rank_text}<small>{tied}</small></div>
<div class="identity"><h3><a href="#combination-{row['id']}">{e(row['label'])}</a></h3>
<span>{row['evidence']}</span><small>{sign}{trend} {movement}</small>{badge}</div>
<div class="action"><b>What it acts on</b>{e(row['mechanism'])}</div>
<div class="assessment"><b>Updated assessment</b>{e(assessment)}{adjusted}</div>
<details><summary>{summary}</summary>{decision_preview(row, item)}{profile}
<p><strong>Residual risks and uncertainties</strong> · {e(row['limit'])}</p>

<p><strong>{review_label(row)} (review {row['edition']}) · {trend}</strong> · {e(row['reason'])}</p>{detail}
<h4>Related Atlas findings and study records</h4>
<small>Links can describe individual components, different models or contrary findings. Several entries may reuse one study.</small>
{links(row,nodes)}{review_changes(result,row)}{past}</details></article>""")
    template = Path(__file__).with_name("combinations.html").read_text()
    return (template.replace("REVIEWED_ON", review_label(result) + " · review " + str(result["edition"]))
            .replace("ACTIVE_COUNT", str(len(rows)-ties[None]))
            .replace("HELD_COUNT", str(ties[None]))
            .replace("PROFILE_GUIDE", (
                '<p class="profile-guide"><strong>One functional review for both orders.</strong> '
                'Open a combination for protection, weak activation, endurance, recovery, stability and timing. '
                'Indirect includes other models, components and surrogate outcomes. Mixed signals need reconciliation. '
                'A gap means the question remains open. Arrows next to ranks show previous → current positions. '
                'A tie can shift a number without changing the research case.</p>'
                if rows[0].get("functional_profile") else ""))
            .replace("ORDER_CONTROLS", controls)
            .replace("COMBINATION_ROWS", "".join(cards)))
