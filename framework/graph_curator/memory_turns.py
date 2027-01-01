"""Short, source-linked views of recorded combination decisions."""


def _delivery_events(review, key):
    """Sparse delivery history has its own clock. Edition numbers repeat across days."""
    delivery = review.get("delivery") or {}
    entry = next((item for item in delivery.get("rows", []) if item["id"] == key), None)
    if entry is None:
        return [], None
    method = delivery.get("method", {})
    history = entry.get("delivery_history", [])
    events = [dict(event) for event in history]
    stamp = method.get("updated_at")
    if stamp and events and events[-1].get("updated_at") == stamp:
        current = events[-1]
    else:
        current = {"updated_at": stamp, "edition": method.get("version"),
                   "prior": entry.get("previous_delivery_rank")}
        events.append(current)
    current["version"] = method.get("version")
    for field in ("rank", "tier", "impact", "reason", "test", "delivery_penalty",
                  "mechanism_band", "transfer_sources"):
        if field in entry:
            current[field] = entry[field]
    return events, current


def _delivery_change(event, previous):
    result = dict(event)
    result["previous_rank"] = result.pop("prior", None)
    result["rank_changed"] = (result["previous_rank"] != event["rank"]
                              if "prior" in event and "rank" in event
                              and event.get("status") != "New" else None)
    result["previous_tier"] = previous.get("tier") if previous else None
    result["tier_changed"] = (result["previous_tier"] != event["tier"]
                              if result["previous_tier"] and event.get("tier") else None)
    result["missing"] = [field for field in ("updated_at", "impact", "reason", "test",
                                            "delivery_penalty") if field not in event
                         or (field != "delivery_penalty" and not event[field])]
    return result


def _at_move(record, event, sparse):
    """Prefer a dated original. Keep absent, explicit null and conflicting evidence distinct."""
    if record.get("match") != "exact":
        return None, record["match"]
    if (not event.get("updated_at") or record.get("updated_at") != event["updated_at"]
            or record["base_rank"] != event["rank"]):
        return None, "conflict"
    original = dict(record, edition=event["edition"])
    if "previous_delivery_rank" in original:
        original["prior"] = original.pop("previous_delivery_rank")
    if sparse:
        if any(sparse[k] != original[k] for k in ("rank", "tier", "impact") if k in sparse and k in original):
            return None, "conflict"
        if "status" in sparse:
            original["status"] = sparse["status"]
    state = "absent" if "impact" not in original else "null" if original["impact"] is None else "recorded"
    return _delivery_change(original, {"tier": original.get("previous_tier")}), state


def _new_tie(review, item):
    """Report a single observed insertion, separately from the author's judgment."""
    prior = item.get("previous_edition") or {}
    day, edition = item.get("reviewed"), item.get("edition")
    if (item.get("change") != "Carried forward" or not day or day != prior.get("reviewed")
            or not isinstance(edition, int) or prior.get("edition") != edition - 1
            or not item.get("previous_rank") or item["rank"] != item["previous_rank"] + 1):
        return None
    before, after = {}, {}
    candidates = []
    for row in review["ranking"]:
        events = [*row.get("history", []), row]
        for index, event in enumerate(events):
            if event.get("reviewed") != day or event.get("edition") not in (edition - 1, edition):
                continue
            group = after if event["edition"] == edition else before
            if row["id"] in group or "rank" not in event:
                return None
            group[row["id"]] = event["rank"]
            if group is after and not index and event.get("change") == "New":
                candidates.append(row)
    if len(candidates) != 1 or not before:
        return None
    entrant, = candidates
    rank = after[entrant["id"]]
    if (not rank or rank >= item["previous_rank"] or rank not in before.values()
            or set(after) != set(before) | {entrant["id"]} or entrant["id"] in before):
        return None
    if any(after[key] != (old + (old > rank) if old else old) for key, old in before.items()):
        return None
    return dict(id=entrant["id"], label=entrant.get("label") or " + ".join(entrant["components"]),
                tied_rank=rank)


def turning_points(review, row, offset, limit):
    """Return newest decisions first, with offsets into the complete mechanism history."""
    from consultation import combination_history, page
    from combinations import comparator_arms

    history = combination_history(review, row)
    events, current = _delivery_events(review, row["id"])
    archived = {r["index"]: r["delivery_at_move"]
                for r in review.get("consultation_history", {}).get(row["id"], []) if "delivery_at_move" in r}
    by_time = {}
    unmatched = []
    previous = None
    for event in events:
        item = _delivery_change(event, previous)
        previous = event
        if event.get("updated_at"):
            by_time[event["updated_at"]] = item
        else:
            unmatched.append({"delivery": item})

    pairs = {frozenset(r["components"]): r["id"] for r in review["ranking"]
             if len(r["components"]) == 2}
    items = []
    for index, event in enumerate(history):
        prior = history[index + 1] if index + 1 < len(history) else None
        delivery = by_time.pop(event.get("updated_at"), None)
        if index == 0 and current and not current.get("updated_at"):
            # The current row is explicit even in an export without a clock.
            delivery = unmatched.pop()["delivery"]
        record = archived.get(len(history) - 1 - index)
        if record is not None:
            delivery, state = _at_move(record, event, delivery)
        changed = event.get("changed_fields", [])
        core = [k for k in ("assessment", "limit", "test") if k in changed]
        judgment = event.get("change")
        decision = judgment in ("Strengthened", "Weakened", "Unresolved") and (
            not prior or judgment != prior.get("change")
            or (judgment != "Unresolved" and "reason" in changed))
        delivery_turn = delivery and (delivery["rank_changed"] or delivery["tier_changed"]
                                     or delivery.get("status") in ("New", "Strengthened", "Weakened"))
        if index and prior and record is None and not (event.get("rank_changed") or core or decision or delivery_turn):
            continue
        item = {k: event.get(k) for k in ("reviewed", "edition", "updated_at", "rank",
                                          "change", "assessment", "reason", "limit", "test")}
        item.update(history_offset=index, previous_rank=prior.get("rank") if prior else None,
                    previous_change=prior.get("change") if prior else None,
                    rank_changed=event.get("rank_changed"), changed_fields=changed,
                    before={k: prior[k] for k in core} if prior else {},
                    missing=[k for k in ("assessment", "reason", "limit", "test") if not event.get(k)],
                    delivery=delivery)
        if prior:
            item["previous_edition"] = {k: prior.get(k) for k in ("reviewed", "edition", "updated_at")}
        if record is not None:
            item["delivery_impact_status"] = state
        if delivery is None:
            item["missing"].append("delivery")
        if index == 0:
            item["alternatives"] = comparator_arms(row, pairs)
            item["comparison"] = row.get("functional_profile", {}).get("comparison")
        items.append(item)
    items.extend({"delivery": event} for _, event in sorted(by_time.items(), reverse=True))
    items.extend(reversed(unmatched))
    # Keep pagination untouched. Summaries reference existing events, never extra observations.
    result = page(items, offset, limit)
    if offset == 0:
        recent = []
        for point in items:
            if not point.get("rank_changed"):
                continue
            summary = {k: point.get(k) for k in ("history_offset", "reviewed", "updated_at",
                      "edition", "previous_rank", "rank", "rank_changed", "change", "reason", "previous_edition")}
            delivery = point.get("delivery") or {}
            summary["delivery_impact"] = delivery.get("impact")
            if "delivery_impact_status" in point:
                summary["delivery_impact_status"] = point["delivery_impact_status"]
                summary["delivery"] = delivery or None
            entry = _new_tie(review, point)
            if entry:
                summary["new_tie"] = entry
            recent.append(summary)
            if len(recent) == 2:
                break
        result["recent_rank_changes"] = recent
        # Delivery may move independently while the mechanism retains its rank.
        separate = []
        for point in items:
            delivery = point.get("delivery") or {}
            if (point.get("rank_changed") is False and delivery.get("match") == "exact"
                    and (delivery["rank_changed"] or delivery["tier_changed"])):
                separate.append({k: point[k] for k in ("history_offset", "updated_at", "edition",
                                 "rank_changed", "delivery", "delivery_impact_status")})
                if len(separate) == 2:
                    break
        if separate:
            result["recent_delivery_only_changes"] = separate
    result["scope"] = ("Current and first records, changes in rank, assessment, limit or test, "
                       "selected judgment and delivery changes. Field changes may be editorial. "
                       "Missing delivery means no matching event in this export. "
                       "For full sources and intervening reviews use history_offset in history. "
                       "Delivery joins by exact UTC or explicit current row. Other delivery records "
                       "are separate. Alternatives are current catalogue entries, not experimental arms.")
    return result
