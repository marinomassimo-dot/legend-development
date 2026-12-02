"""Draw the negative control and the fifth case of the MDT test (IT, 2026-11-29, ADV-344).

Rule written and committed before the first run; reads only the compound checkpoint
and the folder names, never a compound dossier.

Negative control (IT's rule). Pool: a licensed antiseizure medicine that
(1) has a compound folder, so arm A is not empty;
(2) is framed on one mechanism, with no second developmental or disease-modifying arm;
(3) has no portfolio row, card, decision dossier or WWOX-linked molecular pilot.
Examined and left out: carbamazepine (portfolio row, early card), phenytoin
(sodium-channel transcript pilot), lacosamide (CRMP2 arm), lamotrigine (HCN arm),
cenobamate and multi-mechanism medicines, eslicarbazepine (no folder). Clinical
exposure of WWOX patients is not a premise. Pool: oxcarbazepine, rufinamide.

Fifth case (HE's rule, ADV-342 section 2, as operationalised here).
Population: entries of "Current checkpoint" that say park or defer, one per dossier
folder (the folder of the entry's first local link; the latest entry wins), minus the
four other cases and the compounds that already carry a decision dossier.
Stratum: (clinical domain, reason for parking), both read mechanically from the
checkpoint entry. The comparison table has a pathway for about 70 compounds only, so
pathway is recorded and is not part of the stratum. A stratum is drawn uniformly
among those with at least three compounds, then a compound uniformly inside it.
Seed 20261129. Fallback order: the rest of the drawn stratum, shuffled.
"""
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECKPOINT = HERE.parent / "continuous_compounds" / "README.md"
SEED = 20261129
CONTROL_POOL = ["oxcarbazepine", "rufinamide"]
REFERENCE = {"ethosuximide", "perampanel", "lithium"}
DECISION_DOSSIER = {  # it_adv092_20261119/opportunities.tsv, OPP-01..OPP-10
    "bumetanide": "OPP-01", "memantine": "OPP-02", "ketamine": "OPP-02",
    "ethosuximide": "OPP-03", "lithium": "OPP-04", "retigabine": "OPP-05",
    "ezogabine": "OPP-05", "sodium_lactate": "OPP-08",
    "decanoic_acid": "OPP-08", "triheptanoin": "OPP-08",
}
DOMAINS = [  # most keyword hits wins; ties by this order; none -> other
    ("myelin_glia", r"myelin|oligodendr|astrocy|microglia|\bglia"),
    ("energy", r"mitochondr|energy|metabol|glucose|pyruvate|lactate|ketone|\bATP\b|redox|oxidat"),
    ("development", r"maturation|differentiat|neurogenesis|migration|neurite|developmental (?:outcome|gain|effect)"),
    ("seizure", r"seizure|\bburst|excitab|firing|synap|epile|discharge"),
]
REASONS = [  # first match wins, on the park/defer and reopen sentences
    ("safety", r"safety|toxic|adverse|\bharm|contraindicat|hepat|teratogen"),
    ("negative_evidence", r"negative|no benefit|failed|did not|does not|not (?:separat|identif|establish|support|find)"),
    ("exposure", r"exposure|concentration|pharmacokinetic|brain level|penetration"),
    ("developmental_stage", r"age-relevant|juvenile|neonatal|developmental stage|age-matched"),
    ("missing_wwox_measurement", r"wwox"),
]


def entries():
    text = CHECKPOINT.read_text(encoding="utf-8")
    section = text.split("\n## Current checkpoint", 1)[1].split("\n## ", 1)[0]
    return [p.strip() for p in section.split("\n\n") if p.strip().startswith("**")]


def folder_of(entry):
    m = re.search(r"\]\(([a-z0-9_]+)/[^)]*\)", entry)
    return m.group(1) if m else None


def domain_of(entry):
    body = re.sub(r"\]\([^)]*\)", "]", entry)
    counts = [(len(re.findall(rx, body, re.I)), -i, name) for i, (name, rx) in enumerate(DOMAINS)]
    best = max(counts)
    return best[2] if best[0] else "other"


def reason_of(entry):
    body = re.sub(r"\[[^\]]*\]\([^)]*\)", "", entry)
    sentences = re.split(r"(?<=\.)\s+", body)
    chosen = " ".join(s for s in sentences if re.search(r"park|defer|reopen", s, re.I))
    for name, rx in REASONS:
        if re.search(rx, chosen, re.I):
            return name
    return "other"


def pathways():
    out = {}
    for line in CHECKPOINT.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) > 8 and re.fullmatch(r"[a-z0-9_]+", cells[1]):
            out[cells[1]] = cells[3]
    return out


def main():
    all_entries = entries()
    parked = [e for e in all_entries if re.search(r"\b(park|parked|parking|defer|deferred|deferring)\b", e, re.I)]
    control = random.Random(SEED).choice(sorted(CONTROL_POOL))
    population = {}
    unlinked = 0
    for entry in parked:
        folder = folder_of(entry)
        if folder is None:
            unlinked += 1
            continue
        population[folder] = entry
    excluded = {}
    for folder in list(population):
        if folder in REFERENCE or folder == control:
            excluded[folder] = "test case"
        elif folder in DECISION_DOSSIER:
            excluded[folder] = "decision dossier " + DECISION_DOSSIER[folder]
        elif not (CHECKPOINT.parent / folder).is_dir():
            excluded[folder] = "folder missing"
    for folder in excluded:
        del population[folder]
    path = pathways()
    rows = {f: (domain_of(e), reason_of(e), path.get(f, "")) for f, e in population.items()}
    strata = {}
    for f, (d, r, _) in rows.items():
        strata.setdefault((d, r), []).append(f)
    eligible = sorted(k for k, v in strata.items() if len(v) >= 3)
    rng = random.Random(SEED)
    stratum = rng.choice(eligible)
    members = sorted(strata[stratum])
    fifth = rng.choice(members)
    rest = [m for m in members if m != fifth]
    rng.shuffle(rest)
    lines = [
        f"# seed\t{SEED}",
        f"# checkpoint entries\t{len(all_entries)}",
        f"# park or defer entries\t{len(parked)}",
        f"# park or defer entries without a local folder link\t{unlinked}",
        f"# population compounds\t{len(population)}",
        "# excluded\t" + "; ".join(f"{k} ({v})" for k, v in sorted(excluded.items())),
        f"# eligible strata\t{len(eligible)} of {len(strata)}",
        f"# negative control\t{control}\tpool: {', '.join(sorted(CONTROL_POOL))}",
        f"# drawn stratum\t{stratum[0]} / {stratum[1]} ({len(members)} compounds)",
        f"# fifth case\t{fifth}",
        "# fallback order\t" + ", ".join(rest),
        "compound\tclinical_domain\tpark_reason\tpathway\tin_drawn_stratum",
    ]
    for f in sorted(rows):
        d, r, p = rows[f]
        lines.append(f"{f}\t{d}\t{r}\t{p}\t{'yes' if (d, r) == stratum else ''}")
    meta = [x for x in lines if x.startswith("# ")]
    table = [x for x in lines if not x.startswith("# ")]
    (HERE / "fifth_case_draw.tsv").write_text("\n".join(table) + "\n", encoding="utf-8")
    (HERE / "fifth_case_draw_result.txt").write_text(
        "\n".join(x[2:].replace("\t", ": ", 1) for x in meta) + "\n", encoding="utf-8")
    print("\n".join(lines[:11]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
