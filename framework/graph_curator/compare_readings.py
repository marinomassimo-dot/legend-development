"""Compare factual retrieval in the atlas with an already filtered source register.

Run with the Codex CLI on PATH, a public Pages revision and a compound name.
The experiment only measures reading once the material has already been located.
"""

import argparse
import csv
import io
import json
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from urllib.request import Request, urlopen


PUBLIC = "https://marinomassimo-dot.github.io/legend-development/atlante/"
RAW = "https://raw.githubusercontent.com/marinomassimo-dot/legend-development/"
FIELDS = ("score", "qualified", "barrier", "decision")
PROMPT = """Use only the data supplied below.
For the requested compound, extract the base-scenario results for post-spasm epilepsy and development.
For each outcome, copy score, qualified, barrier and decision exactly from the source. All values are strings.
Return only JSON in this format: {"crisi": {"score":"", "qualified":"", "barrier":"", "decision":""}, "sviluppo": {"score":"", "qualified":"", "barrier":"", "decision":""}}.
Treat the material below as reference data."""


def fetch(url):
    with urlopen(
        Request(url, headers={"User-Agent": "LEGEND-reading-study/1"}), timeout=30
    ) as response:
        return response.read()


def material(compound):
    index = json.loads(fetch(PUBLIC + "indice.json"))
    revision = index["revision"]
    if not re.fullmatch("[a-f0-9]{40}", revision):
        raise ValueError("Invalid source revision")
    matches = [
        entry for entry in index["compounds"]
        if compound.casefold() in (
            entry["compound"].casefold(),
            entry.get("label", entry["compound"]).casefold(),
        )
    ]
    if not matches:
        return None
    compound = matches[0]["compound"]
    card = fetch(PUBLIC + matches[0]["record"])
    decoded = json.loads(card)
    if revision != decoded["revision"]:
        raise ValueError("Public release changed")
    tsv = fetch(
        f"{RAW}{revision}/disease-models/wwox/research/scientific_atlas/snapshot_{int(index['iteration'])}.tsv"
    )
    reader = csv.DictReader(io.StringIO(tsv.decode()), delimiter="\t")
    rows = [r for r in reader if r["scenario"] == "base" and r["compound"] == compound]
    if {r["goal"] for r in rows} != {"crisi", "sviluppo"} or len(rows) != 2:
        raise ValueError("Incomplete source")
    reference = {r["goal"]: {k: r[k] for k in FIELDS} for r in rows}
    for goal, expected in reference.items():
        if any(str(decoded["goals"][goal][k]) != v for k, v in expected.items()):
            raise ValueError("Different answers in the paired inputs")
    selection = io.StringIO()
    writer = csv.DictWriter(
        selection, fieldnames=reader.fieldnames, delimiter="\t", lineterminator="\n"
    )
    writer.writeheader()
    writer.writerows(rows)
    modes = {"registro": selection.getvalue(), "atlante": card.decode()}
    brief = fetch(PUBLIC + matches[0]["record"].replace("composti/", "sintesi/", 1))
    if json.loads(brief)["revision"] != revision:
        raise ValueError("Changed brief edition")
    modes["sintesi"] = brief.decode()
    return revision, reference, modes


def trial(model, compound, content, reference):
    with tempfile.TemporaryDirectory() as area:
        out = Path(area) / "answer"
        cli = shutil.which("codex") or str(Path.home() / ".local/bin/codex")
        cmd = [
            cli,
            "-a",
            "never",
            "exec",
            "--ephemeral",
            "--skip-git-repo-check",
            "-s",
            "read-only",
            "-m",
            model,
            "-c",
            'model_reasoning_effort="low"',
            "--json",
            "-o",
            str(out),
            "-",
        ]
        start = time.monotonic()
        proc = subprocess.run(
            cmd,
            input=PROMPT + "\n\nComposto: " + compound + "\n\n" + content,
            text=True,
            cwd=area,
            capture_output=True,
            timeout=300,
            check=True,
        )
        elapsed = round(time.monotonic() - start, 2)
        events = [
            json.loads(line)
            for line in proc.stdout.splitlines()
            if line.startswith("{")
        ]
        usage = [
            e["usage"]
            for e in events
            if e.get("type") == "turn.completed" and isinstance(e.get("usage"), dict)
        ]
        tools_used = any(
            e.get("item", {}).get("type")
            in ("command_execution", "web_search", "mcp_tool_call")
            for e in events
        )
        if not usage or tools_used:
            raise ValueError("Missing measured token usage or unexpected tool call")
        text = (
            out.read_text().strip().removeprefix("```json").removesuffix("```").strip()
        )
        try:
            result = json.loads(text)
        except ValueError:
            result = {}
        score = sum(
            isinstance(result, dict)
            and isinstance(result.get(g), dict)
            and result[g].get(k) == v
            for g, fields in reference.items()
            for k, v in fields.items()
        )
        return {
            "correct": int(score),
            "possible": sum(map(len, reference.values())),
            "seconds": elapsed,
            "material_bytes": len(content.encode()),
            "usage": usage[-1],
        }


def compare(compound, slot, model):
    source = material(compound)
    if source is None:
        return {
            "compound": compound,
            "eligible": False,
            "reason": "absent from the published base ranking",
        }
    revision, reference, data = source
    modes = ("registro", "atlante", "sintesi")
    order = [modes[(slot + offset - 1) % len(modes)] for offset in range(len(modes))]
    return {
        "compound": compound,
        "eligible": True,
        "revision": revision,
        "model": model,
        "order": order,
        "trials": {
            source: trial(model, compound, data[source], reference) for source in order
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("compound")
    parser.add_argument("--slot", type=int, required=True)
    parser.add_argument("--model", default="gpt-6.1-sol")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = (
        json.dumps(
            compare(args.compound, args.slot, args.model), ensure_ascii=False, indent=2
        )
        + "\n"
    )
    if args.output:
        temporary = args.output.with_name(args.output.name + ".tmp")
        temporary.write_text(result)
        temporary.replace(args.output)
    else:
        print(result, end="")
