"""Read-only MCP access to the same published evidence as the LEGEND website (MCP Python SDK v2)."""

import argparse
from collections import defaultdict
import json
import hashlib
from functools import lru_cache
from pathlib import Path
import re
from urllib.error import HTTPError
from urllib.parse import quote, urljoin
from urllib.request import Request, urlopen

PUBLIC = "https://marinomassimo-dot.github.io/legend-development/atlante/"


class Atlas:
    def __init__(self, folder=None):
        self.folder = folder

    def read(self, name):
        if not re.fullmatch(
            r"(?:revisione|indice|orientamento|catalogue-index|(?:composti|dossiers|sintesi|storia|scenari)/[0-9a-f]{16}|storia/(?:indice|fonti)|scenari/indice|fonti/PMID[0-9]{6,9}(?:-passaggi)?)\.json",
            name,
        ):
            raise ValueError("Unknown atlas resource")
        if self.folder:
            return json.loads((self.folder / name).read_bytes())
        with urlopen(
            Request(PUBLIC + name, headers={"User-Agent": "LEGEND-Atlas-MCP/1"}),
            timeout=20,
        ) as response:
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
            raise ValueError("Atlas release changed while reading. Retry the request.")
        adjacent = defaultdict(list)
        for edge in graph["edges"]:
            a, b = edge[:2]
            if a in graph["nodes"] and b in graph["nodes"]:
                adjacent[a].append(edge)
                if a != b:
                    adjacent[b].append(edge)
        return graph["nodes"], adjacent

    def explore(self, query="", node_id="", direction="both", offset=0, limit=8):
        if direction not in ("both", "in", "out") or offset < 0 or not 1 <= limit <= 30:
            raise ValueError("Use both, in or out, offset >= 0 and limit 1 to 30")
        if bool(query.strip()) == bool(node_id):
            raise ValueError("Supply a search query or one exact node id")
        revision = self.read("revisione.json")["revision"]
        nodes, adjacent = self.map_graph(revision)

        def record(node):
            details = node.get("details") or {}
            return {
                "id": node["id"],
                "label": node["label"],
                "kind": node["kind"],
                "status": node.get("status", ""),
                "path": node.get("path", ""),
                "line": node.get("line"),
                "map": PUBLIC + "atlante-wwox.html#" + quote_query(node["id"]),
                **{
                    k: details[k]
                    for k in (
                        "direction",
                        "endpoint",
                        "epistemic_status",
                        "evidence_scope",
                    )
                    if k in details
                },
            }

        if query.strip():
            term = query.casefold().strip()
            tokens = term.split()
            matches = [
                n
                for n in nodes.values()
                if all(t in (n["label"] + " " + n["id"]).casefold() for t in tokens)
            ]
            matches.sort(
                key=lambda n: (
                    term not in (n["label"].casefold(), n["id"].casefold()),
                    n["label"].casefold(),
                    n["id"],
                )
            )
            return {
                "revision": revision,
                "total": len(matches),
                "offset": offset,
                "records": [record(n) for n in matches[offset : offset + limit]],
            }
        if node_id not in nodes:
            return {"revision": revision, "found": False}
        edges = [
            e
            for e in adjacent.get(node_id, ())
            if direction == "both"
            or (e[0] == node_id if direction == "out" else e[1] == node_id)
        ]
        relations = [
            {
                "from": a,
                "to": b,
                "relation": r,
                "basis": basis,
                "qualification": note,
                "neighbor": record(nodes[b if a == node_id else a]),
            }
            for a, b, r, basis, note in edges[offset : offset + limit]
        ]
        return {
            "revision": revision,
            "found": True,
            "center": record(nodes[node_id]),
            "total_relations": len(edges),
            "offset": offset,
            "relations": relations,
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

    def sources(self, query, scope="", limit=8):
        term = query.strip()
        if (not term and not scope) or not 1 <= limit <= 30:
            raise ValueError(
                "Supply a source name, identifier or scope and a limit of 1 to 30"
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
            raise ValueError("Atlas release changed while reading. Retry the request.")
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
        for source_id, group, path, mode, _, _ in meta["sources"]:
            if scope and group != scope:
                continue
            by_reference = source_id in linked
            if not by_reference and not all(t in path.casefold() for t in terms):
                continue
            counts[group] = counts.get(group, 0) + 1
            if len(rows) < limit:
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
            "total": sum(counts.values()),
            "by_scope": counts,
            "results": rows,
            "catalogue": PUBLIC
            + "catalogo.html?scope="
            + quote_query(scope)
            + "&q="
            + quote_query(term),
        }

    def ranks(self, goal, limit, scenario="base"):
        if goal not in ("crisi", "sviluppo"):
            raise ValueError("Use crisi or sviluppo")
        data = self.read("indice.json" if scenario == "base" else "scenari/indice.json")
        if scenario == "base":
            ranks = data["ranking"][goal]
        else:
            if scenario not in data["ranking"]:
                raise ValueError("Unknown ranking scenario")
            ranks = data["ranking"][scenario][goal]
        return {
            "revision": data["revision"],
            "round": data["iteration"],
            "goal": goal,
            "scenario": scenario,
            "ranking": [
                {**row, "record": urljoin(PUBLIC, row["record"])}
                for row in ranks[: max(1, min(25, limit))]
            ],
        }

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
            entry = next(
                (c for c in data["compounds"] if c["compound"].casefold() == name), None
            )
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
                    "ADV_catalogue_mentions": mentions,
                    "search_catalogue": PUBLIC + "catalogo.html?q=" + quote_query(term),
                    "matches": [
                        c["compound"]
                        for c in data["compounds"]
                        if name in c["compound"].casefold()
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
                return {**card, "ranked": True, "base_url": PUBLIC}
        raise ValueError("Atlas release changed while reading. Retry the request.")


def quote_query(term):
    return quote(term.strip(), safe="")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--atlas-dir", type=Path, help="Read a locally built public atlas"
    )
    args = parser.parse_args()
    from mcp.server.mcpserver import MCPServer

    server = MCPServer("LEGEND scientific atlas")
    atlas = Atlas(args.atlas_dir)

    @server.tool()
    def legend_overview() -> dict:
        """Open the current model, evidence chains, open questions, negative results and qualification counts with source links."""
        return {**atlas.read("orientamento.json"), "base_url": PUBLIC}

    @server.tool()
    def legend_map(
        query: str = "",
        node_id: str = "",
        direction: str = "both",
        offset: int = 0,
        limit: int = 8,
    ) -> dict:
        """Find a map node by name or ID, or inspect the recorded neighborhood of an exact node. Each link keeps its own direction, source and qualification. Choose any neighbor to explore further."""
        return atlas.explore(query, node_id, direction, offset, limit)

    @server.tool()
    def legend_sources(query: str, scope: str = "", limit: int = 8) -> dict:
        """Search public source paths, registries, dossiers and declared identifiers. Scope can be ADV, SCI_CODEX, bibliografia or integrato; a mention is not an efficacy finding."""
        return atlas.sources(query, scope, limit)

    @server.tool()
    def legend_rankings(goal: str, limit: int = 5, scenario: str = "base") -> dict:
        """Read the separate research priorities for crisi (post-spasm epilepsy) or sviluppo (development)."""
        return atlas.ranks(goal, limit, scenario)

    @server.tool()
    def legend_compound(
        name: str, brief: bool = False, scenarios: bool = False
    ) -> dict:
        """Read both goals and barriers. Set brief=true for the compact decision card, use scenarios=true for the weighted criteria under all three scenarios, or keep the default for dossiers."""
        return atlas.compound(name, brief, scenarios)

    @server.tool()
    def legend_history(name: str) -> dict:
        """Read the observed changes in base rank, score and qualification across archived rounds for both research goals."""
        for _ in range(2):
            index = atlas.read("storia/indice.json")
            record = next(
                (
                    path
                    for compound, path in index["compounds"].items()
                    if compound.casefold() == name.strip().casefold()
                ),
                None,
            )
            if not record:
                return {"found": False, "revision": index["revision"]}
            history = atlas.read(record)
            if history["revision"] == index["revision"]:
                return {**history, "found": True, "base_url": PUBLIC}
        raise ValueError("Atlas release changed while reading. Retry the request.")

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
        number = re.fullmatch(r"(?:PMID[: ]*)?(\d{6,9})", pmid.strip(), re.I)
        if not number:
            raise ValueError("Enter a PubMed identifier")
        try:
            card = atlas.read("fonti/PMID" + number[1] + ".json")
        except (FileNotFoundError, HTTPError) as exc:
            if isinstance(exc, FileNotFoundError) or exc.code == 404:
                return {
                    "indexed": False,
                    "catalogue": PUBLIC + "catalogo.html?q=PMID%3A" + number[1],
                }
            raise
        if status or offset or limit != 5:
            if (
                status not in ("", "found", "sought", "other", "unspecified")
                or offset < 0
                or not 1 <= limit <= 30
            ):
                raise ValueError(
                    "Use a known status, offset >= 0 and a limit of 1 to 30"
                )
            records = atlas.read(card["all_locators"])
            if records["revision"] != card["revision"]:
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

    server.run(transport="stdio")


if __name__ == "__main__":
    main()
