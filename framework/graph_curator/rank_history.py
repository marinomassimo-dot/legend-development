"""Version the values observed in each available SCI_CODEX base ranking."""

import csv
import hashlib
import io


def identifier(compound):
    return hashlib.sha256(compound.encode()).hexdigest()[:16]


def collect(bundle, rounds):
    sources = {}
    compounds = {}
    for number in sorted(rounds):
        raw = (bundle / f"snapshot_{number}.tsv").read_bytes()
        reader = csv.DictReader(io.StringIO(raw.decode()), delimiter="\t")
        if not {"scenario", "goal", "compound", "rank", "score", "qualified"}.issubset(
            reader.fieldnames or []
        ):
            raise ValueError(f"Unsupported history at round {number}")
        seen = set()
        for row in reader:
            if row["scenario"] != "base":
                continue
            name, goal = row["compound"], row["goal"]
            if goal not in ("crisi", "sviluppo") or (name, goal) in seen:
                raise ValueError(f"Unexpected or duplicate entry at round {number}")
            seen.add((name, goal))
            values = [int(row["rank"]), float(row["score"]), row["qualified"]]
            spans = compounds.setdefault(name, {}).setdefault(goal, [])
            if spans and spans[-1][1] == number - 1 and spans[-1][2:] == values:
                spans[-1][1] = number
            else:
                spans.append([number, number, *values])
        sources[str(number)] = {
            "sha256": hashlib.sha256(raw).hexdigest(),
            "base_rows": len(seen),
        }
    return {"sources": sources, "compounds": compounds}


def publish(out, revision, history, write_json):
    index = {}
    for name, goals in sorted(history["compounds"].items()):
        record = "storia/" + identifier(name) + ".json"
        index[name] = record
        write_json(
            out / record,
            {
                "compound": name,
                "revision": revision,
                "columns": ["first_round", "last_round", "rank", "score", "qualified"],
                "goals": goals,
                "sources": "storia/fonti.json",
            },
        )
    write_json(out / "storia/indice.json", {"revision": revision, "compounds": index})
    write_json(
        out / "storia/fonti.json",
        {"revision": revision, "scenario": "base", "rounds": history["sources"]},
    )


def check_current(history, round_number, compound, goals):
    base = history["compounds"][compound]
    for goal, row in goals.items():
        first, last, rank, score, qualified = base[goal][-1]
        if last != round_number or (rank, score, qualified) != (
            int(row["rank"]),
            float(row["score"]),
            row["qualified"],
        ):
            raise ValueError(
                f"History differs from the current ranking for {compound} / {goal}"
            )
