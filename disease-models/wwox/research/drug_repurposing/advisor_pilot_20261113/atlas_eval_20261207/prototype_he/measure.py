#!/usr/bin/env python3
"""Measure the prototype against the current search and open on the six evaluation tasks.

    python3 disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/atlas_eval_20261207/prototype_he/measure.py [--keys ids.json] [--rev <commit>]

Two queries per task, both fixed before any key was seen: the task text verbatim, and the short
query below. `--keys` is {"T1": ["node id or path fragment", ...]} and stays outside the repository.
"""
from __future__ import annotations

import argparse
import copy
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import atlas_pack as ap  # noqa: E402

sg = ap.sg
SHORT = {"T1": "PMID 30290271", "T2": "parvalbumin cell counts Wwox", "T3": "perampanel PMID 35654603", "T4": "PMID 34268881",
         "T5": "chloride gradient GABA-A polarity", "T6": "GSK-3 myelination hypothesis"}


def current(graph, safe, query, limit):
    """What `search` then `open` of every hit would print; `crash` says whether the unmodified graph raises."""
    try:
        sg.search(graph, query)
        crash = False
    except AttributeError:
        crash = True
    hits = sg.search(safe, query)
    ids = [n["id"] for n in hits[:limit]]
    listing = sg.render_text({"commit": safe["commit"], "matched": len(hits), "shown": len(ids), "items": [sg.concise(n) for n in hits[:limit]], "scope": sg.SCOPE})
    adjacent = sg.link_index(safe)
    opens = "".join(sg.render_text({"commit": safe["commit"], **safe["nodes"][i], "total_links": len(adjacent[i]), "links": adjacent[i][:10]}) for i in ids)
    return {"crash": crash, "hits": len(hits), "ids": ids, "text": listing + opens, "search_tokens": ap.cost(listing), "with_open_tokens": ap.cost(listing) + ap.cost(opens)}


def found(wanted, text):
    # Bounded on the right, so that a record id does not match a longer one (DL-MECH-03 in DL-MECH-034).
    return [w for w in wanted if re.search(re.escape(w) + r"(?![0-9A-Za-z_])", text, re.I)]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--keys", type=Path)
    parser.add_argument("--rev", default="HEAD")
    a = parser.parse_args(argv)
    tasks = json.loads((HERE.parent / "tasks.json").read_text(encoding="utf-8"))
    keys = json.loads(a.keys.read_text(encoding="utf-8")) if a.keys else {}
    graph = sg.graph_at(ap.ROOT, a.rev)
    safe = copy.deepcopy(graph)
    for node in safe["nodes"].values():
        node["status"] = ap.status_of(node)      # the one-line fix HE proposed, applied to a copy so the current search can be compared at all
    index = ap.Index(graph)
    print(f"commit {graph['commit'][:8]}")
    for task, text in tasks.items():
        for mode, query in (("short", SHORT[task]), ("verbatim", text)):
            wanted = keys.get(task, [])
            old = current(graph, safe, query, 10)
            ranked, _ = index.search(query)
            rows = [("current search+open 10", old["with_open_tokens"], old["text"], f"hits {old['hits']}, search alone {old['search_tokens']} tok, crashes unfixed {old['crash']}")]
            wide = current(graph, safe, query, 25)
            rows.append(("current search+open 25", wide["with_open_tokens"], wide["text"], ""))
            rows.append(("new search 10", ap.cost(ap.search_text(index, query, 10)), ap.search_text(index, query, 10), f"hits {len(ranked)}"))
            rows.append(("new search 25", ap.cost(ap.search_text(index, query, 25)), ap.search_text(index, query, 25), ""))
            for budget in (1500, 3000, 6000, 12000):
                out = ap.pack(index, query, budget)
                marks = sum(1 for line in out.splitlines() if line.startswith("! "))
                quals = sum(1 for line in out.splitlines() if line.startswith("~ "))
                rows.append((f"pack {budget}", ap.cost(out), out, f"! {marks}, ~ {quals}"))
            print(f"== {task} {mode}")
            for name, tokens, out, note in rows:
                recall = f" recall {len(found(wanted, out))}/{len(wanted)}" if wanted else ""
                print(f"   {name:24s} {tokens:6d} tok{recall}  {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
