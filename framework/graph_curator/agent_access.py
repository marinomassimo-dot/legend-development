"""Read-only MCP access to the same published evidence as the LEGEND website (MCP Python SDK v2)."""

import argparse
from collections import defaultdict
import json
import hashlib
import gzip
from functools import lru_cache
from pathlib import Path
import re
from urllib.error import HTTPError
from urllib.parse import quote, urljoin
from urllib.request import Request, urlopen

import consultation
from map_assets import OPTIONAL_FIELDS, bucket, record as map_record, source_for

PUBLIC = "https://marinomassimo-dot.github.io/legend-development/atlante/"


RANK_GOALS = {"crisi": "post-spasm epilepsy", "sviluppo": "development"}
RANK_SCENARIOS = {
    "base": "base",
    "meccanismo_preclinico": "preclinical mechanism",
    "accesso_e_fattibilita": "access and feasibility",
}


MEMORY_VIEWS = consultation.MEMORY_VIEWS


def capabilities(orientation, previous=False):
    """Report reader support separately from the features declared by the edition."""
    advertised = orientation.get("memory_views")
    declared = {v for v in advertised if isinstance(v, str)} if isinstance(advertised, (list, tuple)) else set()
    reader = list(consultation.VIEWS)
    memory = [view for view in MEMORY_VIEWS if view in declared and view in reader]
    missing = [view for view in MEMORY_VIEWS if view not in memory]
    return {
        "reader_views": reader,
        "memory_views": memory,
        "missing_memory_views": missing,
        "memory_edition": "declared" if advertised is not None else "legacy_or_undeclared",
        "comparison_available": previous,
        "comparison_requires": "A second pinned local edition",
        "scope": "Availability describes the edition. Check coverage on each record.",
    }


COMPARISON_FILES = ("revisione.json", "indice.json", "orientamento.json",
                    "mappa/indice.json", "combinations.json")


def validate_snapshot(data, revision):
    """Check all public comparison inputs before accepting a snapshot."""
    if not re.fullmatch("[0-9a-f]{40}", revision) or any(
            data.get(name, {}).get("revision") != revision for name in COMPARISON_FILES):
        raise consultation.ConsultationError("Incomplete or mixed Atlas snapshot")
    overview = data["orientamento.json"]
    nodes = data["mappa/indice.json"]["records"]
    ranking = data["combinations.json"]["ranking"]
    if (not nodes or len(nodes) != overview["graph"]["nodes"]
            or len(nodes) != data["indice.json"]["nodes"]
            or len(ranking) != overview["combinations"]["count"]
            or len(ranking) != data["indice.json"]["combinations"]["count"]
            or len({row["id"] for row in ranking}) != len(ranking)):
        raise consultation.ConsultationError("Incomplete Atlas comparison indexes")
    consultation.published_index(nodes)


def snapshot(directory, revision, digest):
    if not re.fullmatch("[0-9a-f]{40}", revision):
        raise consultation.ConsultationError("Invalid snapshot revision")
    payload = (directory / (revision + ".json.gz")).read_bytes()
    if hashlib.sha256(payload).hexdigest() != digest:
        raise consultation.ConsultationError("Atlas snapshot digest mismatch")
    data = json.loads(gzip.decompress(payload))
    validate_snapshot(data, revision)
    return data


class Atlas:
    def __init__(self, folder=None, previous=None):
        self.folder = folder
        self.previous = previous
        # Only the managed, versioned stdio package opts in automatically.
        package = Path(__file__).resolve().parent
        self.editions = (package.parent / "editions"
                         if not folder and not previous and re.fullmatch("[0-9a-f]{40}", package.name)
                         else None)
        self.expected_revision = None
        self._combination_cache = None

    def pin_local(self):
        """Refuse a browser-only export or a folder replaced during a session."""
        self.expected_revision = self.read("revisione.json")["revision"]
        if not self.expected_revision:
            raise consultation.ConsultationError("The local Atlas needs a revision")
        self.read("indice.json")

    def read(self, name):
        if not re.fullmatch(
            r"(?:mappa/(?:indice|[0-9a-f]{2})|revisione|indice|combinations|orientamento|catalogue-index|(?:composti|dossiers|sintesi|storia|scenari)/[0-9a-f]{16}|storia/(?:indice|fonti)|scenari/indice|fonti/PMID[0-9]{6,9}(?:-passaggi)?)\.json",
            name,
        ):
            raise ValueError("Unknown atlas resource")
        if self.folder:
            data = json.loads((self.folder / name).read_bytes())
            if self.expected_revision and data.get("revision") != self.expected_revision:
                raise consultation.ConsultationError("Local Atlas revision mismatch. Use a single edition and restart the reader.")
            return data
        with urlopen(
            Request(
                PUBLIC + name,
                headers={"User-Agent": "LEGEND-Atlas-MCP/1", "Accept-Encoding": "gzip"},
            ),
            timeout=20,
        ) as response:
            if response.headers.get("Content-Encoding") == "gzip":
                return json.loads(gzip.decompress(response.read()))
            return json.load(response)

    @lru_cache(maxsize=1)
    def map_graph(self, revision):
        filename = "atlante-wwox.html"
        if self.folder:
            html = (self.folder / filename).read_bytes()
        else:
            request = Request(
                PUBLIC + filename, headers={"User-Agent": "LEGEND-Atlas-MCP/1"}
            )
            with urlopen(request, timeout=45) as response:
                html = response.read()
        match = re.search(
            rb'<script id="graph-data" type="application/json">(.*?)</script>',
            html,
            re.S,
        )
        if not match:
            raise ValueError("Missing embedded graph")
        graph = json.loads(match[1])
        if graph["commit"] != revision:
            raise consultation.ConsultationError("Atlas release changed while reading. Retry the request.")
        adjacent = defaultdict(list)
        for edge in graph["edges"]:
            a, b = edge[:2]
            if a in graph["nodes"] and b in graph["nodes"]:
                adjacent[a].append(edge)
                if a != b:
                    adjacent[b].append(edge)
        return graph["nodes"], adjacent

    @lru_cache(maxsize=16)
    def map_part(self, revision, part):
        try:
            data = self.read(f"mappa/{part}.json")
        except (FileNotFoundError, HTTPError) as exc:
            if isinstance(exc, HTTPError) and exc.code != 404:
                raise
            return None  # The deployed release may predate the lookup files.
        if data["revision"] != revision:
            raise consultation.ConsultationError("Atlas release changed while reading. Retry the request.")
        return data

    def combination_review(self, revision):
        """Reuse only one decoded edition across related questions in a reader session."""
        key = (revision,)
        if self.folder:
            stamp = (self.folder / "combinations.json").stat()
            key += (stamp.st_ino, stamp.st_mtime_ns, stamp.st_size)
        if self._combination_cache is None or self._combination_cache[0] != key:
            review = self.read("combinations.json")
            if review.get("revision") != revision:
                raise consultation.ConsultationError("Combination revision mismatch")
            self._combination_cache = (key, review)
        return self._combination_cache[1]

    def records(self, revision):
        part = self.map_part(revision, "indice")
        if part is None:
            return self.map_graph(revision)[0]
        return consultation.published_index(part["records"])

    def comparison(self, current):
        if not self.editions:
            return {}
        try:
            pair = json.loads((self.editions / "active.json").read_bytes())
            older = pair["previous"]
            if (pair["current"] != current or not older or older == current
                    or not isinstance(pair["digests"], dict)):
                return {}
            for rev in (current, older):
                if not re.fullmatch("[0-9a-f]{40}", rev):
                    return {}
                payload = (self.editions / (rev + ".json.gz")).read_bytes()
                if hashlib.sha256(payload).hexdigest() != pair["digests"][rev]:
                    return {}
            return pair
        except (OSError, KeyError, ValueError, TypeError):
            return {}

    def overview(self, revision=""):
        current = self.read("revisione.json")["revision"]
        if revision and revision != current:
            raise consultation.ConsultationError("Requested Atlas revision unavailable")
        orientation = self.read("orientamento.json")
        if orientation.get("revision") != current:
            raise consultation.ConsultationError("Atlas release changed while reading. Retry the request.")
        pair = self.comparison(current)
        info = capabilities(orientation, self.previous is not None or bool(pair))
        if pair:
            info.update(previous_revision=pair["previous"], comparison_default="previous verified edition",
                        comparison_revisions=[rev for rev in pair["digests"] if rev != current],
                        reconstructed_revisions=pair.get("reconstructed", []))
        return {**orientation, "base_url": PUBLIC, "capabilities": info}

    def consult(self, view="brief", node_id="", query="", family="", since="",
                offset=0, limit=3, revision=""):
        current = self.read("revisione.json")["revision"]
        if revision and revision != current:
            raise consultation.ConsultationError("Requested Atlas revision unavailable")
        if view in MEMORY_VIEWS:
            available = self.overview(current)["capabilities"]["memory_views"]
            if view not in available:
                raise consultation.ConsultationError(
                    "This edition does not declare this memory view. Check legend_overview or open the source.")
        previous = review = None
        combo = view == "combination" or (view in ("brief", "history", "changes", "turning_points")
                                          and node_id.startswith("combination:"))
        if view == "changes" and self.editions:
            pair = self.comparison(current)
            if not pair:
                raise consultation.ConsultationError("No verified comparison for this Atlas revision")
            since = since or pair["previous"]
            if since == current or since not in pair["digests"]:
                raise consultation.ConsultationError("Previous Atlas revision unavailable")
            try:
                old = snapshot(self.editions, since, pair["digests"][since])
                new = snapshot(self.editions, current, pair["digests"][current])
            except (OSError, KeyError, ValueError, TypeError) as exc:
                raise consultation.ConsultationError("Cannot verify previous Atlas snapshot") from exc
            # Compare exactly the two validated projections, even while Pages is rotating.
            if combo:
                previous, review = old["combinations.json"], new["combinations.json"]
                records = {}
            else:
                previous = consultation.published_index(old["mappa/indice.json"]["records"])
                records = consultation.published_index(new["mappa/indice.json"]["records"])
            return consultation.consult(records, current, view, node_id, query, family,
                                        since, offset, limit, previous, review,
                                        new["mappa/indice.json"].get("inactive"))
        if view == "changes" and since:
            if self.previous is None:
                raise consultation.ConsultationError("Use --previous-atlas-dir for a comparison of two published editions")
            prior = Atlas(self.previous)
            prior.pin_local()
            if prior.expected_revision != since:
                raise consultation.ConsultationError("Previous Atlas revision mismatch")
            previous = prior.read("combinations.json") if combo else prior.records(since)
        if combo:
            review = self.combination_review(current)
            records = {}
        elif view in ("brief", "locators") and node_id:
            part = self.map_part(current, bucket(node_id))
            if part is None:
                records = self.map_graph(current)[0]
            else:
                center = part["nodes"].get(node_id) if node_id in part["adjacency"] else None
                records = {node_id: dict(center, consultation=part.get("consultation", {}).get(node_id, {}))} if center else {}
        else:
            records = self.records(current)
        inactive = (self.map_part(current, "indice") or {}).get("inactive") if view == "changes" and not combo else None
        return consultation.consult(records, current, view, node_id, query, family,
                                    since, offset, limit, previous, review, inactive)

    def explore(
        self, query="", node_id="", direction="both", offset=0, limit=8, field="all", locators=False
    ):
        if direction not in ("both", "in", "out") or offset < 0 or not 1 <= limit <= 30:
            raise ValueError("Use both, in or out, offset >= 0 and limit 1 to 30")
        term = query.casefold().strip()
        if not term and not node_id:
            raise ValueError("Supply a search query or an exact node id")
        if field not in ("all", "title", "target", "model", "endpoint", "provenance"):
            raise ValueError("Use all, title, target, model, endpoint or provenance")
        revision = self.read("revisione.json")["revision"]

        def public(node):
            # Opening the node separately exposes the full qualified edges.
            result = {
                **node,
                "map": PUBLIC + "atlante-wwox.html#" + quote_query(node["id"]),
            }
            source = result.get("source") or source_for(node, revision)
            if source:
                result["source"] = urljoin(PUBLIC, source)
            return result

        nearby = []
        center = None
        if node_id:
            part = self.map_part(revision, bucket(node_id))
            if part is None:
                nodes, links = self.map_graph(revision)
                center = (
                    map_record(nodes[node_id], revision) if node_id in nodes else None
                )
                nearby = links.get(node_id, [])
                peers = {
                    key: map_record(nodes[key], revision)
                    for edge in nearby
                    for key in edge[:2]
                }
            else:
                center = (
                    part["nodes"].get(node_id) if node_id in part["adjacency"] else None
                )
                nearby = part["adjacency"].get(node_id, [])
                peers = part["nodes"]
            if center is None:
                return {"revision": revision, "found": False}
            if locators:
                center = dict(center, locators=self.consult("locators", node_id, revision=revision))
        elif locators:
            raise ValueError("Choose an exact node for locators")
        if term:
            part = self.map_part(revision, "indice")
            records = (
                part["records"]
                if part is not None
                else (
                    map_record(node, revision)
                    for node in self.map_graph(revision)[0].values()
                )
            )
            omitted = {node_id, *(key for edge in nearby for key in edge[:2])}
            matches = []
            tokens = term.split()
            for node in records:
                node = {k: v for k, v in node.items() if k not in OPTIONAL_FIELDS}
                if node["id"] in omitted:
                    continue
                context = node.get("context", {})
                fields = {
                    "title": node["label"] + " " + node["id"],
                    "target": str(node.get("target_id", "")),
                    "model": json.dumps(context, ensure_ascii=False) if context else "",
                    "endpoint": str(node.get("endpoint", "")),
                    "provenance": " ".join((node.get("attribution", ""), node.get("version", ""),
                                            *node.get("evidence_sets", []))),
                }
                hits = [
                    key
                    for key, value in fields.items()
                    if (field == "all" or field == key)
                    and all(token in value.casefold() for token in tokens)
                ]
                if hits:
                    exact = term in (node["label"].casefold(), node["id"].casefold())
                    precision = (
                        0 if exact else 1 if any(key != "title" for key in hits) else 2
                    )
                    matches.append(
                        (precision, node["label"].casefold(), node["id"], hits, node)
                    )
            matches.sort()
            return {
                "revision": revision,
                "total": len(matches),
                "offset": offset,
                **(
                    {"center": public(center), "relation": "retrieval match"}
                    if center
                    else {}
                ),
                "records": [
                    {**public(node), "matched_fields": hits}
                    for _, _, _, hits, node in matches[offset : offset + limit]
                ],
            }
        edges = [
            edge
            for edge in nearby
            if direction == "both" or edge[0 if direction == "out" else 1] == node_id
        ]
        return {
            "revision": revision,
            "found": True,
            "center": public(center),
            "total_relations": len(edges),
            "offset": offset,
            "relations": [
                {
                    "from": a,
                    "to": b,
                    "relation": r,
                    "basis": basis,
                    "qualification": note,
                    "neighbor": public(peers[b if a == node_id else a]),
                }
                for a, b, r, basis, note in edges[offset : offset + limit]
            ],
        }

    @lru_cache(maxsize=6)
    def catalogue_asset(self, filename, header):
        if not re.fullmatch(r"[a-f0-9]{64}\.js", filename):
            raise ValueError("Unknown catalogue edition")
        if self.folder:
            raw = (self.folder / "nav" / filename).read_bytes()
        else:
            with urlopen(
                Request(
                    PUBLIC + "nav/" + filename,
                    headers={"User-Agent": "LEGEND-Atlas-MCP/1"},
                ),
                timeout=30,
            ) as response:
                raw = response.read()
        if hashlib.sha256(raw).hexdigest() + ".js" != filename:
            raise ValueError("Catalogue record failed its source checksum")
        ending = b");" if header.endswith(b"(") else b";"
        if not (raw.startswith(header) and raw.endswith(ending)):
            raise ValueError("Unexpected catalogue record")
        return json.loads(raw[len(header) : -len(ending)])

    def sources(self, query, scope="", limit=8, offset=0):
        term = query.strip()
        if (not term and not scope) or not 1 <= limit <= 30 or offset < 0:
            raise ValueError(
                "Supply a source name, identifier or scope, offset >= 0 and limit 1 to 30"
            )
        key = term.upper()
        if re.fullmatch(r"(?:PMID[: #_-]*)?\d{6,9}", key):
            key = "PMID:" + re.search(r"\d+", key)[0]
        elif re.match(r"^(?:DOI:)?10\.", key):
            key = "DOI:" + term.casefold().removeprefix("doi:")
        else:
            key = re.sub(r"^(MDT|CLAIM|INV|META)[ :_-]+", r"\1-", key)
        pointer = self.read("catalogue-index.json")
        meta = self.catalogue_asset(pointer["asset"], b"window.LEGEND_CATALOG=")
        if meta["state"]["revision"] != pointer["revision"]:
            raise consultation.ConsultationError("Atlas release changed while reading. Retry the request.")
        if scope and scope not in meta["state"]["scopes"]:
            raise ValueError("Unknown source scope")
        bucket = 0
        for ch in key:
            bucket = (31 * bucket + ord(ch)) % 128
        linked = set()
        shard = meta["identities"].get(str(bucket))
        if shard and re.match(
            r"^(?:PMID[:]|PMC\d|GSE\d|DOI:|(?:MDT|CLAIM|INV|META)-|(?:MONDO|GO|HP|HGNC):)",
            key,
        ):
            linked = set(
                self.catalogue_asset(shard, b"window.GRAPH_CHUNK(").get(key, [])
            )
        terms = term.casefold().split()
        rows = []
        counts = {}
        total = 0
        for source_id, group, path, mode, _, _ in meta["sources"]:
            if scope and group != scope:
                continue
            by_reference = source_id in linked
            if not by_reference and not all(t in path.casefold() for t in terms):
                continue
            counts[group] = counts.get(group, 0) + 1
            total += 1
            if total > offset and len(rows) < limit:
                rows.append(
                    {
                        "scope": group,
                        "path": path,
                        "indexed_as": mode,
                        "match": "identificativo"
                        if by_reference
                        else "percorso"
                        if terms
                        else "ambito",
                        "catalogue": PUBLIC
                        + "catalogo.html?scope="
                        + quote_query(group)
                        + "&q="
                        + quote_query(path),
                    }
                )
                if group == "ADV":
                    family = re.match(
                        r"MDT_(\d+[a-z]?)_", path.rsplit("/", 1)[-1], re.I
                    )
                    if family:
                        identifier = "MDT-" + family[1].upper()
                        rows[-1]["dossier_group"] = {
                            "identifier": identifier,
                            "catalogue": PUBLIC
                            + "catalogo.html?scope=ADV&q="
                            + quote_query(identifier),
                        }
        return {
            "revision": pointer["revision"],
            "query": term,
            "total": total,
            "offset": offset,
            "by_scope": counts,
            "results": rows,
            "catalogue": PUBLIC
            + "catalogo.html?scope="
            + quote_query(scope)
            + "&q="
            + quote_query(term),
        }

    def ranks(self, goal, limit, scenario="base", offset=0):
        if offset < 0:
            raise ValueError("Use a nonnegative ranking offset")
        goal_keys = {label: key for key, label in RANK_GOALS.items()}
        scenario_keys = {label: key for key, label in RANK_SCENARIOS.items()}
        goal = goal_keys.get(goal.strip().casefold().replace("_", " "), goal)
        scenario = scenario_keys.get(scenario.strip().casefold().replace("_", " "), scenario)
        if goal.strip().casefold() in {"combinations", "resilience", "neuronal resilience & recovery"}:
            review = dict(self.read("combinations.json"))
            review.pop("consultation_history", None)
            rows = review.pop("ranking")
            delivery = review.pop("delivery", None)
            if scenario in ("delivery", "delivery-adjusted", "accesso_e_fattibilita") and delivery:
                base = {r["id"]: r for r in rows}
                rows = [dict(base[x["id"]], rank=x["rank"], base_rank=x["base_rank"],
                             previous_rank=x.get("previous_delivery_rank"),
                             previous_base_rank=base[x["id"]].get("previous_rank"),
                             delivery=x, record=base[x["id"]]["record"].replace("#", "?order=delivery#"))
                        for x in delivery["rows"]]
                review.update(scenario="delivery", method=delivery["method"],
                              scope="Research only. History and change describe mechanism priority.")
                names = {name for x in rows[offset:offset + max(1, min(25, limit))] for name in x["components"]}
                parts = {k: v for k, v in delivery["components"].items() if k in names}
                refs = {ref for v in parts.values() for ref in v["sources"]}
                review.update(components=parts, sources={k: v for k, v in delivery["sources"].items() if k in refs})
            elif scenario != "base":
                raise ValueError("Use base or an available delivery review for combinations")
            return {**review, "total": len(rows), "offset": offset,
                    "ranking": [{**r, "record": urljoin(PUBLIC, r["record"])}
                                for r in rows[offset:offset + max(1, min(25, limit))]]}
        if goal.strip().casefold() == "neurodevelopment":
            goal = "sviluppo"
        if goal not in RANK_GOALS:
            raise ValueError("Use combinations, development or post-spasm epilepsy")
        if scenario not in RANK_SCENARIOS:
            raise ValueError("Use base, preclinical mechanism, or access and feasibility")
        data = self.read("indice.json" if scenario == "base" else "scenari/indice.json")
        ranking = data["ranking"] if scenario == "base" else data["ranking"][scenario]
        return {
            "revision": data["revision"],
            "round": data["iteration"],
            "total": len(ranking[goal]),
            "offset": offset,
            "goal": goal,
            "goal_label": RANK_GOALS[goal],
            "scenario": scenario,
            "scenario_label": RANK_SCENARIOS[scenario],
            "ranking": [
                {**row, "record": urljoin(PUBLIC, row["record"])}
                for row in ranking[goal][offset : offset + max(1, min(25, limit))]
            ],
        }

    @staticmethod
    def compound_entry(data, name):
        return next((
            entry for entry in data["compounds"]
            if name in (
                entry["compound"].casefold(),
                entry.get("label", entry["compound"]).casefold(),
            )
        ), None)

    @staticmethod
    def folded_entry(data, name):
        """The one entry whose name equals the term apart from case, punctuation and spacing ("acetyl l carnitine" is "Acetyl-L-carnitine"). Never a different form, salt, amide or
        formulation: "nac" is not "naca", "ubiquinol" is not "Ubiquinol-10". Two entries that fold alike are ambiguous and return nothing."""
        key = fold_name(name)
        found = {
            entry["record"]: entry for entry in data["compounds"]
            if key and key in (fold_name(entry["compound"]), fold_name(entry.get("label", entry["compound"])))
        }
        return next(iter(found.values())) if len(found) == 1 else None

    def compound(self, term, brief=False, scenarios=False):
        if brief and scenarios:
            raise ValueError(
                "Choose either the compact decision or sensitivity scenarios"
            )
        name = term.strip().casefold()
        if not name:
            raise ValueError("Enter a compound name")
        for _ in range(2):
            data = self.read("indice.json")
            entry = self.compound_entry(data, name)
            folded = False
            if entry is None:
                entry = self.folded_entry(data, name)
                folded = entry is not None
            if entry is None:
                try:
                    mentions = self.sources(term, "ADV", 3)["results"]
                except (FileNotFoundError, HTTPError) as exc:
                    if isinstance(exc, HTTPError) and exc.code != 404:
                        raise
                    mentions = []
                return {
                    "revision": data["revision"],
                    "ranked": False,
                    "lookup": "not_matched",
                    "verified_absent": False,
                    "reading": (
                        "No ranking record carries this name. That is a term that did not match, not a verified absence: a synonym, a punctuation variant or another form "
                        "(salt, amide, formulation) may be ranked under a different name. `matches` lists catalogue names that contain the term and are NOT confirmed to be the same "
                        "compound or form; open the dossier before treating one as the other."
                    ),
                    "ADV_catalogue_mentions": mentions,
                    "search_catalogue": PUBLIC + "catalogo.html?q=" + quote_query(term),
                    "matches": [
                        c.get("label", c["compound"])
                        for c in data["compounds"]
                        if name in c.get("label", c["compound"]).casefold()
                        or name in c["compound"].casefold()
                    ][:15],
                }
            record = (
                entry["record"].replace("composti/", "sintesi/", 1)
                if brief
                else entry["record"]
            )
            if scenarios:
                record = entry["record"].replace("composti/", "scenari/", 1)
            card = self.read(record)
            if (
                card.get("revision") == data["revision"]
                and card["iteration"] == data["iteration"]
            ):
                return {**card, "ranked": True, "base_url": PUBLIC, **({"matched_by": "name equal apart from case, punctuation and spacing"} if folded else {})}
        raise consultation.ConsultationError("Atlas release changed while reading. Retry the request.")

    def evidence(self, pmid, status="", offset=0, limit=5):
        """Reserve indexed=false for confirmed absence from the public card inventory."""
        number = re.fullmatch(r"(?:PMID[: ]*)?(\d{6,9})", pmid.strip(), re.I)
        if not number:
            raise ValueError("Enter a PubMed identifier")
        try:
            card = self.read("fonti/PMID" + number[1] + ".json")
        except (FileNotFoundError, HTTPError) as exc:
            if isinstance(exc, FileNotFoundError) or exc.code == 404:
                index = self.read("indice.json")
                expected = index.get("evidence_pmids")
                if expected is None or number[1] in expected:
                    raise ValueError("Evidence card unavailable. Check the Atlas edition before inferring absence.") from exc
                return {
                    "indexed": False,
                    "revision": index["revision"],
                    "catalogue": PUBLIC + "catalogo.html?q=PMID%3A" + number[1],
                }
            raise
        expected_path = "fonti/PMID" + number[1] + "-passaggi.json"
        if card.get("pmid") != number[1] or card.get("all_locators") != expected_path:
            raise ValueError("Unexpected paper or locator reference")
        if self.folder and not (self.folder / expected_path).is_file():
            raise ValueError("Local Atlas is incomplete. Missing locator file for PMID " + number[1])
        if status or offset or limit != 5:
            if (
                status not in ("", "found", "sought", "other", "unspecified")
                or offset < 0
                or not 1 <= limit <= 30
            ):
                raise ValueError(
                    "Use a known status, offset >= 0 and a limit of 1 to 30"
                )
            records = self.read(card["all_locators"])
            if records.get("pmid") != number[1] or records["revision"] != card["revision"]:
                raise ValueError(
                    "Atlas release changed while reading. Retry the request."
                )
            rows = [
                row
                for row in records["locators"]
                if not status or row["reading_status"] == status
            ]
            card.update(
                locators=rows[offset : offset + limit],
                offset=offset,
                matching_locators=len(rows),
            )
        return {**card, "base_url": PUBLIC}


def fold_name(text):
    return " ".join(re.findall(r"[^\W_]+", text.casefold()))


def quote_query(term):
    return quote(term.strip(), safe="")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--atlas-dir", type=Path, help="Read a locally built public atlas"
    )
    parser.add_argument("--previous-atlas-dir", type=Path, help="Local public Atlas for revision comparison")
    parser.add_argument("--overview", action="store_true", help="Show the edition and supported views")
    parser.add_argument("--view", choices=consultation.VIEWS)
    parser.add_argument("--family", default="")
    parser.add_argument("--since", default="")
    parser.add_argument("--revision", default="")
    parser.add_argument("--locators", action="store_true")
    parser.add_argument("--query", help="Find map records by label or recorded field")
    parser.add_argument(
        "--node", help="Open a record by ID, or use with --query for lateral matches"
    )
    parser.add_argument(
        "--field",
        default="all",
        choices=("all", "title", "target", "model", "endpoint", "provenance"),
    )
    parser.add_argument("--limit", type=int)
    parser.add_argument("--offset", default=0, type=int)
    parser.add_argument("--direction", default="both", choices=("both", "in", "out"))
    args = parser.parse_args()
    if args.limit is None:
        args.limit = 3 if args.view else 8
    atlas = Atlas(args.atlas_dir, args.previous_atlas_dir)
    if args.atlas_dir is not None:
        atlas.pin_local()
    if args.overview:
        print(json.dumps(atlas.overview(args.revision), ensure_ascii=False, indent=2))
        return
    if args.view:
        print(json.dumps(atlas.consult(args.view, args.node or "", args.query or "",
                                      args.family, args.since, args.offset, args.limit, args.revision),
                         ensure_ascii=False, indent=2))
        return
    if args.query is not None or args.node is not None:
        print(
            json.dumps(
                atlas.explore(
                    query=args.query or "",
                    node_id=args.node or "",
                    field=args.field,
                    limit=args.limit,
                    offset=args.offset,
                    direction=args.direction, locators=args.locators,
                ),
                ensure_ascii=False,
                indent=2,
            )
        )
        return

    from mcp.server.mcpserver import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("LEGEND scientific atlas")

    @server.tool()
    def legend_overview() -> dict:
        """Show the pinned revision, reader views, edition capabilities and source routes."""
        try:
            return atlas.overview()
        except consultation.ConsultationError as exc:
            raise ToolError(str(exc)) from None

    @server.tool()
    def legend_map(
        query: str = "",
        node_id: str = "",
        direction: str = "both",
        offset: int = 0,
        limit: int = 8,
        field: str = "all",
        locators: bool = False,
    ) -> dict:
        """Find records by title, target, model, endpoint or provenance (credit, version or input ID). Open an exact node to see its directed edges and sources. Supply both node_id and query to find lateral text matches outside its immediate neighborhood. Matches are navigation, with the matched fields indicated."""
        return atlas.explore(query, node_id, direction, offset, limit, field, locators)

    @server.tool()
    def legend_consult(view: str = "brief", node_id: str = "", query: str = "", family: str = "",
                       since: str = "", offset: int = 0, limit: int = 3, revision: str = "") -> dict:
        """Check legend_overview for the current revision and available views.
        Use brief, locators, evidence, dependencies, changes, history, search, unresolved or combination.
        Memory views accept why with an ID, revive or analogies with an ID or query, what_if with
        a node ID and either family or a premise ID in query, conflicts with PMID:ID and optional
        query, and turning_points with
        combination:ID. Pin revision when paging. For changes omit since for the previous verified
        edition or pin a listed comparison revision. A record edit alone does not establish a new decision."""
        try:
            return atlas.consult(view, node_id, query, family, since, offset, limit, revision)
        except consultation.ConsultationError as exc:
            raise ToolError(str(exc)) from None

    @server.tool()
    def legend_sources(query: str, scope: str = "", limit: int = 8, offset: int = 0) -> dict:
        """Search public source paths, registries, dossiers and declared identifiers. Use offset to page through results. Scope can be ADV, SCI_CODEX, bibliografia or integrato; a mention is not an efficacy finding."""
        return atlas.sources(query, scope, limit, offset)

    @server.tool()
    def legend_rankings(goal: str, limit: int = 5, scenario: str = "base", offset: int = 0) -> dict:
        """Read combinations (base or delivery, including history and holds), development or post-spasm epilepsy. Use offset to page through up to 25 rows at a time. Scenarios are base, preclinical mechanism, and access and feasibility."""
        return atlas.ranks(goal, limit, scenario, offset)

    @server.tool()
    def legend_compound(
        name: str, brief: bool = False, scenarios: bool = False
    ) -> dict:
        """Read both goals and barriers. Open the full card for related research and its limits, separate from the score. Set brief=true for the compact decision card, use scenarios=true for the weighted criteria under all three scenarios, or keep the default for dossiers."""
        return atlas.compound(name, brief, scenarios)

    @server.tool()
    def legend_history(name: str) -> dict:
        """Read the observed changes in base rank, score and qualification across archived rounds for both research goals."""
        for _ in range(2):
            current = atlas.read("indice.json")
            index = atlas.read("storia/indice.json")
            if current["revision"] != index["revision"]:
                continue
            key = name.strip().casefold()
            entry = atlas.compound_entry(current, key) or atlas.folded_entry(current, key)
            record = index["compounds"].get(entry["compound"]) if entry else None
            if not record:
                return {"found": False, "verified_absent": False, "revision": index["revision"]}
            history = atlas.read(record)
            if history["revision"] == index["revision"]:
                return {**history, "found": True, "base_url": PUBLIC}
        raise consultation.ConsultationError("Atlas release changed while reading. Retry the request.")

    @server.tool()
    def legend_dossier(dossier_id: str) -> dict:
        """Return the PMIDs explicitly cited by an associated dossier, with available line locators and evidence cards."""
        if not re.fullmatch("[0-9a-f]{16}", dossier_id):
            raise ValueError("Use the dossier id from legend_compound")
        return {**atlas.read("dossiers/" + dossier_id + ".json"), "base_url": PUBLIC}

    @server.tool()
    def legend_evidence(
        pmid: str, status: str = "", offset: int = 0, limit: int = 5
    ) -> dict:
        """Read a paper’s locators with their recorded surface and status. Page with offset/limit; status can be found, sought, other or unspecified."""
        return atlas.evidence(pmid, status, offset, limit)

    server.run(transport="stdio")


if __name__ == "__main__":
    main()
