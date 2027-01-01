"""Build the static LEGEND atlas from a committed revision and its published research records."""

import argparse
from collections import defaultdict
import hashlib
import html
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import tempfile
import sys
from urllib.parse import quote

import combinations
from compound_page import compound_page
from paper_page import locate, summarize as locator_counts, page as paper_page
from rank_history import check_current, publish as publish_history
from catalog import Blobs, classify, keys, tree
from portal import publish
from published_inputs import DATA
from shared_annotations import project
from map_assets import publish as publish_map, source_for
import consultation
from evaluation_log import render as render_evaluations
from evaluate_public import evaluate
from records import declared_relations

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "framework/scripts"))
import scientific_graph as science

sys.path.insert(0, str(ROOT / "scripts"))
from public_release_gate import WIDENED, privacy_processes, scan_privacy_split

PARENTAL = WIDENED.parent      # a note, label or detail that names a parent is not published


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )


def add_revision_notice(path, out, revision):
    script = os.path.relpath(out / "aggiornamenti.js", path.parent)
    tag = f'<script defer src="{html.escape(script)}" data-revision="{revision}"></script>'
    content = path.read_text()
    end = content.rfind("</html>")
    if end == -1:
        raise ValueError("Missing end of HTML document in " + path.name)
    path.write_text(content[:end] + tag + content[end:])


def index_sources(db, root, files, laboratory):
    db.executescript("""
        create table src(id integer primary key,scope,path,mode,bytes,base);
        create table ref(src integer,key text,firstline integer);
        create table part(src integer,line integer,title text);
        create table directed(src integer,line integer,subject,predicate,object,qualifiers);
        create table change_log(seq,scope,path,seen,before_stamp,after_stamp);
    """)
    notes = {}
    blobs = Blobs(root)
    try:
        for path, src in sorted(files.items()):
            mode = classify(src)
            idx = db.execute(
                "insert into src values(null,?,?,?,?,?)",
                ("integrato", path, mode, src.size, ""),
            ).lastrowid
            if mode != "testo" or path.startswith(DATA.as_posix() + "/"):
                continue
            body = blobs.read(src).decode("utf-8-sig", errors="replace")
            refs = dict.fromkeys(keys(path), 1)
            register = (
                "/registries/" in path
                or path.startswith("ledger/")
                or path.endswith("_current.md")
            )
            for line, text in enumerate(body.splitlines(), 1):
                for key in keys(text):
                    refs.setdefault(key, line)
                if register and text.startswith(("# ", "## ", "### ", "#### ")):
                    db.execute(
                        "insert into part values(?,?,?)",
                        (idx, line, text.strip("# ").strip()[:240]),
                    )
            db.executemany(
                "insert into ref values(?,?,?)", ((idx, k, v) for k, v in refs.items())
            )
            if path.startswith("disease-models/wwox/") and path.endswith(
                (".tsv", ".csv")
            ):
                # Expose the declared triple with its line. The original table carries all additional columns.
                for line, sub, pred, target, _ in declared_relations(path, body):
                    db.execute(
                        "insert into directed values(?,?,?,?,?,?)",
                        (idx, line, sub, pred, target, "{}"),
                    )
    finally:
        blobs.close()
    for scope, path, mode, refs, note, _ in laboratory:
        idx = db.execute(
            "insert into src values(null,?,?,?,?,?)", (scope, path, mode, 0, "")
        ).lastrowid
        db.executemany("insert into ref values(?,?,?)", ((idx, key, 1) for key in refs))
        if note and not PARENTAL.search(note):
            notes[idx] = note
    db.execute("create index src_path on src(path)")
    db.execute("create index ref_source on ref(src)")
    return notes


def source_url(node):
    return "atlante-wwox.html#" + quote(node["id"], safe="")


def evidence_files(out, graph):
    exported = []
    by_paper = defaultdict(list)
    analyses = defaultdict(list)
    contrasts = defaultdict(list)
    corrections = defaultdict(list)
    for a, b, kind, basis, note in graph["edges"]:
        if kind == "analysis linked to study":
            result = graph["nodes"][a]
            required = {"context", "endpoint", "epistemic_status", "target_id", "evidence_scope"}
            if not required.issubset(result["details"]):
                continue
            analyses[b].append({
                "id": a, "finding": result["label"], "record": source_url(result),
                "source": source_for(result, graph["commit"]), **result["details"],
            })
        if kind == "located in paper":
            by_paper[b].append(a)
        if kind == "contradicts" and note and a != b:
            # a later entry declares, in its own words, that it corrects this one
            corrections[b].append({"id": a, "anchor": graph["nodes"][a]["anchor"], "words": note})
        if kind in ("contradicts", "qualifies"):
            edge = {
                "from": a,
                "to": b,
                "relation": kind,
                "basis": basis,
                "from_record": source_url(graph["nodes"][a]),
                "to_record": source_url(graph["nodes"][b]),
            }
            for paper_id in {":".join(ident.split(":")[:2]) for ident in (a, b)}:
                contrasts[paper_id].append(edge)
    publisher_sources = {}
    for node in graph["nodes"].values():
        source = node["details"].get("decision_evidence", {}).get("source", {})
        if source.get("locator"):
            publisher_sources[source["locator"]] = source
    for paper in graph["nodes"].values():
        derived = analyses.get(paper["id"], [])
        if (paper["kind"] != "paper evidence" and not derived) or not re.fullmatch(
            r"PMID:\d{6,9}", paper["id"]
        ):
            continue
        number = paper["id"].split(":")[1]
        exported.append(number)
        locators = [
            locate(graph["nodes"][node], source_url(graph["nodes"][node]), publisher_sources.get(node),
                   corrections.get(node))
            for node in dict.fromkeys(by_paper[paper["id"]])
        ]
        details = "fonti/PMID" + number + "-passaggi.json"
        html_page = "fonti/PMID" + number + ".html"
        pubmed = "https://pubmed.ncbi.nlm.nih.gov/" + number + "/"
        write_json(
            out / details,
            {"pmid": number, "revision": graph["commit"], "locators": locators},
        )
        (out / html_page).write_text(paper_page(number, locators, pubmed, derived))
        relations = list(
            {
                (r["from"], r["to"], r["relation"]): r for r in contrasts[paper["id"]]
            }.values()
        )
        examples = []
        for label in ("contradicts", "qualifies"):
            examples.extend([r for r in relations if r["relation"] == label][:3])
        write_json(
            out / "fonti" / ("PMID" + number + ".json"),
            {
                "pmid": number,
                "revision": graph["commit"],
                "pubmed": "https://pubmed.ncbi.nlm.nih.gov/" + number + "/",
                "record": source_url(paper),
                "derived_findings": derived,
                "locators_total": len(locators),
                "locators": locators[:5],
                "locator_counts": locator_counts(locators),
                "all_locators": details,
                "page": html_page,
                "qualified_or_contrary_edges_total": len(relations),
                "examples": examples,
            },
        )
    return sorted(exported)


def dossier_records(out, db, graph):
    """Export references declared by an associated dossier, separately from scored findings."""
    records = {}
    bibliography = {}
    for _, target, kind, _, _ in graph["edges"]:
        if kind != "catalogued dossier association":
            continue
        path = graph["nodes"][target]["path"]
        if path in records:
            continue
        record_id = hashlib.sha256(path.encode()).hexdigest()[:16]
        src = db.execute(
            """select id, scope from src where path=? and scope in ('integrato', 'SCI_CODEX')
               order by case scope when 'integrato' then 0 else 1 end limit 1""",
            (path,),
        ).fetchone()
        references = []
        if src:
            for key, firstline in db.execute(
                "select key, min(firstline) from ref where src=? and key like 'PMID:%' group by key order by key",
                (src[0],),
            ):
                pmid = key.removeprefix("PMID:")
                item = {
                    "pmid": pmid,
                    "pubmed": "https://pubmed.ncbi.nlm.nih.gov/" + pmid + "/",
                }
                if src[1] == "integrato":
                    item["line"] = firstline
                    item["source"] = (
                        "https://github.com/marinomassimo-dot/legend-development/blob/"
                        + graph["commit"]
                        + "/"
                        + quote(path)
                        + "#L"
                        + str(firstline)
                    )
                if (
                    key in graph["nodes"]
                    and graph["nodes"][key]["kind"] == "paper evidence"
                ):
                    item["evidence"] = "fonti/PMID" + pmid + ".json"
                references.append(item)
        bibliography[path] = references
        records[path] = {"id": record_id, "record": "dossiers/" + record_id + ".json"}
        write_json(
            out / records[path]["record"],
            {
                "revision": graph["commit"],
                "path": path,
                "scope": src[1] if src else None,
                "source_indexed": bool(src),
                "references": references,
                "reference_type": "PMIDs cited in the dossier. Check the original study to verify whether it supports a finding.",
                "catalogue": "catalogo.html?q=" + quote(path, safe=""),
            },
        )
    return records, bibliography


def research_context(graph):
    """Collect linked analyses from the screened graph, independently of scoring."""
    records = defaultdict(dict)
    for group, fid, kind, _, _ in graph["edges"]:
        if kind != "related research" or not group.startswith("working-compound:"):
            continue
        node = graph["nodes"][fid]
        d = node["details"]
        if not all(d.get(k) for k in ("evidence_scope", "context", "epistemic_status", "endpoint")):
            continue  # never project an unqualified claim
        records[group.removeprefix("working-compound:")][fid] = {
            "id": fid, "finding": node["label"], "record": source_url(node),
            "source": source_for(node, graph["commit"]),
            **{k: d[k] for k in ("epistemic_status", "context", "endpoint", "evidence_scope",
                                 "attribution", "version", "reading_depth", "evidence_sets") if k in d},
        }
    # A single finding per compound can still describe the very same samples.
    uses = defaultdict(set)
    owners = defaultdict(set)
    for name, items in records.items():
        for fid, item in items.items():
            for key in item.get("evidence_sets", []):
                uses[key].add(fid)
                owners[key].add(name)
    brief, full = {}, {}
    for name, items in records.items():
        inputs = {key for item in items.values() for key in item.get("evidence_sets", [])}
        shared = sorted(key for key in inputs if len(uses[key]) > 1 or len(owners[key]) > 1)
        elsewhere = {key: sorted(owners[key] - {name}) for key in shared if len(owners[key]) > 1}
        # Reuse the reviewed wording. Never shorten a caveat or guess which ones matter.
        limits = [
            {"id": fid, "limits": items[fid]["evidence_scope"]}
            for fid in sorted(items) if graph["nodes"][fid]["details"].get("show_limits")
        ]
        brief[name] = {"research_context": {
            **({"limits": limits} if limits else {}),
            "map_node": "working-compound:" + name, "finding_count": len(items),
            "findings_with_inputs": sum(bool(item.get("evidence_sets")) for item in items.values()),
            "declared_input_count": len(inputs), "shared_inputs": shared,
            "findings_without_inputs": sum(not item.get("evidence_sets") for item in items.values()),
            "scope": "Related questions only. Read the full compound card for limits. Findings can reuse samples.",
        }}
        full[name] = {**brief[name], "also_used_for": elsewhere, "related_findings": [items[k] for k in sorted(items)]}
    return brief, full


def dashboard(out, state, graph, dossier_index, bibliography, history, evidence_pmids, root=ROOT):
    e = html.escape
    goals = {"sviluppo": "Neurodevelopment", "crisi": "Post-spasm epilepsy"}
    compact, full = research_context(graph)
    grouped = defaultdict(dict)
    variants = defaultdict(lambda: defaultdict(dict))
    scenario_rankings = defaultdict(lambda: defaultdict(list))
    for n in graph["nodes"].values():
        r = n["details"]
        if n["kind"] != "private working rank":
            continue
        name, scenario, goal = r["compound"], r["scenario"], r["goal"]
        variants[name][scenario][goal] = {
            k: r[k]
            for k in (
                "rank",
                "score",
                "low",
                "high",
                "qualified",
                "specificita",
                "funzione",
                "copertura",
                "esposizione",
                "sicurezza",
                "fattibilita",
            )
        }
        variants[name][scenario][goal]["record"] = source_url(n)
        scenario_rankings[scenario][goal].append(
            {
                "compound": name,
                "label": n["label"],
                **compact.get(name, {}),
                "rank": r["rank"],
                "score": r["score"],
                "qualified": r["qualified"],
                "record": source_url(n),
            }
        )
        if scenario == "base":
            grouped[name][goal] = n
    for goals_for_scenario in scenario_rankings.values():
        for ranking in goals_for_scenario.values():
            ranking.sort(key=lambda row: int(row["rank"]))
    write_json(
        out / "scenari/indice.json",
        {
            "revision": state["revision"],
            "iteration": graph["working"]["iteration"],
            "ranking": scenario_rankings,
        },
    )
    dossier_links = defaultdict(list)
    for source, target, kind, basis, _ in graph["edges"]:
        if kind == "catalogued dossier association":
            dossier = graph["nodes"][target]
            dossier_links[source].append(
                {
                    **dossier_index[dossier["path"]],
                    "path": dossier["path"],
                    "basis": basis,
                    "catalogue": "catalogo.html?q=" + quote(dossier["path"], safe=""),
                }
            )
    groups = {}
    names = []
    card_urls = {}
    for compound, items in sorted(grouped.items()):
        name = hashlib.sha256(compound.encode()).hexdigest()[:16] + ".json"
        label = science.ranking_compound_label(compound)
        names.append({"compound": compound, "label": label, "record": "composti/" + name})
        card_urls[compound] = "composti/" + name.replace(".json", ".html")
        rows = {}
        for goal, node in items.items():
            rows[goal] = {**node["details"], "record": source_url(node)}
        check_current(history, graph["working"]["iteration"], compound, rows)
        write_json(
            out / "composti" / name,
            {
                "compound": compound,
                "label": label,
                "revision": state["revision"],
                "iteration": graph["working"]["iteration"],
                "goals": rows,
                **full.get(compound, {}),
                "dossiers": dossier_links.get("working-compound:" + compound, []),
            },
        )
        write_json(
            out / "sintesi" / name,
            {
                "compound": compound,
                "label": label,
                "revision": state["revision"],
                "iteration": graph["working"]["iteration"],
                "goals": {
                    goal: {
                        field: row[field]
                        for field in (
                            "rank",
                            "score",
                            "qualified",
                            "barrier",
                            "decision",
                            "decision_evidence",
                        )
                        if field in row
                    }
                    for goal, row in rows.items()
                },
                **compact.get(compound, {}),
                "full_record": "composti/" + name,
            },
        )
        write_json(
            out / "scenari" / name,
            {
                "compound": compound,
                "label": label,
                "revision": state["revision"],
                "iteration": graph["working"]["iteration"],
                **compact.get(compound, {}),
                "scenarios": variants[compound],
            },
        )
        (out / card_urls[compound]).write_text(
            compound_page(
                label,
                rows,
                dossier_links.get("working-compound:" + compound, []),
                bibliography,
                graph["working"]["iteration"],
                history["compounds"][compound],
                variants[compound],
                full.get(compound, {}),
            )
        )
    tables = []
    for key, title in goals.items():
        # Keep the scenario source order within ties in every projection.
        groups[key] = scenario_rankings["base"][key]
        rows = "".join(
            '<tr data-compound="' + e(row["compound"]) + '"><td>'
            + e(str(row["rank"]))
            + '</td><th scope="row"><a href="'
            + row["record"]
            + '">'
            + e(row["label"])
            + "</a></th><td>"
            + e(str(row["score"]))
            + '</td><td><a href="'
            + card_urls[row["compound"]]
            + '">'
            + ("Record and limits" if "research_context" in row else "Record")
            + "</a>"
            + "".join('<details><summary>Research limit</summary><a href="atlante-wwox.html#'
                      + quote(note["id"], safe="") + '">' + e(note["id"]) + "</a> · "
                      + e(note["limits"]) + "</details>"
                      for note in row.get("research_context", {}).get("limits", []))
            + "</td></tr>"
            for row in groups[key]
        )
        tables.append(
            "<section><h2>"
            + title
            + "</h2><table><thead><tr><th>Rank</th><th>Compound</th><th>Score / 100</th><th>Comparison</th></tr></thead><tbody>"
            + rows
            + "</tbody></table></section>"
        )
    brief = {
        "revision": state["revision"],
        "date": state["checked"],
        "iteration": graph["working"]["iteration"],
        "sources": state["scopes"],
        "nodes": len(graph["nodes"]),
        "edges": len(graph["edges"]),
        "evidence_pmids": evidence_pmids,
        "ranking": groups,
        "compounds": names,
    }
    review = combinations.read_reviews(root, state["revision"], graph["nodes"])
    review["consultation_history"] = consultation.history_limits(root / combinations.DIRECTORY, review)
    write_json(out / "combinations.json", review)
    brief["combinations"] = {"record": "combinations.json", "goal": review["goal"],
                             "reviewed": review["reviewed"], "updated_at": review["updated_at"],
                             "count": len(review["ranking"])}
    if "delivery" in review:
        brief["combinations"]["orders"] = ["base", "delivery"]
    write_json(out / "indice.json", brief)
    routes = {}
    for key, kind in (
        ("modello", "working_model"),
        ("filoni", "research strand"),
        ("prove", "evidence chain"),
        ("domande", "open question"),
        ("negativi", "dismissal_ledger"),
    ):
        records = [
            n
            for n in graph["nodes"].values()
            if n["kind"] == kind and (key != "domande" or n["status"] == "OPEN")
        ]
        routes[key] = {
            "total": len(records),
            "examples": [
                {
                    "title": n["label"],
                    "status": n["status"],
                    "record": source_url(n),
                    "source": n["path"],
                }
                for n in records[:3]
            ],
        }
    orientation = {
        "revision": state["revision"],
        "round": brief["iteration"],
        "catalogue": {
            "total": sum(state["scopes"].values()),
            "by_scope": state["scopes"],
            "record": "catalogo.html",
        },
        "graph": {
            "nodes": brief["nodes"],
            "relations": brief["edges"],
            "record": "atlante-wwox.html",
        },
        "ranking_history": {
            "first_round": min(map(int, history["sources"])),
            "latest_round": max(map(int, history["sources"])),
            "available_rounds": len(history["sources"]),
            "sources": "storia/fonti.json",
        },
        "verification": {
            "source_checks": "benchmark.json",
            "curator_reviews": "verifiche.html",
        },
        "curated_edges": state["curated_edges"],
        "research_context": {
            "compounds_with_findings": len(compact),
            "evidence_sets": sum(n["kind"] == "evidence set" for n in graph["nodes"].values()),
            "lookup": "Search legend_map by provenance. Open the full compound card for related findings and limits.",
        },
        "routes": routes,
        "counts": {
            goal: {
                "ranked": len(rows),
                "qualified": sum(
                    str(r["qualified"]).casefold() in ("yes", "sì", "si", "true")
                    for r in rows
                ),
            }
            for goal, rows in groups.items()
        },
    }
    unlinked = [
        n for n in names if not dossier_links.get("working-compound:" + n["compound"])
    ]
    curator_links = []
    for first, last, relation, basis, _ in graph["edges"]:
        if not (first.startswith("curatore:") and last.startswith("curatore:")):
            continue
        left, right = graph["nodes"][first], graph["nodes"][last]
        curator_links.append(
            {
                "subject": left["label"],
                "relation": relation,
                "object": right["label"],
                "source": basis,
                "record": source_url(left),
            }
        )
    write_json(
        out / "curatore.json", {"revision": brief["revision"], "links": curator_links}
    )
    orientation["curator_relations"] = {
        "total": len(curator_links),
        "record": "curatore.json",
    }
    orientation["missing_dossier_associations"] = unlinked
    gaps = ", ".join(
        '<a href="catalogo.html?q='
        + quote(n["compound"], safe="")
        + '">'
        + e(n["label"])
        + "</a>"
        for n in unlinked
    )
    gap_html = (
        "<details><summary>Dossier links to verify ("
        + str(len(unlinked))
        + ")</summary><p>Explicit dossier links for these compounds are pending. Open a name to search the catalog.</p><p>"
        + gaps
        + "</p></details>"
        if gaps
        else ""
    )
    orientation["memory_views"] = graph.get("memory_views", [])
    orientation["combinations"] = brief["combinations"]
    write_json(out / "orientamento.json", orientation)
    titles = {
        "modello": "WWOX model",
        "filoni": "Research strands",
        "prove": "Evidence chains",
        "domande": "Open questions",
        "negativi": "Reconsidered hypotheses",
    }
    panels = []
    for key, route in routes.items():
        items = "".join(
            '<li><a href="' + e(row["record"]) + '">' + e(row["title"]) + "</a></li>"
            for row in route["examples"]
        )
        panels.append(
            "<details><summary>"
            + titles[key]
            + " ("
            + str(route["total"])
            + ")</summary><ul>"
            + items
            + "</ul></details>"
        )
    qualifications = " · ".join(
        goals[k] + ": " + str(v["qualified"]) + " qualified out of " + str(v["ranked"])
        for k, v in orientation["counts"].items()
    )
    scope_names = {
        "integrato": "Repository documents and registers",
        "SCI_CODEX": "SCI_CODEX decisions",
        "ADV": "ADV reports and notes",
        "bibliografia": "Bibliographic attachment references",
    }
    scope_links = "".join(
        '<li><a href="catalogo.html?scope='
        + quote(key, safe="")
        + '&amp;q=">'
        + e(scope_names.get(key, key))
        + "</a> · "
        + format(state["scopes"][key], ",").replace(",", ".")
        + "</li>"
        for key in scope_names
        if key in state["scopes"]
    )
    template = (Path(__file__).parent / "pages.html").read_text()
    (out / "index.html").write_text(
        template.replace("RANKING_TABLES", "".join(tables))
        .replace("SOURCE_SCOPES", scope_links)
        .replace(
            "SOURCE_TOTAL", format(sum(state["scopes"].values()), ",").replace(",", ".")
        )
        .replace("ORIENTATION_LINKS", "".join(panels) + gap_html)
        .replace("QUALIFICATIONS", qualifications)
        .replace("UPDATE_DATE", e(combinations.clock_label(state["checked"])))
        .replace("ROUND_NUMBER", str(brief["iteration"]))
        .replace("NODE_COUNT", format(brief["nodes"], ",").replace(",", "."))
        .replace("EDGE_COUNT", format(brief["edges"], ",").replace(",", "."))
        .replace("RESILIENCE_PANEL", combinations.render(review, graph["nodes"]))
    )


def build(root, out):
    out.mkdir(parents=True, exist_ok=True)
    commit, files = tree(root, "HEAD")
    data = root / DATA
    graph = science.working_layer(science.graph_at(root, commit), root, data)
    graph.pop("finding_review", None)
    laboratory = [
        json.loads(line)
        for line in (data / "laboratory.jsonl").read_text().splitlines()
    ]
    versions = {row[1]: row[5] for row in laboratory if row[5]}
    annotated = project(graph, data / "annotations.jsonl", files, versions)
    graph.update(public_atlas=True, private_catalogue="catalogo.html")
    graph["working"]["directory"] = DATA.as_posix()
    for node in graph["nodes"].values():
        # Retain the finding, locator, qualifiers and route to the original source.
        for field in ("snippet", "excerpt"):
            node["details"].pop(field, None)
        case_description = node["kind"] == "source locator" and re.search(
            r"\b(?:proband|patients?|partecipant[ei]|pazient[ei]|index case|family|families|child with|individual with)\b",
            node["label"],
            re.I,
        )
        if PARENTAL.search(node["label"]) or case_description:
            node["label"] = (
                "Original study reference · "
                + node["path"].rsplit("/", 1)[-1]
                + " · "
                + node["anchor"]
            )
        node["details"] = {
            k: v
            for k, v in node["details"].items()
            if not PARENTAL.search(json.dumps([k, v], ensure_ascii=False))
        }
    # Build public views from screened fields and edges only.
    consultation.attach(graph)
    map_html = science.map_bytes(graph).replace(
        b"</header>",
        b'<a style="color:white" href="./">LEGEND Atlas</a><a style="color:white" href="catalogo.html">Source catalog</a></header>',
        1,
    )
    (out / "atlante-wwox.html").write_bytes(map_html)
    publish_map(out, graph, write_json)
    with sqlite3.connect(":memory:") as db:
        notes = index_sources(db, root, files, laboratory)
        state = {
            "public": True,
            "revision": commit,
            "semantic_nodes": len(graph["nodes"]),
            "curated_edges": annotated,
            "errors": [],
            "checked": subprocess.check_output(
                ["git", "show", "-s", "--format=%cI", commit], cwd=root, text=True
            ).strip(),
            "coverage": dict(db.execute("select mode,count(*) from src group by mode")),
            "scopes": dict(db.execute("select scope,count(*) from src group by scope")),
        }
        publish(
            db, root, out, graph, state, public_page=out / "catalogo.html", notes=notes
        )
        dossier_index, bibliography = dossier_records(out, db, graph)
    evidence_pmids = evidence_files(out, graph)
    history = json.loads((data / "rank_history.json").read_bytes())
    publish_history(out, state["revision"], history, write_json)
    dashboard(out, state, graph, dossier_index, bibliography, history, evidence_pmids, root)
    (out / "aggiornamenti.js").write_bytes(
        (Path(__file__).parent / "revision_notice.js").read_bytes()
    )
    write_json(
        out / "revisione.json",
        {
            "revision": state["revision"],
            "date": state["checked"],
            "round": graph["working"]["iteration"],
        },
    )
    for page in out.rglob("*.html"):
        if page.name != "verifiche.html":
            add_revision_notice(page, out, state["revision"])
    benchmark = evaluate(out, data, graph["working"]["iteration"])
    write_json(out / "benchmark.json", benchmark)
    evaluations = json.loads((data / "evaluations.json").read_text())
    write_json(out / "verifiche.json", evaluations)
    curator = json.loads((out / "curatore.json").read_bytes())
    (out / "verifiche.html").write_text(
        render_evaluations(evaluations, benchmark, curator["links"])
    )
    add_revision_notice(out / "verifiche.html", out, state["revision"])
    findings = []
    scan_privacy_split(out, findings, privacy_processes())
    blocks = [(f.code, f.path) for f in findings if f.severity == "BLOCK"]
    if blocks:
        raise ValueError(f"Public atlas release check: {blocks}")
    print(
        f"Atlas: {sum(state['scopes'].values())} sources, {len(graph['nodes'])} nodes, {len(graph['edges'])} edges, round {graph['working']['iteration']}",
        flush=True,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, nargs="?")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true", help="build into a temporary folder, run the release check on it and keep nothing")
    args = parser.parse_args()
    if bool(args.output) == args.check:
        parser.error("give an output folder, or --check")
    if args.check:
        with tempfile.TemporaryDirectory(prefix="legend-atlas-check-") as holder:
            build(args.root.resolve(), Path(holder) / "atlas")
    else:
        build(args.root.resolve(), args.output.resolve())
