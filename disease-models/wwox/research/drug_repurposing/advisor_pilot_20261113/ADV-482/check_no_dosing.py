"""ADV-482 automated check: no dosing, concentration or exposure wording or unit added.

usage: python3 -I check_no_dosing.py BASE_PAGES_DIR NEW_PAGES_DIR BASE_GIT_REF DELTA_PATH
Compares the text of the perampanel card in two Pages builds, and the added lines of the delta against a git ref.
"""
import difflib
import re
import subprocess
import sys
from pathlib import Path

PAT = re.compile(
    r"(\bmg\b|mg/kg|µM|μM|\buM\b|\bnM\b|\bmM\b|IC50|IC_50|\bdos(e|es|ing|age)\b|concentration|exposure|titrat|\bppm\b|µg|ng/mL)",
    re.I,
)


def card(root):
    html = Path(root, "index.html").read_text(encoding="utf-8")
    s = html.index('<section id="compound-analyses"')
    e = html.index("</section>", s)
    m = re.search(r'<article class="ca-card" id="analysis-perampanel">.*?</article>', html[s:e], re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(0)))


base, new, ref, delta = sys.argv[1:5]
b, n = card(base), card(new)
sm = difflib.SequenceMatcher(None, b, n, autojunk=False)
added = "".join(n[j1:j2] for t, i1, i2, j1, j2 in sm.get_opcodes() if t in ("insert", "replace"))
removed = "".join(b[i1:i2] for t, i1, i2, j1, j2 in sm.get_opcodes() if t in ("delete", "replace"))
print("card text chars base/new:", len(b), len(n), "| added", len(added), "removed", len(removed))
print("card added-text hits:", [m.group(0) for m in PAT.finditer(added)])
print("whole new card hits:", [m.group(0) for m in PAT.finditer(n)])
d = subprocess.run(["git", "diff", "-U0", ref, "--", delta], capture_output=True, text=True, check=True).stdout
lines = [x[1:] for x in d.splitlines() if x.startswith("+") and not x.startswith("+++")]
print("delta added lines:", len(lines), "| hits:", [m.group(0) for x in lines for m in PAT.finditer(x)])
