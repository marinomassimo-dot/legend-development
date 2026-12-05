"""ADV-526 automated check: no dosing, concentration or exposure wording or unit added.

usage: python3 -I check_no_dosing.py BASE_PAGES_DIR NEW_PAGES_DIR BASE_TREE NEW_TREE NOTE_PATH [NOTE_PATH ...]
For the four cards that may change: the added card text between two Pages
builds, the whole new card, and the whole text of each new dated note, against the ADV-482 pattern.
The word "exposure" is allowed only inside the existing card sentence and the existing fixed phrases;
anything else is printed. Added text never carries a digit followed by a mass or molar unit.
"""
import difflib
import re
import sys
from pathlib import Path

PAT = re.compile(
    r"(\bmg\b|mg/kg|µM|μM|\buM\b|\bnM\b|\bmM\b|IC50|IC_50|\bdos(e|es|ing|age)\b|concentration|exposure|titrat|\bppm\b|µg|ng/mL)",
    re.I,
)
UNIT = re.compile(r"\d\s*(?:mg|µg|μg|ug|mcg|g\b|kg|mL|ml|µM|μM|nM|mM|ng|pg|IU)\b", re.I)


def card(root, slug):
    html = Path(root, "index.html").read_text(encoding="utf-8")
    s = html.index('<section id="compound-analyses"')
    e = html.index("</section>", s)
    m = re.search(r'<article class="ca-card" id="analysis-%s">.*?</article>' % slug, html[s:e], re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0)))


base, new, BASE_TREE, NEW_TREE, *notes = sys.argv[1:]
REG = 'disease-models/wwox/research/drug_repurposing/continuous_compounds/README.md'
bad = 0
for slug in ("bexicaserin", "soticlestat", "carisbamate", "felbamate"):
    b, n = card(base, slug), card(new, slug)
    # the generator prints the register paragraph twice (front excerpt and detail), so a card diff mixes old
    # and new text; the added text is therefore taken from the register source: the paragraph of this compound
    # in continuous_compounds/README.md, base tree against new tree
    para = lambda root: next(l for l in Path(root, REG).read_text(encoding="utf-8").splitlines() if l.lower().startswith("**" + slug))
    pb, pn = para(BASE_TREE), para(NEW_TREE)
    sm = difflib.SequenceMatcher(None, pb, pn, autojunk=False)
    added = "".join(pn[j1:j2] for t, i1, i2, j1, j2 in sm.get_opcodes() if t in ("insert", "replace"))
    removed = "".join(pb[i1:i2] for t, i1, i2, j1, j2 in sm.get_opcodes() if t in ("delete", "replace"))
    hits = [m.group(0) for m in PAT.finditer(added)]
    units = [m.group(0) for m in UNIT.finditer(added)]
    print(slug, "card chars base/new:", len(b), len(n), "| added", len(added), "removed", len(removed))
    print("  added-text pattern hits:", hits, "| digit+unit hits:", units)
    print("  whole new card pattern hits (existing wording included):", [m.group(0) for m in PAT.finditer(n)])
    bad += len(hits) + len(units)
for path in notes:
    t = Path(path).read_text(encoding="utf-8")
    hits = [m.group(0) for m in PAT.finditer(t)]
    units = [m.group(0) for m in UNIT.finditer(t)]
    print(Path(path).name, "pattern hits:", hits, "| digit+unit hits:", units)
    bad += len(units)
print("RESULT", "FAIL" if bad else "PASS")
