"""ADV-568: classify the unit-bearing figures in index.html OUTSIDE the Compound Analyses section by the words around them.
usage: outside_kinds.py <pages dir>   (counts only; every digit masked in the printed sample)"""
import html
import re
import sys
from pathlib import Path

UNIT = re.compile(r"\b\d[\d.,]*\s?(?:[–-]\s?\d[\d.,]*\s?)?(?:µ|μ|u|n|m|p)?(?:mol/L|M|mol/kg|g/kg|mg/kg|µg/mL|μg/mL|ug/mL|mg/mL|ng/mL|mg|µg|μg|g/L|mmol|nmol|pmol|fmol)\b")
h = Path(sys.argv[1], "index.html").read_text(encoding="utf-8")
s = h.index('<section id="compound-analyses"')
e = h.index("</section>", s) + len("</section>")
rest = h[:s] + " " + h[e:]
# visible text only (drop script/style blocks) and separately the embedded data blocks
vis = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", rest, flags=re.S)
vis = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", vis)))
scr = " ".join(re.findall(r"<script[^>]*>(.*?)</script>", rest, flags=re.S))
scr = html.unescape(re.sub(r"\s+", " ", scr))
KINDS = [
    ("potency/affinity term (IC50, EC50, Kd, Ki, half-maximal)", re.compile(r"IC\s?50|IC₅₀|EC\s?50|EC₅₀|\bKd\b|\bKi\b|half-maximal|affinity|potency", re.I)),
    ("assay medium or pipette ion (Mg, Ca, Cl, K, glucose, bath)", re.compile(r"magnesium|\bMg|chloride|\bCl|calcium|potassium|glucose|bath|pipette|medium|ACSF|aCSF", re.I)),
    ("measured level in a subject or sample (plasma, serum, CSF, brain, tissue)", re.compile(r"plasma|serum|CSF|cerebrospinal|brain tissue|homogenate|blood", re.I)),
    ("nominal concentration of a compound in a culture, slice or cell assay", re.compile(r"nominal|cultur|slice|cells?\b|neurons?\b|applied|treated", re.I)),
]
for label, text in (("visible text", vis), ("embedded script data", scr)):
    ms = list(UNIT.finditer(text))
    print(f"## {label}: {len(ms)} unit-bearing figures")
    counts = {k: 0 for k, _ in KINDS}
    counts["other"] = 0
    for m in ms:
        ctx = text[max(0, m.start() - 90): m.end() + 40]
        for k, rx in KINDS:
            if rx.search(ctx):
                counts[k] += 1
                break
        else:
            counts["other"] += 1
    for k, v in counts.items():
        print(f"  {v:4d}  {k}")
