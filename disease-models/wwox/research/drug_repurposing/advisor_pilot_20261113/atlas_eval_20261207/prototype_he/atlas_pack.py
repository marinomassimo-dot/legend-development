#!/usr/bin/env python3
"""PROTOTYPE (HE, 2026-12-07): ranked search and a bounded context pack over the scientific graph.

Removable: delete this folder and nothing else changes. It imports the graph loader of
framework/scripts/scientific_graph.py and edits nothing. Not a gate, not a dependency, not
a routed tool; the Atlas evaluation of 2026-12-07 asked for it, adoption is not decided.

    python3 disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/atlas_eval_20261207/prototype_he/atlas_pack.py search "chloride gradient GABA-A"
    python3 disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/atlas_eval_20261207/prototype_he/atlas_pack.py pack "PMID 34268881" --max-tokens 3000

A hit is a lead, not evidence: open the source line before using it.
"""
from __future__ import annotations

import argparse
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
sys.path.insert(0, str(ROOT / "framework" / "scripts"))
import scientific_graph as sg  # noqa: E402
from scientific_graph_sources import compact  # noqa: E402

WORD = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
STOP = frozenset("""a about against all an and any are as at be been between both by can concern concerns could did do does each for from give has have how if in into is it its
list name names need needs of on one or other over that the their them there these they this those three to under was were what when where which while who why will with would
you your up out not no only also than then such role records record files file folders folder held contain""".split())
# Kinds that carry a decision rank above kinds that carry a pointer or a fragment.
LIGHT = {"source locator": 0.5, "relation candidate": 0.4, "bibliographic reference": 0.5, "tool": 0.5, "skill": 0.5, "experimental context": 0.4,
         "research section": 0.7, "dossier section": 0.7, "full_text_queue": 0.7, "literature_tracking_log": 0.7}
MARK = {"contradicts": "!", "qualifies": "~"}
DECISION_FIELDS = ("Impact on Working Model", "what changes the decision", "decision_at_stake_max200", "directional_summary", "decision", "next_step", "would_change",
                   "Working Model impact", "Status note", "Current status", "measured_result_note", "Transfer limit to WWOX", "REVIVAL_TRIGGER", "`REVIVAL_TRIGGER`",
                   "purpose", "snippet", "excerpt", "scope", "question", "uncertainty")


def tokens_of(text: str) -> list[str]:
    """Words, with a hyphenated word also split and joined (GSK-3 -> gsk-3, gsk3, gsk) and a plural also singular."""
    out = []
    for word in WORD.findall(text.casefold()):
        forms = [word]
        if "-" in word:
            parts = word.split("-")
            forms += ["".join(parts)] + [p for p in parts if len(p) > 2]
        for form in forms:
            out.append(form[:-1] if len(form) > 4 and form.endswith("s") and not form.endswith("ss") else form)
    return out


def query_terms(query: str) -> list[str]:
    seen = []
    for word in WORD.findall(query.casefold()):
        if word in STOP or (len(word) < 3 and not word.isdigit()):
            continue
        form = word.replace("-", "")
        form = form[:-1] if len(form) > 4 and form.endswith("s") and not form.endswith("ss") else form
        if form != "pmid" and form not in seen:
            seen.append(form)
    return seen


def status_of(node) -> str:
    return compact(node.get("status") or "")      # one node of the live graph has a list here, which crashes the current search


class Index:
    def __init__(self, graph):
        self.g = graph
        self.nodes = graph["nodes"]
        self.adj = sg.link_index(graph)
        self.docs, df = {}, Counter()
        for ident, n in self.nodes.items():
            tf = Counter(tokens_of(" ".join((compact(n["details"]), status_of(n), n["kind"]))))
            for tok in tokens_of(n["label"] + " " + ident):
                tf[tok] += 3
            self.docs[ident] = tf
            df.update(tf.keys())
        self.df = df
        self.length = {i: sum(tf.values()) for i, tf in self.docs.items()}
        self.mean = sum(self.length.values()) / max(1, len(self.docs))

    def named(self, query: str) -> list[str]:
        """Nodes the query names outright: a PMID, or a compound by its label."""
        found = [f"PMID:{p}" for p in re.findall(r"\b\d{7,9}\b", query) if f"PMID:{p}" in self.nodes]
        words = set(WORD.findall(query.casefold()))
        found += [i for i, n in self.nodes.items() if n["kind"] == "compound" and n["label"].casefold() in words]
        return found

    def search(self, query: str):
        """(ranked [(score, id)], terms with no match). BM25 over every node; one absent term never empties the result."""
        terms = query_terms(query)
        total = len(self.docs)
        unmatched = [t for t in terms if not self.df.get(t)]
        score, best = defaultdict(float), {}
        for t in terms:
            if t in unmatched:
                continue
            idf = math.log(1 + (total - self.df[t] + 0.5) / (self.df[t] + 0.5))
            for ident, tf in self.docs.items():
                f = tf.get(t)
                if not f:
                    continue
                value = idf * f * 2.2 / (f + 1.2 * (0.25 + 0.75 * self.length[ident] / self.mean)) * LIGHT.get(self.nodes[ident]["kind"], 1.0)
                score[ident] += value
                if value > best.get(t, (0, ""))[0]:
                    best[t] = (value, ident)
        # A record that names something the query names outright is a hit even when it shares no word with it.
        named = self.named(query)
        top = max(score.values(), default=1.0)
        for ident in named:
            score[ident] += 3 * top
            for other, _direction, _relation, _basis, _note in self.adj.get(ident, ()):
                score[other] += top * LIGHT.get(self.nodes[other]["kind"], 1.0) / (1 + math.log10(max(1, len(self.adj[ident]))) / 4)
        ranked = sorted(((s, i) for i, s in score.items()), key=lambda pair: (-pair[0], pair[1]))
        # Per-term guarantee: the best node of every matched term is within the first ten.
        head = [i for _, i in ranked[:10]]
        missing = [(score[i], i) for _, i in best.values() if i not in head]
        if missing:
            keep = [pair for pair in ranked[:10 - len(set(missing))]]
            rest = [pair for pair in ranked if pair not in keep and pair not in missing]
            ranked = keep + sorted(set(missing), key=lambda pair: -pair[0]) + rest
        return ranked, unmatched

    def decision(self, ident: str, width: int = 200) -> str:
        details = self.nodes[ident]["details"]
        for name in DECISION_FIELDS:
            value = details.get(name)
            if value:
                text = " ".join(compact(value).split())
                first = re.split(r"(?<=[.;])\s", text)[0]
                return (first if len(first) >= 40 else text)[:width]
        return ""

    def contrary(self, seeds: list[str], terms: list[str], named: list[str]):
        """! and ~ pairs of the papers that the seeds are or link to. These links join two locators of one paper, so one hop from a record never reaches them."""
        papers = {}
        for rank, ident in enumerate(seeds):
            around = [ident] + [o for o, *_ in self.adj.get(ident, ())]
            for other in around:
                match = re.match(r"PMID:\d+", other)
                if match:
                    papers.setdefault(match.group(0), rank)
        pairs = []
        for a, b, relation, _basis, _note in self.g["edges"]:
            if relation not in MARK:
                continue
            paper = re.match(r"PMID:\d+", a)
            direct = a in seeds or b in seeds
            if not direct and (not paper or paper.group(0) not in papers):
                continue
            overlap = len(set(terms) & (set(self.docs[a]) | set(self.docs[b])))
            relevant = direct or overlap > 0 or bool(paper and paper.group(0) in named)
            order = (not relevant, not direct, MARK[relation] != "!", -overlap, papers.get(paper.group(0) if paper else "", 0), a, b)
            pairs.append((order, a, b, relation, relevant))
        return [(a, b, relation, relevant) for _, a, b, relation, relevant in sorted(pairs)]


def cost(text: str) -> int:
    return (len(text) + 3) // 4      # an estimate; no provider tokenizer here


def node_line(index: Index, ident: str) -> str:
    n = index.nodes[ident]
    return f"{ident} | {n['kind']} | {status_of(n)[:60] or '-'} | {n['label'][:110]}"


def pack(index: Index, query: str, max_tokens: int = 3000, links: int = 6) -> str:
    ranked, unmatched = index.search(query)
    if not ranked:
        return f"commit {index.g['commit'][:8]}\nNO MATCH for any term of: {query}"
    chosen = [i for _, i in ranked[:max(25, max_tokens // 60)]]      # a larger budget looks further down the ranking
    terms = query_terms(query)
    spare = max_tokens - 200      # header, section titles and the closing line
    contrary_lines, contrary_shown = [], 0
    pairs = index.contrary(chosen, terms, index.named(query))
    for a, b, relation, relevant in pairs:
        if not relevant:
            continue
        n = index.nodes[a]
        line = (f"{MARK[relation]} {a} {relation} {b}\n    {n['label'][:90]} :: {index.decision(a, 140)}\n"
                f"    against: {index.nodes[b]['label'][:90]}\n    source: {n['path']}:{n['line']}")
        if cost(line) > spare or sum(map(cost, contrary_lines)) + cost(line) > max_tokens * 0.4:
            continue
        contrary_lines.append(line)
        contrary_shown += 1
        spare -= cost(line)
    records, links_omitted, records_omitted = [], 0, []
    for ident in chosen:
        n = index.nodes[ident]
        edges = index.adj.get(ident, [])
        shown = sorted((e for e in edges if not e[2].startswith("in context:")), key=lambda e: (e[2] not in MARK, -LIGHT.get(index.nodes[e[0]]["kind"], 1.0), e[0]))[:links]
        block = [node_line(index, ident)]
        why = index.decision(ident)
        if why:
            block.append(f"    says: {why}")
        block.append(f"    source: {n['path']}:{n['line']}" + (f" #{n['anchor']}" if n["anchor"] and len(n["anchor"]) < 60 else ""))
        for other, direction, relation, _basis, _note in shown:
            block.append(f"    {MARK.get(relation, '-')} {'->' if direction == 'out' else '<-'} {relation}: {other}")
        block = "\n".join(block)
        if cost(block) > spare:
            records_omitted.append(ident)
            continue
        records.append(block)
        spare -= cost(block)
        links_omitted += len(edges) - len(shown)
    head = [f"commit {index.g['commit'][:8]} | query: {query[:120]}",
            f"hits {len(ranked)}; records shown {len(records)}, omitted by budget {len(records_omitted)} of the first {len(chosen)}; "
            f"links not listed {links_omitted}; ! and ~ pairs shown {contrary_shown} of {len(pairs)}"]
    if unmatched:
        head.append("terms with no match anywhere: " + ", ".join(unmatched))
    out = head + (["== contrary (!) and qualifying (~) =="] + contrary_lines if contrary_lines else ["== no ! or ~ link in reach of these hits =="]) + ["== records =="] + records
    if records_omitted:
        names = []
        for ident in records_omitted:
            if cost(", ".join(names + [ident])) > spare + 40:
                break
            names.append(ident)
        rest = len(records_omitted) - len(names)
        out.append("omitted records: " + ", ".join(names) + (f" and {rest} more" if rest else ""))
    return "\n".join(out)


def search_text(index: Index, query: str, limit: int = 10) -> str:
    ranked, unmatched = index.search(query)
    lines = [f"commit {index.g['commit'][:8]} | hits {len(ranked)}, shown {min(limit, len(ranked))}"]
    if unmatched:
        lines.append("terms with no match anywhere: " + ", ".join(unmatched))
    if not ranked:
        lines.append("NO MATCH")
    for _, ident in ranked[:limit]:
        why = index.decision(ident, 140)
        lines.append(node_line(index, ident) + (f"\n    says: {why}" if why else ""))
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--rev", default="HEAD")
    sub = parser.add_subparsers(dest="action", required=True)
    s = sub.add_parser("search")
    s.add_argument("query")
    s.add_argument("--limit", type=int, default=10)
    p = sub.add_parser("pack")
    p.add_argument("query")
    p.add_argument("--max-tokens", type=int, default=3000)
    a = parser.parse_args(argv)
    index = Index(sg.graph_at(a.root, a.rev))
    print(search_text(index, a.query, a.limit) if a.action == "search" else pack(index, a.query, a.max_tokens))
    return 0


if __name__ == "__main__":
    sys.exit(main())
