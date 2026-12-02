"""Build judge packets: arm A bundle at c10e7dc9e and neutral copies of the arm texts."""
import json
import random
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(sys.argv[1])
OUT = Path(sys.argv[2])
REF = "c10e7dc9e"
R = "disease-models/wwox/research/drug_repurposing"
ARMS = R + "/advisor_pilot_20261113/brainstorm_20261116/mdt_five_case_arms_sci_20261129"
OPP = R + "/advisor_pilot_20261113/brainstorm_20261116/generative_engine_funding_adv_20261119/it_adv092_20261119/opportunities.tsv"
CASES = {
    "oxcarbazepine": {"dirs": [r"continuous_compounds/oxcarbazepine/"], "term": r"oxcarbazepine", "cards": [], "opp": []},
    "nicotinamide_riboside": {"dirs": [r"continuous_compounds/nicotinamide_riboside/"], "term": r"nicotinamide[ _]riboside", "cards": [], "opp": []},
    "lithium": {"dirs": [r"fig7_quant_ethosuximide_lithium_sci_20261115/"], "term": r"lithium",
                "cards": ["cards/G01_lithium_gsk3.card.json"], "opp": ["OPP-04"]},
    "ethosuximide": {"dirs": [r"ethosuximide_[a-z0-9_]*20261123/", r"fig7_quant_ethosuximide_lithium_sci_20261115/"],
                     "term": r"ethosuximide", "cards": ["cards/H01_apinocaltamide_ttype.card.json", "cards_early/EB-ETX-01.card.json"], "opp": ["OPP-03"]},
    "perampanel": {"dirs": [r"perampanel_[a-z0-9_]*2026112\d/"], "term": r"perampanel", "cards": [], "opp": []},
}


def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True, check=True).stdout


def show(path):
    return git("show", f"{REF}:{path}")


def bundle(spec, tree):
    parts = []
    for rx in spec["dirs"]:
        for p in tree:
            if re.match(re.escape(R) + "/" + rx, p) and p.endswith(".md"):
                parts.append((p, show(p)))
    for c in spec["cards"]:
        if f"{R}/{c}" in tree:
            parts.append((f"{R}/{c}", show(f"{R}/{c}")))
    reg = f"{R}/continuous_compounds/README.md"
    paras = [x for x in show(reg).split("\n\n") if x.startswith("**") and re.search(spec["term"], x.split(".")[0], re.I)]
    rows = [x for x in show(reg).splitlines() if x.startswith("|") and re.search(spec["term"], x[:80], re.I)]
    parts.append((reg + " (matching entries and rows)", "\n\n".join(paras + rows)))
    port = f"{R}/research_portfolio.tsv"
    lines = show(port).splitlines()
    parts.append((port + " (matching rows)", "\n".join([lines[0]] + [x for x in lines[1:] if re.search(spec["term"], x, re.I)])))
    if spec["opp"]:
        o = show(OPP).splitlines()
        parts.append((OPP + " (rows)", "\n".join([o[0]] + [x for x in o[1:] if x.split("\t")[0] in spec["opp"]])))
    return "".join(f"\n\n===== FILE: {p} =====\n{t}" for p, t in parts)


def neutral(text):
    """Drop the answers, new-source and not-done sections and the words that name the block."""
    sections = re.split(r"(?m)^(?=#{1,2} )", text)
    kept = [s for s in sections if not re.match(r"#{1,2} (Answers\b|Sources newly opened|Not done)", s)]
    out = "".join(kept)
    out = re.sub(r"\s*\(arm [^)]*\)", "", out)
    out = re.sub(r"\barm [AB]\b'?", "the earlier material", out)
    out = re.sub(r"(?m)^## 1a\..*$", "## 1a. Further considerations", out)
    out = re.sub(r"\bMDT\b[ -]?(block)?", "", out)
    return out


def main():
    tree = set(git("ls-tree", "-r", "--name-only", REF, R).splitlines())
    ordered = sorted(tree)
    rng = random.Random(20261129)
    key = {}
    for case, spec in CASES.items():
        d = OUT / case
        d.mkdir(parents=True, exist_ok=True)
        texts = {"A": bundle(spec, ordered)}
        for arm, name in (("B", "B_producer_dossier.md"), ("Aprime", "Aprime_producer_dossier.md"), ("Aq", "Aq_producer_dossier.md")):
            p = REPO / ARMS / case / name
            if p.exists():
                body = neutral(p.read_text(encoding="utf-8"))
                if arm in ("B", "Aq"):  # references to the question ids would reveal the arm
                    body = re.sub(r"\b[QD][1-8]\b", "[ref]", body)
                texts[arm] = body
                (d.parent.parent / "full").mkdir(exist_ok=True)
                (d.parent.parent / "full" / f"{case}_{arm}.md").write_text(p.read_text(encoding="utf-8"), encoding="utf-8")
        arms = sorted(texts)
        rng.shuffle(arms)
        for label, arm in zip("XYZW", arms):
            (d / f"text_{label}.md").write_text(texts[arm], encoding="utf-8")
            key.setdefault(case, {})[label] = arm
        print(case, {k: len(v) for k, v in texts.items()})
    (OUT.parent / "KEY_do_not_give_to_judges.json").write_text(json.dumps(key, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
