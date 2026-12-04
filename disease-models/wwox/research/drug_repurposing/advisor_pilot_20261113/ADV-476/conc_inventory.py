#!/usr/bin/env python3
"""ADV-476 inventory of concentration-type figures in the rendered package index.html.
Usage: conc_inventory.py <pages_dir> [--sample N] [--seed S]
Unit of count = a distinct sentence holding at least one concentration-type token (a repeated sentence in the
card HTML and in the embedded data is counted once per place: 'card' or 'embedded'). Digits are masked as '#'
in every printed context. Classification is a keyword heuristic (stated limits in the result file), checked by a
hand sample.
Kinds, tested in this order:
  exposure_level      - the sentence names a body-compartment or exposure measure (plasma, serum, brain, CSF,
                        cerebrospinal, tissue, free/unbound fraction or level, Cmax, AUC, exposure, bath-free level)
  potency_metric      - IC50, EC50, Ki, Kd, potency, affinity, 'half-maximal' (source-reported in-vitro measure)
  test_concentration  - a concentration used in a cited experiment or the repository's own design (nominal, bath,
                        applied, incubated, culture, cells, slices, 'at ## uM')
  other_conc          - any other sentence with a concentration-type token
"""
import sys, re, html, random
from collections import Counter, defaultdict
from pathlib import Path

TOK = re.compile(r"(?<![A-Za-z])(?:µM|μM|uM|nM|mM|pM)\b|(?i:micromolar|nanomolar|millimolar|picomolar)|\bIC50\b|\bIC 50\b|\bEC50\b|\bEC 50\b|\bKi\b(?=\s*(?:=|of|:|\d))|\bKd\b(?=\s*(?:=|of|:|\d|\(|above|below|about|and|or))|(?:ng|µg|μg|ug|pg)\s*/\s*(?:mL|ml|g)\b|(?i:(?:ng|µg|μg|ug)\s+per\s+(?:mL|ml|millilitre|milliliter))|(?:nmol|µmol|mmol)\s*/\s*L|µmol\s*/\s*kg|(?i:micromoles per kilogram)")
EXPOSURE = re.compile(r"plasma|serum|brain|CSF|cerebrospinal|tissue|unbound|free (?:fraction|level|exposure|concentration|drug|brain)|\bCmax\b|\bAUC\b|exposure|blood|spinal cord|\bPET\b", re.I)
POTENCY = re.compile(r"\bIC\s?50\b|\bEC\s?50\b|\bKi\b|\bKd\b|potency|affinity|half-maximal|\bpIC\b", re.I)
TESTC = re.compile(r"nominal|bath|applied|incubat|cultur|cells?\b|slices?|medium|media|dish|neurons?\b|organoid|in vitro|at (?:\d|#)", re.I)


def classify(s):
    if EXPOSURE.search(s):
        return "exposure_level"
    if POTENCY.search(s):
        return "potency_metric"
    if TESTC.search(s):
        return "test_concentration"
    return "other_conc"


def sentences(txt):
    return [x.strip() for x in re.split(r"(?<=[.;!?])\s+(?=[A-Z\[(])|\\n", txt) if x.strip()]


def main():
    root = Path(sys.argv[1])
    raw = (root / "index.html").read_text(encoding="utf-8")
    cards = [(m.group(1), m.start(), m.end()) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', raw, re.S)]
    inside, last, outside_parts = [], 0, []
    for cid, a, b in cards:
        inside.append((cid, html.unescape(re.sub(r"<[^>]+>", " ", raw[a:b]))))
        outside_parts.append(raw[last:a]); last = b
    outside_parts.append(raw[last:])
    outside = html.unescape("".join(outside_parts))
    items = []  # (place, card, sentence)
    for cid, t in inside:
        for s in sentences(re.sub(r"\s+", " ", t)):
            if TOK.search(s):
                items.append(("card", cid, s))
    seen = set()
    import json
    for lit in re.findall(r'"((?:[^"\\]|\\.)*)"', outside):
        if len(lit) < 25 or not TOK.search(lit):
            continue
        try:
            lit = json.loads('"' + lit + '"')
        except Exception:
            pass
        for s in sentences(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", lit))):
            if TOK.search(s) and s not in seen:
                seen.add(s); items.append(("embedded", "", s))
    kinds = Counter(); by_place = defaultdict(Counter); by_card = defaultdict(Counter)
    for place, cid, s in items:
        k = classify(s); kinds[k] += 1; by_place[place][k] += 1
        if cid: by_card[cid][k] += 1
    tokens = Counter(m.group(0).lower().replace("μ", "µ") for _, _, s in items for m in TOK.finditer(s))
    print("sentences with a concentration-type token:", len(items))
    print("by kind:", dict(kinds))
    for p, c in by_place.items():
        print(" ", p, sum(c.values()), dict(c))
    print("cards with at least one such sentence:", len(by_card), "of", len(cards))
    print("top cards by sentence count:", sorted(((sum(c.values()), cid) for cid, c in by_card.items()), reverse=True)[:10])
    print("token counts (distinct sentences):", dict(tokens.most_common(14)))
    # raw token counts, as ADV-474 counted them (whole page text, all occurrences)
    page = html.unescape(raw)
    print("raw page occurrences, ADV-474 style: micromolar", len(re.findall("micromolar", page)), "| µM", len(re.findall("µM", page)), "| nanomolar", len(re.findall("nanomolar", page)))
    if "--sample" in sys.argv:
        n = int(sys.argv[sys.argv.index("--sample") + 1]); random.seed(int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else 1)
        for k in kinds:
            pool = [it for it in items if classify(it[2]) == k]
            print(f"--- sample {k} ({len(pool)})")
            for place, cid, s in random.sample(pool, min(n, len(pool))):
                m = TOK.search(s); a = max(0, m.start() - 110)
                print(f"  [{place}:{cid}] ...{re.sub(chr(92)+'d', '#', s[a:m.end()+70])}...")


if __name__ == "__main__":
    main()
