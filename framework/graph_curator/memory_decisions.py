"""Read-only projections of documented reasons. No new ledger or inferred verdicts."""
import hashlib
import re

# Keep the original label and line even if its function is uncertain.
_ROLES = (
    ("premise", r"(?:my |load-bearing |my load-bearing |necessary |contributory |accessory )?premise\b|premessa\b"),
    ("trigger", r"revival_trigger|re-audit|reopen\b|riapertur"),
    ("boundary", r"confine|(?:evidence )?boundary|what survives|cosa non viene|what is rejected|what remains"),
    ("prior", r"original rejection|rejection|previous decision"),
    ("decision", r"check 20|verdict|verdetto|outcome|immediate outcome|conseguenza|decision|update|what reopened|what falls|why it is false"),
    ("alternative", r"unresolved|alternative|rival|deferred|next step|counterexample|objection|ipotesi alternativa"),
)
_SENSITIVE = re.compile(r"\b(?:proband\w*|patients?|pazient\w*|parents?|(?:mo|fa)ther|index case|"
                        r"participant\w*|individual with|private|confidential|germline sample)\b|@|/home/", re.I)


def dismissal(record):
    """Parse only named bullets inside this exact registry entry, including continuations."""
    rows = []
    lines = record.text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("> ####") and "REVIVAL_TRIGGER" in line:
            rows.append(dict(relation="decision", line=record.line+i, heading="Trigger review",
                             scope="registry", source_only=True))
        match = re.match(r"^\s*- (?:[^* ]+ )?\*\*(.+?)\*\*(.*)", line)
        if not match:
            continue
        label = match[1].replace("`", "").rstrip(":.")
        kind = next((name for name, pattern in _ROLES if re.match(pattern, label, re.I)), None)
        if not kind:
            continue
        j = i + 1
        while j < len(lines) and lines[j].startswith("  ") and not lines[j].lstrip().startswith("- "):
            j += 1
        text = " ".join(" ".join([match[2], *lines[i+1:j]]).split()).lstrip(": ")
        if not text and ":" in label:
            text = label.split(":", 1)[1].strip()
        if not text:
            text = label
        item = dict(relation=kind, heading=label, line=record.line+i, scope="registry")
        if _SENSITIVE.search(label + " " + text):
            item.update(heading=kind, source_only=True)
        else:
            item.update(text=text[:550], truncated=len(text)>550)
        if kind == "trigger":
            item["trigger_status"] = ("reviewed" if re.search("fired|scattat", label, re.I)
                                      else "replacement" if "sostitutivo" in label.lower()
                                      else "recorded")
        if kind == "premise":
            item["role"] = next((word for word in ("necessary", "contributory", "accessory")
                                 if word in label.lower()), "unspecified")
            if "load-bearing" in label.lower():
                item["role"] = "necessary"
        rows.append(item)
    return rows


def link_premises(g):
    """A premise belongs to a source passage. Reuse an ID only on that exact passage."""
    for node in list(g.nodes.values()):
        data = node["details"]
        notes = data.get("dismissal_steps", []) + data.get("dossier_notes", [])
        for note in notes:
            if note["relation"] not in ("premise", "assumption"):
                continue
            at = node["path"] + "#L" + str(note["line"])
            label = note.get("text") or "Premise recorded at source"
            key = "premise:" + hashlib.sha256((at + "\n" + label).encode()).hexdigest()[:20]
            note["premise_id"] = key
            g.node(key, "documented premise", label, node["path"], line=note["line"],
                   status="reported premise", details={"scope":note.get("scope", "dossier")})
            g.link(node["id"], key, "depends on assumption", at, note.get("role","unspecified"))


def attach(node):
    d = node["details"]
    rows = [{**r, "path":node["path"]} for r in d.get("dismissal_steps", ())]
    d["consultation"] = dict(decision=rows, assumptions=[r for r in rows if r["relation"]=="premise"],
                             triggers=[r for r in rows if r["relation"]=="trigger"])


def notes(node):
    from consultation import fields
    return fields(node).get("consultation", {})


def why(node, offset, limit):
    from consultation import compact, page
    d = notes(node)
    entries = []
    for name in ("assumptions", "objections", "checks", "decision"):
        for item in d.get(name, []):
            if item not in entries:
                entries.append(item)
    disposition = [r for r in d.get("decision", []) if r.get("relation") in ("boundary", "decision", "correction", "restriction", "comparator change")]
    return dict(record=compact(node), **page(entries, offset, limit),
                latest_recorded_note=disposition[-1] if disposition else None,
                families=d.get("families", []),
                scope="Recorded reasons and review leads. Dossier context can apply more broadly than this finding.")


def revival(records, node_id, query, offset, limit):
    from consultation import compact, page, ConsultationError
    terms = set(re.findall(r"[\w-]+", query.casefold())) - {"the","a","and","of","to","in","il","di","da","la","e"}
    if not node_id and not terms:
        raise ConsultationError("Provide a finding, a dismissal or a new observation to compare.")
    hits = []
    for node in ([records[node_id]] if node_id else records.values()):
        data = notes(node)
        routes = [r for r in data.get("decision", []) if r.get("relation") in
                  ("trigger", "reopen", "alternative", "unresolved", "deferred", "boundary", "decision") and
                  (node["kind"]=="dismissal_ledger" or r["relation"] in ("alternative", "reopen", "unresolved", "deferred"))]
        if not routes:
            continue
        exact = set(re.findall(r"[\w-]+", (node["label"]+" "+" ".join(r.get("text","") for r in routes)).casefold()))
        if terms and not terms & exact:
            continue
        changes = [r for r in routes if r["relation"]=="decision"]
        conditions = [r for r in routes if r["relation"] in ("trigger", "reopen")]
        hits.append(dict(record=compact(node), disposition=changes[-1] if changes else None,
                         matched=sorted(terms & exact), unmatched=sorted(terms-exact),
                         condition_coverage="indexed" if conditions else "no explicit condition indexed",
                         conditions=conditions,
                         limits=[r for r in routes if r["relation"] in ("boundary", "alternative", "unresolved", "deferred")],
                         history_id=node["id"]))
    hits.sort(key=lambda hit:(len(hit["unmatched"]),hit["record"]["id"]))
    return dict(**page(hits,offset,limit),scope="Review candidates only. Compare the original model, timing and "
                "endpoint. A word match never satisfies a trigger. Read history for the latest recorded scope.")


def counterfactual(records, node, premise, family, offset, limit):
    from consultation import ConsultationError, compact, dependencies, page
    if family:
        if premise:
            raise ConsultationError("Choose either a premise ID or an input family.")
        data = dependencies(records,node,family)
        return dict(**page(data.pop("items"),offset,limit),**data)
    keys = {r.get("premise_id") for r in notes(node).get("assumptions",[]) if r.get("premise_id")}
    if node["kind"] == "documented premise":
        keys.add(node["id"])
    if premise and premise not in keys:
        raise ConsultationError("Use an exact premise ID declared for this record.")
    if not premise and len(keys)>1:
        return dict(**page(sorted(keys),offset,limit),scope="Select one declared premise with query.")
    key = premise or next(iter(keys), None)
    affected = []
    if key:
        for other in records.values():
            d=notes(other)
            for item in d.get("assumptions",[]):
                if item.get("premise_id") == key:
                    affected.append(dict(record=compact(other),role=item.get("role","unspecified"),
                        scope=item.get("scope","unspecified"),source_line=item.get("line"),
                        other_premises=sorted({a["premise_id"] for a in d["assumptions"]
                                               if a.get("premise_id") and a["premise_id"]!=key}),
                        retained_inputs=d.get("families",[]),
                        boundaries=[r for r in d.get("decision",[]) if r.get("relation") in ("boundary", "decision", "correction", "restriction", "comparator change")],
                        reconsider=[r for r in d.get("decision",[]) if r.get("relation") in ("alternative", "reopen", "trigger", "unresolved", "deferred")]))
                    break
    return dict(premise=key, **page(sorted(affected,key=lambda x:x["record"]["id"]),offset,limit),
                scope="Review only the argument that needs this premise. Other inputs require separate review. "
                      "Withdrawal does not imply the opposite or reinstate a treatment.")
