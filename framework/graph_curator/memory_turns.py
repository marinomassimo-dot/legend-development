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


def turning_points(review, row, offset, limit):
    """Return newest decisions first, with offsets into the complete mechanism history."""
    from consultation import combination_history, page
    from combinations import comparator_arms

    history = combination_history(review, row)
    events, current = _delivery_events(review, row["id"])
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
        changed = event.get("changed_fields", [])
        core = [k for k in ("assessment", "limit", "test") if k in changed]
        judgment = event.get("change")
        decision = judgment in ("Strengthened", "Weakened", "Unresolved") and (
            not prior or judgment != prior.get("change")
            or (judgment != "Unresolved" and "reason" in changed))
        delivery_turn = delivery and (delivery["rank_changed"] or delivery["tier_changed"]
                                     or delivery.get("status") in ("New", "Strengthened", "Weakened"))
        if index and prior and not (event.get("rank_changed") or core or decision or delivery_turn):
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
        if delivery is None:
            item["missing"].append("delivery")
        if index == 0:
            item["alternatives"] = comparator_arms(row, pairs)
            item["comparison"] = row.get("functional_profile", {}).get("comparison")
        items.append(item)
    items.extend({"delivery": event} for _, event in sorted(by_time.items(), reverse=True))
    items.extend(reversed(unmatched))
    result = page(items, offset, limit)
    result["scope"] = ("Current and first records, changes in rank, assessment, limit or test, "
                       "selected judgment and delivery changes. Field changes may be editorial. "
                       "Missing delivery means no matching event in this export. "
                       "For full sources and intervening reviews use history_offset in history. "
                       "Delivery joins by exact UTC or explicit current row. Other delivery records "
                       "are separate. Alternatives are current catalogue entries, not experimental arms.")
    return result
