"""Compare explicit, phase-specific group sizes in public dossiers. No adjudication."""
from collections import defaultdict
import re

# A citation must follow its own PMID, either inside the label or after the link.
_BOUNDARY = re.compile(r"\bPMID\s*[:#]?\s*(\d{6,9})\b", re.I)
_FIG = re.compile(r"(?:\]\(https?://[^)]+\))?[\s,:;]*(Fig(?:ure)?s?\.?\s+"
                  r"\d{1,3}[a-z]\b(?:(?:,\s*(?:and\s+)?|\s+and\s+)\d{1,3}[a-z]\b)*"
                  r"(?:\s+(?:left|right))?)", re.I)
_PHASE = re.compile(r"\b(?:(post[- ]train|after (?:the |a )?(?:train|bursts?))"
                    r"|(during|within)[- ](?:the |a )?train)\b", re.I)
_WORDS = "zero one two three four five six seven eight nine ten eleven twelve".split()
_N = r"(?:[1-9]\d{0,5}|" + "|".join(_WORDS[1:]) + ")"
_PAIR = re.compile(r"(?<![.\w])(" + _N + r")\s+(?:and|versus|vs\.?)\s+(?:n\s*=\s*)?("
                   + _N + r")\b(?!\.\d)(?:\s+(cells?|slices?|mice|animals?|pairs?|trials?))?", re.I)
_PANEL = re.compile(r"\b\d{1,3}[a-z]\b", re.I)


def _number(s):
    return int(s) if s.isdigit() else _WORDS.index(s.lower())


def extract(body):
    """Project numeric metadata only. Never transfer counts across papers or sentences."""
    rows = []
    for line, text in enumerate(body.splitlines(), 1):
        for m in _BOUNDARY.finditer(text):
            fig = _FIG.match(text, m.end())
            if not fig or re.match(r"\s*[-–—]", text[fig.end():]):
                continue
            tail = re.sub(r"^\]\(https?://[^)]+\)", "", text[fig.end():])
            tail = re.split(r"\bPMID\b|\[|https?://|\bPMC\d+\b|\b(?:Fig(?:ure)?s?\.?|Tables?)\s+"
                            r"\d+[a-z]\b", tail, 1, flags=re.I)[0]
            base = dict(pmid=m[1], line=line, citation=fig[1],
                        panels=[v.upper() for v in _PANEL.findall(fig[1])])
            for sentence in re.split(r"(?<!vs)\.\s+|[;!?]", tail):
                phases = list(_PHASE.finditer(sentence))
                if len(phases) != 1:
                    continue
                phase = phases[0]
                pairs = list(_PAIR.finditer(sentence, phase.end()))
                if len(pairs) != 1:
                    continue
                pair = pairs[0]
                before = sentence[phase.end():pair.start()]
                if not pair[3] and not (re.search(r"\bgroups?\b.*\(\s*$", before, re.I)
                                        and re.match(r"\s*\)", sentence[pair.end():])):
                    continue
                rows.append(dict(base, phase="after" if phase[1] else "during",
                                 denominator=[_number(pair[1]), _number(pair[2])],
                                 unit=pair[3].lower() if pair[3] else "unspecified"))
    return rows


def attach(graph):
    """Use only the current public projection and explicitly declared dossier inputs."""
    for node in graph["nodes"].values():
        d = node.get("details", {})
        c = d.get("consultation")
        if not c or node.get("kind") != "classified finding":
            continue
        mentions = d.get("phase_mentions", c.get("phase_mentions", []))
        papers = set(c.get("papers", []))
        papers.update("PMID:" + s[5:] for s in c.get("families", []) if s.startswith("pmid-"))
        kept = [r for r in mentions if "PMID:" + r["pmid"] in papers]
        if kept:
            c["phase_mentions"] = kept
        else:
            c.pop("phase_mentions", None)
    return graph


def _rows(records):
    seen = set()
    for node in records.values():
        d = node.get("details", node)
        c = d.get("consultation", {})
        for r in c.get("phase_mentions", []):
            key = (node["path"], r["line"], r["pmid"], r["citation"], r["phase"],
                   r["unit"], tuple(r["denominator"]))
            if key in seen:
                continue
            seen.add(key)
            receipts = [v["line"] for v in c.get("locators", []) if v.get("status") == "receipt mention"
                        and v.get("pmid") == r["pmid"] and v.get("line")]
            verified = {v["matched_panel"] for v in c.get("locators", [])
                        if v.get("status") == "verified" and v.get("receipt") and v.get("matched_panel")
                        and v.get("id", "").startswith("PMID:" + r["pmid"] + ":")
                        and node.get("line") == r["line"]}
            yield dict(r, panel_status={p: "verified" if p in verified else "cited" for p in r["panels"]},
                       path=node["path"], source_blob=c.get("source_blob", ""),
                       status="dossier mention", verification="denominator unverified",
                       receipt_lines=receipts, reading_depth=d.get("reading_depth", "unknown"))


def conflicts(records, node_id, query, offset, limit):
    """Filter after grouping. A narrow query must not hide an opposing denominator."""
    node = records.get(node_id, {})
    d = node.get("details", node)
    c = d.get("consultation", {})
    ids = {x["pmid"] for x in c.get("phase_mentions", [])}
    match = re.fullmatch(r"(?:PMID:|evidence-set:pmid-)?(\d{6,9})", node_id, re.I)
    if match:
        ids = {match[1]}
    rows = [r for r in _rows(records) if not node_id or r["pmid"] in ids]

    def group(r):
        return r["pmid"], tuple(sorted(r["panels"])), r["phase"], r["unit"]

    groups = defaultdict(set)
    for r in rows:
        groups[group(r)].add(tuple(r["denominator"]))
    terms = re.sub(r"\b(?:pmid|fig(?:ure)?s?\.?|phase|n)(?=\d|\b)[:= ]*", "", query.lower())
    terms = re.sub(r"\b(post|during|after) train\b", r"\1", terms).replace(",", " ").split()
    hits = []
    for r in rows:
        values = groups[group(r)]
        a, b = r["denominator"]
        tokens = {r["pmid"], r["phase"], r["unit"], f"{a}/{b}", *[p.lower() for p in r["panels"]]}
        tokens.update(("post-train", "post") if r["phase"] == "after" else ("during-train",))
        if all(t in tokens or t in r["path"].lower().split("/")[-1] for t in terms):
            hits.append(dict(r, discrepancy=len(values) > 1,
                             reported_pairs=[list(v) for v in sorted(values)]))
    hits.sort(key=lambda r: (r["pmid"], r["panels"], r["phase"], r["path"], r["line"]))
    items = hits[offset:offset + limit]
    reason = ("No linked phase-specific count pairs indexed" if not rows else
              "No indexed pair matches all filters" if not hits else
              "Offset beyond matches" if not items else "")
    return dict(items=items, total=len(hits), offset=offset, omitted=len(hits) - len(items),
                **({"reason": reason} if reason else {}),
                scope="Explicit dossier count pairs only. Compare the same PMID, cited panel set, phase and unit. "
                      "Joint citations do not establish an individual panel. A difference requires review of "
                      "units, group order, inclusion and caption. Missing coverage is inconclusive.")
