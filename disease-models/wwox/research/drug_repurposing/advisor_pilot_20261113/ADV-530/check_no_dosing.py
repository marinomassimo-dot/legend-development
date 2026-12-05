"""ADV-530 automated check: no dosing, concentration or exposure wording or unit added.

usage: python3 -I check_no_dosing.py BASE_PAGES_DIR NEW_PAGES_DIR NOTE_PATH [NOTE_PATH ...]
For the four cards that may change (bexicaserin, soticlestat, carisbamate, felbamate): the text added between two Pages
builds (and the text removed), the whole new card, and the appended ADV-530 section of each dated note, against the ADV-482
pattern. The word "exposure" is allowed only inside existing card sentences and fixed phrases; anything else is printed.
Added text never carries a digit followed by a mass or molar unit. Hits are printed with digits masked.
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
# fixed phrases that are not an amount: an existing register phrase, the existing phrase "repeated exposure", and the limit statement "not an exposure estimate"
ALLOWED = re.compile(r"exposure-matched|exposure-conditional|an exposure estimate|repeated exposure", re.I)
SLUGS = ("bexicaserin", "soticlestat", "carisbamate", "felbamate")


def card(root, slug):
    html = Path(root, "index.html").read_text(encoding="utf-8")
    s = html.index('<section id="compound-analyses"')
    e = html.index("</section>", s)
    m = re.search(r'<article class="ca-card" id="analysis-%s">.*?</article>' % slug, html[s:e], re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0)))


def mask(s):
    return re.sub(r"\d", "#", s)


base, new, *notes = sys.argv[1:]
bad = 0
for slug in SLUGS:
    b, n = card(base, slug), card(new, slug)
    bw, nw = b.split(" "), n.split(" ")
    sm = difflib.SequenceMatcher(None, bw, nw, autojunk=False)
    added = " ".join(" ".join(nw[j1:j2]) for t, i1, i2, j1, j2 in sm.get_opcodes() if t in ("insert", "replace"))
    removed = " ".join(" ".join(bw[i1:i2]) for t, i1, i2, j1, j2 in sm.get_opcodes() if t in ("delete", "replace"))
    # net new pattern hits over the whole card (a moved or re-worded existing phrase is not new), allowed phrases excluded
    from collections import Counter
    cb = Counter(m.group(0).lower() for m in PAT.finditer(ALLOWED.sub("", b)))
    cn = Counter(m.group(0).lower() for m in PAT.finditer(ALLOWED.sub("", n)))
    hits = [mask(k) for k, v in (cn - cb).items() for _ in range(v)]
    units = [mask(m.group(0)) for m in UNIT.finditer(added)]
    rem_hits = [mask(m.group(0)) for m in PAT.finditer(removed)]
    rem_units = [mask(m.group(0)) for m in UNIT.finditer(removed)]
    print(slug, "card chars base/new:", len(b), len(n), "| added", len(added), "removed", len(removed))
    print("  allowed phrases in added text:", ALLOWED.findall(added))
    print("  added-text pattern hits:", hits, "| digit+unit hits:", units)
    print("  removed-text pattern hits:", rem_hits, "| digit+unit hits:", rem_units)
    print("  whole new card pattern hits (existing wording included):", [mask(m.group(0)) for m in PAT.finditer(n)])
    bad += len(hits) + len(units)
for path in notes:
    t = Path(path).read_text(encoding="utf-8")
    i = t.index("Wording corrections of 2026-12-05")
    t = t[i:]
    hits = [mask(m.group(0)) for m in PAT.finditer(t)]
    units = [mask(m.group(0)) for m in UNIT.finditer(t)]
    print(Path(path).parent.name, "appended section pattern hits:", hits, "| digit+unit hits:", units)
    bad += len(units)
print("RESULT", "FAIL" if bad else "PASS")
