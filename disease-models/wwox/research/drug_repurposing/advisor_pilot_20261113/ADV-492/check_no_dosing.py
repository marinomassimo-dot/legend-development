"""ADV-492 automated no-dosing check, four cards (adapted from ADV-482/check_no_dosing.py).

usage: python3 -I check_no_dosing.py BASE_PAGES_DIR NEW_PAGES_DIR BASE_GIT_REF DELTA_PATH [DELTA_PATH ...]
For each of perampanel, ganaxolone, tideglusib and lithium: the added card text (character diff) and the whole new card are
matched against the dosing, concentration and exposure patterns; the added lines of each delta note (git diff against BASE_GIT_REF)
and of continuous_compounds/README.md are matched too. A match prints the matched word only (never a number context).
Also lists every unit-bearing number in the ADDED card text, so a reviewer can see that none is a drug amount.
"""
import difflib
import re
import subprocess
import sys
from pathlib import Path

PAT = re.compile(
    r"(\bmg\b|mg/kg|µM|μM|\buM\b|\bnM\b|\bmM\b|IC50|IC_50|\bdos(e|es|ed|ing|age)\b|concentration|exposure|titrat|\bppm\b|µg|ng/mL|body weight|per kg|i\.p\.|intraperitoneal)",
    re.I,
)
UNITS = re.compile(r"\d+(?:\.\d+)?\s*(?:mV|ms|Hz|pA|nA|MΩ|pS|%|points|log2|h\b|minute|-minute|-amino-acid)", re.I)
CARDS = ("perampanel", "ganaxolone", "tideglusib", "lithium")


def card(root, slug):
    html = Path(root, "index.html").read_text(encoding="utf-8")
    s = html.index('<section id="compound-analyses"')
    e = html.index("</section>", s)
    m = re.search(r'<article class="ca-card" id="analysis-%s">.*?</article>' % slug, html[s:e], re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0)))


base, new, ref = sys.argv[1:4]
deltas = sys.argv[4:]
total_hits = 0
for slug in CARDS:
    b, n = card(base, slug), card(new, slug)
    sm = difflib.SequenceMatcher(None, b, n, autojunk=False)
    added = "".join(n[j1:j2] for t, i1, i2, j1, j2 in sm.get_opcodes() if t in ("insert", "replace"))
    removed = "".join(b[i1:i2] for t, i1, i2, j1, j2 in sm.get_opcodes() if t in ("delete", "replace"))
    h1 = [m.group(0) for m in PAT.finditer(added)]
    h2 = [m.group(0) for m in PAT.finditer(n)]
    total_hits += len(h1) + len(h2)
    print(f"{slug}: card chars base {len(b)} new {len(n)} | added {len(added)} removed {len(removed)} | added-text hits {h1} | whole-card hits {h2}")
    print(f"   unit-bearing numbers in the added text (none is a drug amount if each is a measured source value): {sorted(set(m.group(0) for m in UNITS.finditer(added)))}")
for d in deltas:
    out = subprocess.run(["git", "diff", "-U0", ref, "--", d], capture_output=True, text=True, check=True).stdout
    lines = [x[1:] for x in out.splitlines() if x.startswith("+") and not x.startswith("+++")]
    hits = [m.group(0) for x in lines for m in PAT.finditer(x)]
    total_hits += len(hits)
    print(f"{d}: added lines {len(lines)} | hits {hits}")
print("TOTAL pattern hits:", total_hits)
