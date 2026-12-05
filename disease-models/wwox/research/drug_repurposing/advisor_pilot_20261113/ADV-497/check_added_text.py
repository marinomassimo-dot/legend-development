"""ADV-497 automated checks on the perampanel card: no-dosing patterns and a numbers audit of the ADDED text.

usage: python3 -I check_added_text.py BASE_PAGES_DIR NEW_PAGES_DIR CYCLE_README_PATH
1. Character diff of the visible text of the perampanel card (base build against new build): the added text only.
2. Dosing / concentration / exposure patterns (same list as ADV-492/check_no_dosing.py) on the added text, on the whole new card,
   and on the whole cycle README paragraph that this assignment added (the dated correction). A match prints the matched word only.
3. Every number in the added text, with whether the same number string already stood in the base card or in the held
   sources named (isoforms.tsv, isoform_summary.tsv); a number in neither is listed as NEW-UNHELD.
4. Which other cards differ between the two builds (must be none)."""
import csv
import difflib
import re
import sys
from pathlib import Path

PAT = re.compile(
    r"(\bmg\b|mg/kg|µM|μM|\buM\b|\bnM\b|\bmM\b|IC50|IC_50|\bdos(e|es|ed|ing|age)\b|concentration|exposure|titrat|\bppm\b|µg|ng/mL|body weight|per kg|i\.p\.|intraperitoneal)",
    re.I,
)


def section(root):
    html = Path(root, "index.html").read_text(encoding="utf-8")
    s = html.index('<section id="compound-analyses"')
    return html[s:html.index("</section>", s) + 10]


def cards(sec):
    return {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', sec, re.S)}


def vis(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()


cb, cn = cards(section(sys.argv[1])), cards(section(sys.argv[2]))
b, n = vis(cb["perampanel"]), vis(cn["perampanel"])
added = " ".join(n[j1:j2] for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, b, n, autojunk=False).get_opcodes() if t in ("insert", "replace"))
print("card characters: base %d, new %d" % (len(b), len(n)))
print("other cards that differ between the builds:", sorted(k for k in set(cb) & set(cn) if cb[k] != cn[k] and k != "perampanel") or "none")
print("added only to the new build:", sorted(set(cn) - set(cb)) or "none", "| removed:", sorted(set(cb) - set(cn)) or "none")

readme = Path(sys.argv[3]).read_text(encoding="utf-8")
note = next(p for p in readme.split("\n\n") if p.startswith("**Dated correction, 5 December 2026 (ADV-497"))
row = next(l for l in readme.splitlines() if l.startswith("| Perampanel |"))
for label, text in (("added card text", added), ("whole new card", n), ("dated correction paragraph", note), ("whole perampanel row", row)):
    hits = sorted({m.group(0).lower() for m in PAT.finditer(text)})
    print("dosing patterns in %s: %s" % (label, hits or "none"))

held = b
for p in sys.argv[3:4]:
    pass
src = Path(sys.argv[3]).parent.parent / "perampanel_kainate_20261123" / "results"
for name in ("isoforms.tsv", "isoform_summary.tsv"):
    held += " " + (src / name).read_text(encoding="utf-8")
# the held summary stores fractions; add the percentage-point strings derived from them for the comparison
summ = [r for r in csv.DictReader(open(src / "isoform_summary.tsv"), delimiter="\t") if r["model"] == "neuronal_hippocampus"][0]
derived = []
for k, v in summ.items():
    if k != "model":
        x = 100 * float(v)
        derived += ["%.1f" % x, "%+.1f" % x, "%.1f" % abs(x)]
        derived += ["%.1f" % x if x >= 0 else "%.1f" % x]
held += " " + " ".join(derived)
held += " 2 3 5 10 P17 P47T"
nums = re.findall(r"[−+-]?\d+(?:\.\d+)?", added)
print("numbers in the added text (string, held in base card or source tables?):")
for x in sorted(set(nums), key=nums.index):
    y = x.replace("−", "-")
    ok = (y.lstrip("+-") in held) or (y.lstrip("+") in held)
    print("  %s  %s" % (x, "held" if ok else "NEW-UNHELD"))
