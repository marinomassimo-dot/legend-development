"""ADV-568: regenerate, from a rendered Pages build, the two residual lists of ADV-550/557 and a broader net.
usage: residual_scan.py <pages dir>
(1) cards with a unit-bearing concentration figure (ADV-548 pattern, plus spelled-out molar words and number-before-potency-term);
(2) sentences with a ratio word AND an in-vivo word AND an in-vitro word (candidate in-vitro to in-vivo fold ratios).
Every digit in the printed context is masked as '#', so the log carries no figure."""
import html
import importlib.util
import re
import sys
from pathlib import Path

# 2026-12-07 (HE): the unit patterns are the release gate's, which also reads a lower-case litre, a vehicle percentage, Italian forms and a
# number written as a word. The logs in this folder were produced with the earlier patterns (git history holds them).
_SPEC = importlib.util.spec_from_file_location("release_gate", Path(__file__).resolve().parents[6] / "scripts/public_release_gate.py")
GATE = importlib.util.module_from_spec(_SPEC)
sys.modules[_SPEC.name] = GATE
_SPEC.loader.exec_module(GATE)

UNIT = GATE.CONCENTRATION_FIGURE
WORDS = GATE.CONCENTRATION_WORD
POT = re.compile(r"\b(?:IC\s?50|IC₅₀|EC\s?50|EC₅₀|Ki|Kd)\b[^.]{0,40}\b\d[\d.,]*\b")
RAT = re.compile(r"×|\d\s?x\b|-fold|\bfold\b|\btimes\b|orders? of magnitude|\bmultiple\b", re.I)
VIV = re.compile(r"\b(?:plasma|serum|CSF|cerebrospinal|brain|blood|exposure|cohort|oral|peak|clinical|pediatric|adult|free fraction|unbound|Cmax)\b", re.I)
VIT = re.compile(r"\b(?:bath|nominal|slice|culture|cultured|cell|cells|in vitro|ex vivo|IC\s?50|IC₅₀|EC\s?50|EC₅₀|Ki|Kd|assay|recombinant|neurite|organoid|fibroblast)\b", re.I)


def mask(s):
    return re.sub(r"\d", "#", s)


def section(root):
    h = Path(root, "index.html").read_text(encoding="utf-8")
    s = h.index('<section id="compound-analyses"')
    return h[s:h.index("</section>", s)]


sec = section(sys.argv[1])
cards = {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', sec, re.S)}
fig, words, pot, ratio = {}, {}, {}, {}
for k, c in sorted(cards.items()):
    t = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", c)))
    for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", t):
        if UNIT.search(s):
            fig.setdefault(k, set()).add(mask(s)[:300])
        if WORDS.search(s):
            words.setdefault(k, set()).add(mask(s)[:300])
        if POT.search(s):
            pot.setdefault(k, set()).add(mask(s)[:300])
        if RAT.search(s) and VIV.search(s) and VIT.search(s):
            ratio.setdefault(k, set()).add(mask(s)[:300])
print("cards", len(cards))
for name, d in (("UNIT-BEARING FIGURE", fig), ("SPELLED-OUT OR p-NOTATION", words), ("POTENCY TERM + NUMBER", pot), ("RATIO WORD + IN-VIVO + IN-VITRO WORD", ratio)):
    print(f"\n## {name}: {len(d)} cards")
    for k, v in d.items():
        for s in sorted(v):
            print(f"{k} | {s}")
