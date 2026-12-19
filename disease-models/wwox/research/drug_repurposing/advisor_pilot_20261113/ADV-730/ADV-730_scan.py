#!/usr/bin/env python3
"""ADV-730 one-off measurement (not a tool). Terms committed before the search is run.

For each correction: search the publishing-chain sources in the tree of the commit that wrote the
correction, with every quoted withdrawn phrase and the paraphrase terms. Read-only (git show).
Usage from the repository root:  python3 -I <this file> [correction id]
"""
import json
import re
import subprocess
import sys

BASE = "disease-models/wwox/research/drug_repurposing/"
DIRS = ["needs", "cards", "cards_early", "join", "view/i18n"]
SKIP = ("join/pubmed_cache/", "join/adapter_cache/")
TIP = "14edab038"

# id: (commit that wrote the correction, quoted phrases, paraphrase terms)
CORRECTIONS = {
    "A-dose-grading": ("671595666", ["not dose-graded at any age"], [
        r"dose.?grad", r"dose.?depend", r"dose.?respons", r"equal (to|at) the high",
        r"body.?weight.{0,80}(equal|same|similar|both doses|either dose)",
        r"(equal|same|no difference).{0,80}body.?weight", r"intermediate.dose", r"dose.?dipend"]),
    "B-S9": ("e4275e32c", ["S9-independent", "S9-independent inhibition"], [
        r"S9.?independen", r"independen\w+ (of|from) (p?Ser9|S9)", r"Ser9.{0,80}independen",
        r"indipendent\w+.{0,40}(S9|Ser9)", r"without.{0,30}(Ser9|\bS9)", r"not (through|via).{0,30}(Ser9|\bS9)"]),
    "C-flat-panel": ("701c430ba", ["a flat panel closes the candidate"], [
        r"flat panel", r"closes the (candidate|class)", r"panel.{0,80}(closes|closed|falsif|kill)",
        r"S-flat", r"chiude il candidato", r"pannello piatto"]),
    "D-lactate-count": ("0abb8243e", ["four sources"], [
        r"four sources", r"four (independent )?(reports|series|cohorts|studies)", r"\b4 sources",
        r"quattro fonti", r"lactate.{0,100}\b(four|4) ", r"\b(four|4) .{0,100}lactate"]),
    "E-clean-pattern": ("4a783cd49", ["one clean pattern"], [
        r"one clean pattern", r"clean (pattern|signature|discriminat)",
        r"ISRIB.{0,100}(clean|single) (pattern|readout)", r"schema pulito"]),
    "F-direction-by-construction": ("6a47f5054",
        ["disease direction by construction", "A prolyl-hydroxylase inhibitor pushes in the disease direction"], [
        r"disease direction", r"by construction", r"mimic", r"direzione della malattia", r"per costruzione"]),
    "G-table3": ("0f019fa0f", [], [
        r"Table 3.{0,120}(disagree|inconsist|not agree)", r"(disagree|inconsist).{0,120}Table [23]",
        r"margins.{0,80}(disagree|do not agree|inconsist)", r"non.?riconcili", r"in disaccordo"]),
    "H-PDK-unmeasured": ("2824e5367", ["no pdk activity or pdk protein is measured"], [
        r"no PDK (activity|protein)", r"PDK (activity|protein|transcript)\b.{0,60}(not measured|unmeasured|is not)",
        r"(not measured|unmeasured).{0,40}PDK", r"PDK.{0,30}non misurat"]),
    "I-Il6-Tnfa": ("6a47f5054", ["Il6 not Tnf-a", "both significant"], [
        r"Il6 not Tnf", r"both significant", r"both cytokines", r"Il6 and Tnf.{0,60}(significan|raised|increas)",
        r"Tnf.?a.{0,40}significan", r"Il-?6.{0,20}Tnf", r"entrambe significativ"]),
}


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, errors="replace").stdout


def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from walk(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from walk(v, f"{path}[{i}]")
    elif isinstance(o, str):
        yield path, o


def strings(commit):
    for f in git("ls-tree", "-r", "--name-only", commit, *[BASE + d for d in DIRS]).split("\n"):
        short = f[len(BASE):]
        if not f or short.startswith(SKIP) or f.endswith(".py"):
            continue
        body = git("show", f"{commit}:{f}")
        if f.endswith(".json"):
            try:
                yield from ((short, p, s) for p, s in walk(json.loads(body)))
                continue
            except ValueError:
                pass
        for n, line in enumerate(body.split("\n"), 1):
            yield short, f"L{n}", line


def main():
    wanted = sys.argv[1:]
    tip = {}
    for f, _, s in strings(TIP):
        tip.setdefault(f, set()).add(s)
    for cid, (commit, phrases, terms) in CORRECTIONS.items():
        if wanted and cid not in wanted:
            continue
        rx = re.compile("|".join([re.escape(p) for p in phrases] + terms), re.I)
        hits = {}
        for f, p, s in strings(commit):
            m = rx.search(s)
            if m:
                hits.setdefault(s, []).append((f, p, m.start()))
        quoted = {p: sum(p.lower() in s.lower() for s in hits) for p in phrases}
        print(f"\n===== {cid} @ {commit}: {len(hits)} distinct strings; phrase hits {quoted}")
        for i, (s, locs) in enumerate(hits.items(), 1):
            where = sorted({f for f, _, _ in locs})
            alive = sum(s in tip.get(f, ()) for f in where)
            pos = [m.start() for m in rx.finditer(s)]
            print(f"#{i} in {len(where)} files, unchanged at tip in {alive}: {where[:6]} {locs[0][1]}")
            last = -10_000
            for x in pos[:4]:
                if x - last > 220:
                    last = x
                    print("     ...", s[max(0, x - 170):x + 190].replace("\n", " "), "...")


if __name__ == "__main__":
    main()
