"""ADV-568: count molar/mass unit-bearing figures OUTSIDE the Compound Analyses section of a Pages build (index.html rest, other text files,
report PDFs through pdftotext). Reports kinds and counts per file; every digit in a printed context is masked.
usage: package_molar_scan.py <pages dir>"""
import html
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

# 2026-12-07 (HE): the unit patterns are the release gate's, which also reads a lower-case litre, a vehicle percentage, Italian forms and a
# number written as a word. The logs in this folder were produced with the earlier patterns (git history holds them).
_SPEC = importlib.util.spec_from_file_location("release_gate", Path(__file__).resolve().parents[6] / "scripts/public_release_gate.py")
GATE = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = GATE
_SPEC.loader.exec_module(GATE)

UNIT = GATE.CONCENTRATION_FIGURE
root = Path(sys.argv[1])
sec_text = ""
tot = 0
for f in sorted(root.rglob("*")):
    if not f.is_file():
        continue
    if f.suffix == ".pdf":
        txt = subprocess.run(["pdftotext", "-q", str(f), "-"], capture_output=True, text=True).stdout
    elif f.suffix in (".html", ".md", ".json", ".txt", ".tsv", ".js", ".css"):
        txt = f.read_text(encoding="utf-8", errors="replace")
        if f.name == "index.html":
            s = txt.index('<section id="compound-analyses"')
            e = txt.index("</section>", s) + len("</section>")
            txt = txt[:s] + " " + txt[e:]
        if f.suffix in (".html", ".json"):
            txt = html.unescape(re.sub(r"<[^>]+>", " ", txt))
    else:
        continue
    txt = re.sub(r"\s+", " ", txt)
    hits = list(UNIT.finditer(txt))
    if hits:
        tot += len(hits)
        print(f"{f.relative_to(root)}: {len(hits)} unit-bearing figure(s)")
        for m in hits[:6]:
            ctx = txt[max(0, m.start() - 70): m.end() + 40]
            print("    ", re.sub(r"\d", "#", ctx))
print("TOTAL figures outside the section:", tot)
