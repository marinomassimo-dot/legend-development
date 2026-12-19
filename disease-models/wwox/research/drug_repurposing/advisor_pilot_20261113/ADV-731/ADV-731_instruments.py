#!/usr/bin/env python3
"""ADV-731: score I1 (quoted phrases) and I2 (cited identifiers) on the followers of two corrections.

Read-only; run from the repository root. Trees are read with git, at the commit that first
recorded each correction.
"""
import re
import subprocess

W = "disease-models/wwox/"
BS = W + "research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/"

# Not a living record: generated surfaces, verbatim audit material, receipts, dossiers, session logs.
NOT_LIVING = re.compile(
    r"/view/|/join/|\.html$|receipts|fulltext_dossiers|locator_audits|_audit|session_eval|"
    r"/analysis/data/|pathograph_inventory|/brief\.md$|\.py$|\.jsonl$"
)

CASES = {
    "CLAIM 021 (S53)": {
        "tree": "de694f1af",
        "source": BS + "claim021_wording_audit_sci_20261119/CLAIM021_WORDING_AUDIT_VERDICT_SCI_20261119.md",
        "ids": r"CLAIM 021|PAPER 031|34634460",
        "followers": [
            W + "analysis/mechanism_intervention_map.md",
            W + "analysis/metabolic_differential_vulnerability_reposed_20260922.md",
            W + "disease_model.md",
            W + "meta/meta_network_myelin_glia_current.md",
            W + "registries/paper_registry_current.md",
            W + "registries/working_model_current.md",
            W + "research/research_lines_current.md",
            BS + "ARM_TABLE_V9_NOTES_IT_20261117.md",
        ],
    },
    "closing synthesis (S21)": {
        "tree": "4d0dbe3aa",
        "source": BS + "it_synthesis_audit_20261116",
        "ids": r"Breton 2021|34634460|CLAIM 021",
        "followers": [BS + "OPERATOR_REPORT_DRAFT.md"],
    },
}


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, errors="replace").stdout


def quoted_phrases(tree, source):
    """Quoted spans of two words or more in the file or folder that records the correction."""
    names = git("ls-tree", "-r", "--name-only", tree, source).split()
    text = "\n".join(git("show", f"{tree}:{n}") for n in names if n.endswith(".md"))
    spans = re.findall(r'«([^»\n]{8,120})»|"([^"\n]{8,120})"|“([^”\n]{8,120})”|`([^`\n]{8,120})`|'
                       r"(?<![A-Za-z])'([^'\n]{8,120})'(?![A-Za-z])", text)
    found = {next(x for x in s if x).strip(" .…").lower() for s in spans}
    return {p for p in found if len(p.split()) >= 2 and "/" not in p}


def living(tree, pattern, *flags):
    out = git("grep", "-I", "-l", *flags, "-e", pattern, tree, "--", W).split("\n")
    names = [line.split(":", 1)[1] for line in out if line]
    return [n for n in names if not NOT_LIVING.search("/" + n)]


for label, case in CASES.items():
    tree = case["tree"]
    phrases = quoted_phrases(tree, case["source"])
    bodies = {f: git("show", f"{tree}:{f}").lower() for f in case["followers"]}
    by_phrase = [f for f, b in bodies.items() if any(p in b for p in phrases)]
    listed_i1 = set()
    for p in sorted(phrases):
        listed_i1.update(living(tree, p, "-i", "-F"))
    by_id = [f for f, b in bodies.items() if re.search(case["ids"], b, re.I)]
    listed_i2 = living(tree, case["ids"], "-i", "-E")
    n = len(case["followers"])
    print(f"## {label} at {tree}: {n} follower record(s), {len(phrases)} quoted phrases")
    print(f"   I1 reaches {len(by_phrase)}/{n}; records it lists: {len(listed_i1)}")
    print(f"   I2 reaches {len(by_id)}/{n}; records it lists: {len(listed_i2)}")
    for f in case["followers"]:
        hits = sorted((p for p in phrases if p in bodies[f]), key=len, reverse=True)[:2]
        print(f"     {f.split('/')[-1]:55s} I1={'y' if f in by_phrase else 'n'} I2={'y' if f in by_id else 'n'} {hits}")


# Not pre-registered (added after the scores above): only the words the correction replaced,
# as its author named them, instead of every quoted span.
SUPERSEDED = {
    "CLAIM 021 (S53)": ["primary network-state", "directly destabili", "network-state pathology"],
    "closing synthesis (S21)": ["every scoring thread", "only agent with a WWOX experiment"],
}

print("\n## superseded words only (not pre-registered)")
for label, case in CASES.items():
    tree = case["tree"]
    listed = set()
    for p in SUPERSEDED[label]:
        listed.update(living(tree, p, "-i", "-F"))
    reached = [f for f in case["followers"] if f in listed]
    missed = [f.split("/")[-1] for f in case["followers"] if f not in listed]
    print(f"   {label}: reaches {len(reached)}/{len(case['followers'])}; records it lists: {len(listed)}; misses {missed}")
