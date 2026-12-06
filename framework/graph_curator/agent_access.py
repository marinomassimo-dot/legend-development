"""Read-only MCP access to the same published evidence as the LEGEND website (MCP Python SDK v2)."""

import argparse
import json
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
            r"(?:indice|orientamento|(?:composti|dossiers|sintesi|storia)/[0-9a-f]{16}|storia/(?:indice|fonti)|fonti/PMID[0-9]{6,9})\.json",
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

    def ranks(self, goal, limit):
        if goal not in ("crisi", "sviluppo"):
            raise ValueError("Use crisi or sviluppo")
        data = self.read("indice.json")
        return {
            "revision": data["revision"],
            "round": data["iteration"],
            "goal": goal,
            "scenario": "base",
            "ranking": [
                {**row, "record": urljoin(PUBLIC, row["record"])}
                for row in data["ranking"][goal][: max(1, min(25, limit))]
            ],
        }

    def compound(self, term, brief=False):
        name = term.strip().casefold()
        if not name:
            raise ValueError("Enter a compound name")
        for _ in range(2):
            data = self.read("indice.json")
            entry = next(
                (c for c in data["compounds"] if c["compound"].casefold() == name), None
            )
            if entry is None:
                return {
                    "revision": data["revision"],
                    "ranked": False,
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
    def legend_rankings(goal: str, limit: int = 5) -> dict:
        """Read the separate research priorities for crisi (post-spasm epilepsy) or sviluppo (development)."""
        return atlas.ranks(goal, limit)

    @server.tool()
    def legend_compound(name: str, brief: bool = False) -> dict:
        """Read both goals and barriers. Set brief=true for the compact decision card, or keep the default for associated dossiers."""
        return atlas.compound(name, brief)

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
    def legend_evidence(pmid: str) -> dict:
        """Read a paper's curated locators and examples of qualified or contradictory links with original provenance."""
        number = re.fullmatch(r"(?:PMID[: ]*)?(\d{6,9})", pmid.strip(), re.I)
        if not number:
            raise ValueError("Enter a PubMed identifier")
        try:
            return {
                **atlas.read("fonti/PMID" + number[1] + ".json"),
                "base_url": PUBLIC,
            }
        except (FileNotFoundError, HTTPError) as exc:
            if isinstance(exc, FileNotFoundError) or exc.code == 404:
                return {
                    "indexed": False,
                    "catalogue": PUBLIC + "catalogo.html?q=PMID%3A" + number[1],
                }
            raise

    server.run(transport="stdio")


if __name__ == "__main__":
    main()
