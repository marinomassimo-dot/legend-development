"""Optional functional comparisons of public findings. No inferred graph edges."""
import re


def _pattern(words):
    return re.compile(r"\b(?:" + words + r")\b", re.I)


# Cues describe questions, never the sign or cause of a result.
_PHASES = {
    "initial": _pattern(r"first(?! (?:study|author|paper|day|week|month|year))|initial(?:ly)?|"
                        r"early(?! development)|baseline(?!-ready)|starting|resting|prim[oa]|iniziale|riposo"),
    "return": _pattern(r"restart\w*|return(?:s|ed|ing)?|recovery|recover(?:s|ed)?|refill\w*|"
                       r"replenish\w*|resum\w*|ripart\w*|recuper\w*|ripres[ao]|ricaric\w*"),
    "sustained": _pattern(r"follow(?:er|ers|ing pulses)|subsequent|later(?! paper| study)|late(?![- ]maturation)|"
                          r"last pulse|further pulses|second train|"
                          r"sustain\w*|repeat\w*|rundown|fatigu\w*|tenuta|successiv\w*|ripetut\w*|tardiv\w*"),
    "load": _pattern(r"during|workload|under demand|matched work|equal work|under load|train end|"
                     r"durante|sotto carico|lavoro|fine treno"),
}
_FUNCTIONS = {
    "inhibition": _pattern(r"inhibitory|inhibition|inhibiting|ipscs?|ipsps?|gaba(?:ergic)?|inibizi\w*|inibitori\w*"),
    "firing": _pattern(r"spikes?|spiking|firing|action potentials?|scaric\w*"),
    "release": _pattern(r"release|exocytosis|fusion|quantal|rilascio|esocitosi"),
    "response": _pattern(r"responses?|rispost[ae]"),
    "electrical response": _pattern(r"currents?|voltage|amplitudes?|mv|µv|pa|epsps?|fepsps?|corrente"),
    "energy": _pattern(r"atp|pcr|phosphocreatine|energetic|energy|energia|fosfocreatina"),
    "clearance": _pattern(r"clearance|uptake|extrusion|clear(?:ed|ing)?|ricaptazione|estrusione"),
    "output": _pattern(r"output|performance|force|function|signal|efficacy|prestazione|funzione"),
    "redox": _pattern(r"redox|glutathione|gsh|nadph|glutatione"),
    "supply": _pattern(r"reserve|reserves|buffering|refill\w*|replenish\w*|availability|riserva|disponibilit[aà]"),
    "transport": _pattern(r"transport|trafficking|motility|cargo|trasporto"),
}
_DECLINE = _pattern(r"decay(?:s|ed)(?! (?:constant|kinetics|time))|declin(?:e|es|ed)|falls?|fell|"
                    r"drops?|dropped|wanes?|fades?|decad[ea]|cal[oa]|ced[ei]")
_SEQUENCE = _pattern(r"restart|first return|first response|followers?|subsequent pulses?|later responses?")

_QUALITY = _pattern(r"quality|qc|acceptance|accepted|rejected|observability|visibility|osservabilit[aà]")
_RATIO = _pattern(r"ratio|fraction|normalized|relative to|rapporto|frazione")
_GUARDS = {
    "observability": "Check rejected fits and command counts before interpreting absent output.",
    "ratio": "Compare absolute values and the starting denominator before transferring a ratio.",
    "energy": "Check time and matched work. ATP abundance alone does not measure output.",
    "redox": "Distinguish antioxidant pool size from recycling during activity.",
    "release": "Distinguish release per arrival from recruitment and receiver response.",
    "inhibition": "Check native target suppression separately from presynaptic activity.",
    "firing": "Somatic firing alone cannot establish terminal output.",
}
_SCOPE = ("Candidate comparisons from finding and endpoint wording. Compare phases, direction, "
          "sample overlap and readout before transfer. Word matches do not establish order, "
          "replication or mechanism.")


def _profile(text):
    phases = {name for name, rx in _PHASES.items() if rx.search(text)}
    functions = {name for name, rx in _FUNCTIONS.items() if rx.search(text)}
    if _QUALITY.search(text):
        functions.add("observability")
    if _RATIO.search(text):
        functions.add("ratio")
    start = _PHASES["return"].search(text) or _PHASES["initial"].search(text)
    if start and _DECLINE.search(text[start.end():].split(". ")[0]):
        phases.add("sustained")
    return phases, functions


def _terms(node):
    d = node.get("details", node)
    # Do not invent a sequence by joining a claim to its endpoint question.
    a, b = _profile(node.get("label", "")), _profile(d.get("endpoint") or "")
    return a[0] | b[0], a[1] | b[1]


def _families(node):
    d = node.get("details", node)
    return set(d.get("evidence_sets") or (d.get("consultation") or {}).get("families") or [])


def _sources(families):
    """Navigation hints for known release spellings, never claims of shared samples."""
    for name in families:
        if re.fullmatch(r"allen-(?:r21|synphys-(?:r21|r2-1|21-mouse-v1-(?:coarse|patchseq)))", name):
            yield "Allen SynPhys r2.1"
        elif match := re.match(r"(gse[0-9]+)(?:-|$)", name, re.I):
            yield match[1].upper()
        else:
            yield name


def analogies(records, node_id, query, offset, limit):
    """Match two phases across readouts, or one functional readout with compatible timing."""
    from consultation import compact, ConsultationError

    if offset < 0 or not 1 <= limit <= 30:
        raise ConsultationError("Choose nonnegative offset and limit 1–30")
    anchor = records.get(node_id) if node_id else None
    if node_id and not anchor:
        raise ConsultationError("Unknown ID for functional comparison")
    query = (query or "").strip()
    if not anchor and not query:
        raise ConsultationError("Supply a finding or functional question")
    phases, functions = _profile(query) if query else _terms(anchor)
    inputs = _families(anchor) if anchor else set()
    reference = set(_sources(inputs))
    if len(phases) < 2 and not functions - {"ratio"}:
        return dict(items=[], total=0, offset=offset, omitted=0,
                    scope="No supported functional or temporal cues. Try direct search.")
    hits = []
    for key, node in records.items():
        if key == node_id or node.get("kind") != "classified finding":
            continue
        p, f = _terms(node)
        shared = phases & p
        common = functions & f
        # A ratio, a gene name or a single time word cannot establish an analogy.
        sequence = _SEQUENCE.search(node["label"])
        if len(phases) >= 2:
            if len(shared) < 2 or not (sequence or f - {"ratio"}):
                continue
        elif not (common - {"ratio"} and (not phases or shared)):
            continue
        row = compact(node)
        families = _families(node)
        guard = next((_GUARDS[name] for name in _GUARDS if name in f),
                     "Verify absolute output at comparable times and workload.")
        row.update(phases=sorted(shared), unmatched_phases=sorted(phases - shared),
                   functions=sorted(f), shared_functions=sorted(common),
                   unmatched_functions=sorted(functions - f),
                   families=sorted(families), shared_inputs=sorted(inputs & families),
                   source_hints=sorted(set(_sources(families))),
                   transfer_check=guard)
        if anchor:
            d = anchor.get("details", anchor)
            differences = [k for k in ("context", "endpoint")
                           if row.get(k) and d.get(k) and row[k] != d[k]]
            row["different_fields"] = differences
            row["overlap"] = ("shared" if inputs & families else
                              "possible common source" if reference.intersection(row["source_hints"]) else
                              "no declared overlap" if inputs and families else "unknown")
        # Text coverage orders navigation only. Interleave families within each tier.
        tier = (("observability" in f) != ("observability" in functions),
                "ratio" in f and "ratio" not in functions,
                row.get("epistemic_status") != "DATA", -len(shared), not common)
        hits.append((tier, not sequence, key, row))
    seen, ordered = reference, []
    for tier, indirect, key, row in sorted(hits):
        family = set(row["source_hints"])
        ordered.append((tier, bool(family & seen), indirect, key, row))
        seen.update(family)
    page = [x[-1] for x in sorted(ordered)[offset:offset + limit]]
    return dict(items=page, total=len(hits), offset=offset, omitted=len(hits)-len(page), scope=_SCOPE)
