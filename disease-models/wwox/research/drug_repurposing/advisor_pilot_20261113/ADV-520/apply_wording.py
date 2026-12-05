#!/usr/bin/env python3
"""ADV-520: replace the ambiguous "park / defer ... priority" clause in the card leads of
continuous_compounds/README.md by "no ... is assigned now", changing nothing else.

Usage: apply_wording.py <worktree root> <changes.tsv> [--write]
Without --write the register is not touched (a dry run that prints the counts). The edit is restricted to the first
checkpoint line of each card (the line the page card is built from) and to the one sentence of its lead that carries the
wording. For every card the generator (framework/scripts/repurposing_compound_analyses.py, imported, not copied) is run
on the edited register and the card's group must be unchanged: when the plain replacement would move a card, the keyed
variant "Follow-up deferred: no ... is assigned now" (it keeps the word the generator keys the group on) is tried; if that
also moves the card, the card is left unchanged and listed. No digit is introduced (checked). No dose, amount or
concentration is involved.
"""
import sys, re
from pathlib import Path

root = Path(sys.argv[1]).resolve()
dr = root / "disease-models/wwox/research/drug_repurposing"
sys.path.insert(0, str(root / "framework" / "scripts"))
import repurposing_compound_analyses as g

README = dr / "continuous_compounds/README.md"
original = README.read_text(encoding="utf-8")
lines = original.split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("## Current checkpoint"))

X = r"(?P<x>(?:[\wα-ω-]+\s+){0,6}?(?:priority|prioritization))"
TRIAL_INITIAL = re.compile(r"^(?P<v>Parked for|Park for|Defer)\s+(?:an?\s+)?(?P<x>(?:[\w-]+\s+){0,3}?WWOX trial)\b(?P<tail>.*)$", re.S)
TRIAL_CONJ = re.compile(r"\s+and\s+defer\s+(?:an?\s+)?(?P<x>direct WWOX trial)\.$")
PASSIVE = re.compile(r",\s+with\s+(?P<x>(?:[\w-]+\s+){0,4}?priority)\s+deferred\.$")
INITIAL = re.compile(rf"^(?P<v>Parked for|Park for|Deferred for|Defer|Park|Hold)\s+{X}\b(?P<tail>.*)$", re.S)
CONJ = re.compile(rf"\s+and\s+(?P<v>defer|park|hold)(?:\s+for)?\s+{X}\b(?P<tail>.*)$", re.S)
LEAD_RETAIN = re.compile(rf"^(?P<v>Park for|Park|Defer)\s+{X}\s+and\s+(?P<keep>retain|keep)\b(?P<tail>.*)$", re.S)
SCOPE = re.compile(r"pediatric|WWOX|trial|clinical", re.I)
SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z\"(\[])")
# One card whose wording names the product inside the verb phrase: the clause is rewritten by hand and keeps the product.
MANUAL = {
    "pantethine": ("Park oral pantethine for pediatric WWOX trial priority.",
                   "no pediatric WWOX trial priority is assigned now for oral pantethine."),
}


def tail_text(tail: str) -> str:
    """The rest of the sentence after the priority noun, kept in meaning and attached so it cannot read as an assignment."""
    t = tail.strip()
    if t in ("", "."):
        return "."
    if t.startswith("("):
        return " " + t
    m = re.match(r"(pending|until)\s+(.*)$", t, re.S)
    if m:
        return f"; that waits {'on' if m.group(1) == 'pending' else 'until'} {m.group(2)}"
    m = re.match(r"given\s+(.*)$", t, re.S)
    if m:
        return f", given {m.group(1)}"
    raise ValueError("unhandled tail: " + t)


def rewrite_sentence(s: str, keyed: bool):
    """Return (new sentence, form label) or None when the sentence is out of scope."""
    m = TRIAL_INITIAL.match(s)
    if m and not re.match(r"\s*priorit", m.group("tail")):
        tail = m.group("tail").strip()
        if tail == ".":
            body, form = f"no {m.group('x')} is proposed now.", m.group("v") + " ... trial"
        elif re.match(r"and retained as\b", tail):
            body, form = f"no {m.group('x')} is proposed now, and it is " + tail[len("and "):], m.group("v") + " ... trial and retained"
        else:
            return None  # an elliptical tail (for example "and as a primary ... probe") is left for the card's owner
        new = ("Follow-up deferred: " + body) if keyed else (body[0].upper() + body[1:])
        return new, form
    m = TRIAL_CONJ.search(s)
    if m:
        return s[:m.start()] + f"; no {m.group('x')} is proposed now.", "and defer ... trial"
    m = PASSIVE.search(s)
    if m:
        return s[:m.start()] + f", with no {m.group('x')} assigned now.", "priority deferred (passive)"
    m = LEAD_RETAIN.match(s)
    if m and SCOPE.search(m.group("x")):
        return (f"No {m.group('x')} is assigned now; {m.group('keep')}{m.group('tail')}", m.group("v") + " ... and retain")
    m = INITIAL.match(s)
    if m and SCOPE.search(m.group("x")):
        body = f"no {m.group('x')} is assigned now" + tail_text(m.group("tail"))
        new = ("Follow-up deferred: " + body) if keyed else (body[0].upper() + body[1:])
        return new, m.group("v")
    m = CONJ.search(s)
    if m and SCOPE.search(m.group("x")):
        new = s[:m.start()] + f"; no {m.group('x')} is assigned now" + tail_text(m.group("tail"))
        return new, "and " + m.group("v")
    return None


def build(keyed_slugs: set):
    """Return (new lines, changes) for the register, with the keyed variant on the given slugs."""
    new_lines = list(lines)
    changes = []
    seen = set()
    for i in range(start + 1, len(lines)):
        m = re.match(r"\*\*(.+?)\*\*\s*(.*)", lines[i])
        if not m:
            continue
        label, body = m.groups()
        links = g.dossier_links(dr, body, "continuous_compounds/")
        if not links:
            continue
        slug = next(iter(links)).split("/")[1]
        if slug in seen:
            continue
        seen.add(slug)
        lead = re.split(r"\s+\[", body, maxsplit=1)[0]
        parts = SENT.split(lead)
        for k, s in enumerate(parts):
            if slug in MANUAL and s == MANUAL[slug][0]:
                new, form = ("Follow-up deferred: " + MANUAL[slug][1]) if slug in keyed_slugs else (
                    MANUAL[slug][1][0].upper() + MANUAL[slug][1][1:]), "Park <product> for ... priority"
            else:
                r = rewrite_sentence(s, slug in keyed_slugs)
                if r is None:
                    continue
                new, form = r
            if new == s:
                continue
            new_lead = lead.replace(s, new, 1)
            new_lines[i] = lines[i].replace(lead, new_lead, 1)
            changes.append(dict(slug=slug, line=i + 1, form=form, old=s, new=new, keyed=slug in keyed_slugs))
    return new_lines, changes


def groups_for(text_lines):
    real = g.read_register
    token = "\n".join(text_lines)
    g.read_register = lambda d, rel: token if rel == "continuous_compounds/README.md" else real(d, rel)
    try:
        return {s: (c["group"], c["result"]) for s, c in g.programme_cards(dr).items()}
    finally:
        g.read_register = real


before = groups_for(lines)
keyed = set()
for _ in range(3):
    new_lines, changes = build(keyed)
    after = groups_for(new_lines)
    moved = {s for s in before if after.get(s, (None,))[0] != before[s][0]}
    if not moved:
        break
    newly_keyed = {s for s in moved if s not in keyed}
    if not newly_keyed:
        break
    keyed |= newly_keyed
left = {}
if moved:
    # a card that still moves with the keyed variant is left unchanged: rebuild without it
    left = {s: before[s][0] + " -> " + after[s][0] for s in moved}
    new_lines, changes = build(keyed)
    for c in [c for c in changes if c["slug"] in moved]:
        new_lines[c["line"] - 1] = lines[c["line"] - 1]
    changes = [c for c in changes if c["slug"] not in moved]
    after = groups_for(new_lines)
    moved = {s for s in before if after.get(s, (None,))[0] != before[s][0]}
assert not moved, moved
for c in changes:
    assert not re.search(r"\d", c["new"]) or re.search(r"\d", c["old"]), c
with open(sys.argv[2], "w") as f:
    f.write("slug\tline\tform\tkeyed_variant\told_sentence\tnew_sentence\n")
    for c in changes:
        f.write("\t".join([c["slug"], str(c["line"]), c["form"], str(int(c["keyed"])), c["old"], c["new"]]) + "\n")
print("cards changed:", len(changes), "| keyed variant on:", len([c for c in changes if c["keyed"]]),
      "| left unchanged because the group would move:", left or "none")
if "--write" in sys.argv:
    README.write_text("\n".join(new_lines), encoding="utf-8")
    print("register written")
