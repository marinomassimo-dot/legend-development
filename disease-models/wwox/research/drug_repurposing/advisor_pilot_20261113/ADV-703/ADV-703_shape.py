#!/usr/bin/env python3
"""ADV-703: the SHAPE of the gate's REVIEW findings (counts and classes, no text printed). Read-only.
Usage: python3 -I ADV-703_shape.py <repo root> <gate report json from `public_release_gate.py --skip-clean-clone --report-json F`>
A flagged line is read only to count which features it holds (an age or onset, a relation, a treatment word, a negation, a generated blob); no line is printed."""
import json, os, re, sys, collections
root, rep = sys.argv[1], sys.argv[2]
findings = [f for f in json.load(open(rep))["findings"] if f["severity"] == "REVIEW"]
def file_class(p):
    for prefix, name in (("disease-models/wwox/research/commit_candidates/", "commit_candidates"), ("disease-models/wwox/research/drug_repurposing/advisor_pilot", "advisor_pilot results"),
                         ("disease-models/wwox/research/drug_repurposing/", "drug_repurposing (other)"), ("disease-models/wwox/research/", "research (other)"),
                         ("disease-models/wwox/registries/", "wwox registries/state"), ("disease-models/wwox/state/", "wwox registries/state"), ("disease-models/wwox/", "wwox (other)"),
                         ("framework/eval/", "framework/eval"), ("framework/state/", "framework/state"), ("framework/", "framework (other)")):
        if p.startswith(prefix):
            return name
    return "other: " + p.split("/")[0]
print(f"REVIEW findings {len(findings)} in {len({f['path'] for f in findings})} files (the gate gives one per file and code)")
print("by code:", collections.Counter(f["code"] for f in findings).most_common())
print("by file class:", collections.Counter(file_class(f["path"]) for f in findings).most_common())
print("by extension:", collections.Counter(os.path.splitext(f["path"])[1].lower() or "none" for f in findings).most_common())
NEAR = ("DESCRIBED_INDIVIDUAL_NEAR_ALLELE", "SINGLE_PATIENT_NEAR_ALLELE", "AGE_NEAR_ALLELE")
AGE = re.compile(r"\b\d{1,2}\s?(?:y|yr|yrs|years?|months?|mo|m)\b|\bage[sd]?\b|\bonset\b|alive at|born", re.I)
REL = re.compile(r"\bsister|brother|sibling|cousin|twin|parent|family \d|proband|affected (?:child|individual)", re.I)
TX = re.compile(r"\bresponder|seizure[- ]free|response|treated|ketogenic|diet|dose|mg\b|valpro|levetir|lamotrig|folin|vigabatrin|ACTH|steroid", re.I)
NEG = re.compile(r"\bnot a patient|no patient|not (?:a )?(?:child|patient)|without a patient|non-patient|of a child, or", re.I)
split, pointers = collections.Counter(), []
near = [f for f in findings if f["code"] in NEAR]
for f in near:
    try:
        lines = open(os.path.join(root, f["path"]), encoding="utf-8", errors="replace").read().split("\n")
    except OSError:
        split["file unreadable"] += 1; continue
    line = lines[f["line"] - 1] if 0 < f["line"] <= len(lines) else ""
    blob = len(line) > 1500 or (line.lstrip().startswith(("<", "{")) and len(line) > 600)
    a, r, t = bool(AGE.search(line)), bool(REL.search(line)), bool(TX.search(line))
    if blob: k = "a generated page or data blob (the whole blob is the line)"
    elif NEG.search(line): k = "negated (not a patient ...)"
    elif a and (r or t): k = "an age or onset AND a relation or treatment on the line"; pointers.append((f["path"], f["line"]))
    elif a or r or t: k = "one of age/onset, relation, treatment"
    else: k = "the person word only"
    split[k] += 1
print(f"near-allele family {len(near)} in {len({f['path'] for f in near})} files, by what the flagged line holds:")
for k, n in split.most_common(): print(f"  {n:>4} {k}")
print("pointers to the lines with two kinds of detail (path:line, nothing quoted):")
for p, l in sorted(pointers): print(f"  {p}:{l}")
