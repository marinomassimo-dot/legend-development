#!/usr/bin/env python3
"""ADV-476 dose scan. Usage: dose_scan.py <pages_dir_or_root> [--tree] [--json OUT] [--reviewed FILE] [--mass-units]

Scans (a) every *.html/*.json/*.js file of a rendered Pages package and (b) with --tree the
card-feeding sources under continuous_compounds/ and the exploration data, for DOSING statements
(amount of a drug given to a subject) and separately inventories concentration-type potency figures.
Every printed context masks each digit as '#', so this script's output never carries an amount.
Hit = a dosing pattern. Concentration-type patterns are counted, not removed.
"""
import sys, re, json, html
from pathlib import Path
from collections import Counter

NUM = r"(?<![A-Za-z\d.])\d+(?:[.,]\d+)?(?:\s*(?:-|–|to|and)\s*\d+(?:[.,]\d+)?)?"
UNIT_MASS = r"(?:milligrams?|micrograms?|[mnuµμ]?g(?=\s*(?:/|per)\s*(?:kg|day|dose|d\b))|mg|µg|μg|ug|mcg|IU|units?)"
DOSE_PATTERNS = [
    ("per_body_weight", re.compile(rf"{NUM}\s*{UNIT_MASS}\s*(?:/|per|\s)\s*kg\b", re.I)),
    ("per_body_weight", re.compile(rf"\b{UNIT_MASS}\s*/\s*kg\b", re.I)),
    ("per_day_or_dose", re.compile(rf"{NUM}\s*{UNIT_MASS}\s*(?:/|per|a|each|every)\s*(?:day|d\b|dose|administration|injection|week|h\b|hour|twice|BID|QD)", re.I)),
    ("per_day_or_dose", re.compile(rf"{NUM}\s*{UNIT_MASS}\s*(?:once|twice|three times)\s*(?:daily|a day|per day|weekly)", re.I)),
    ("dose_of_amount", re.compile(rf"\bdos(?:e|ed|es|ing)\b[^.<>]{{0,60}}?{NUM}\s*{UNIT_MASS}\b", re.I)),
    ("amount_given", re.compile(rf"{NUM}\s*{UNIT_MASS}\b[^.<>]{{0,60}}?\b(?:given|administered|injected|dosed|i\.p\.|ip\b|intraperitoneal|oral(?:ly)?|p\.o\.|gavage|subcutaneous|intravenous|daily|bid|qd)\b", re.I)),
    ("amount_given", re.compile(rf"\b(?:given|administered|injected|dosed|gavage)\b[^.<>]{{0,60}}?{NUM}\s*{UNIT_MASS}\b", re.I)),
    ("amount_any", re.compile(r"(?<![A-Za-z\d.])\d+(?:[.,]\d+)?\s*(?:mg|µg|μg|mcg|ug|g|kg|mmol|µmol|μmol|umol|nmol(?!\s*/\s*L)|pmol|mL|ml|IU|ppm|milligrams?|micrograms?|grams?)\b(?!\s*/\s*(?:L|mL|ml|dL)\b)")),
    ("amount_any", re.compile(r"(?<![A-Za-z\d.])\d+(?:[.,]\d+)?\s*(?:%|percent)\s*(?:w/w|w/v|in the diet|of diet)", re.I)),
    ("schedule", re.compile(r"\b(?:twice daily|once daily|three times (?:daily|a day)|b\.?i\.?d\.?|q\.?d\.?|every \d+ (?:h|hours|days))\b[^.<>]{0,40}\d", re.I)),
]
CONC_PATTERNS = {
    "micromolar_word": re.compile(r"micromolar", re.I),
    "uM": re.compile(r"(?:µM|μM|\buM\b)"),
    "nanomolar_word": re.compile(r"nanomolar", re.I),
    "nM": re.compile(r"\bnM\b"),
    "mM": re.compile(r"\bmM\b"),
    "IC50": re.compile(r"\bIC\s?50\b|\bIC₅₀"),
    "EC50": re.compile(r"\bEC\s?50\b|\bEC₅₀"),
    "Ki": re.compile(r"\bK[ie]\b\s*(?:=|of|:)?\s*\d"),
    "Kd": re.compile(r"\bKd\b"),
}
EXPOSURE_WORDS = re.compile(r"plasma|brain|CSF|cerebrospinal|free fraction|unbound|Cmax|AUC|exposure|tissue level|serum", re.I)


def mask(s):
    return re.sub(r"\d", "#", s)


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", " ", s))


def find_hits(text):
    out = []
    for kind, rx in DOSE_PATTERNS:
        for m in rx.finditer(text):
            a, b = max(0, m.start() - 90), min(len(text), m.end() + 60)
            out.append((m.start(), m.end(), kind, mask(text[a:b]).replace("\n", " ")))
    # collapse overlapping hits
    out.sort()
    merged = []
    for h in out:
        if merged and h[0] < merged[-1][1]:
            continue
        merged.append(h)
    return merged


# ---------------------------------------------------------------------------------------------
# ADV-557: mass-per-volume and mass-per-mass units. A SEPARATE function; find_hits() above is unchanged
# and does not see these units (its amount_any pattern even excludes a unit followed by /L or /mL).
# A hit is a unit, with or without a number: on a card it can be a measured tissue or fluid level, an
# in-vitro bath or feed concentration, or a dose written in disguise; the classification is done by
# ADV-557/mass_unit_scan.py and by hand, not here.
_MASS = r"(?:ng|[uµμ]g|mcg|pg|mg|kg|g|fg|nanograms?|micrograms?|milligrams?|picograms?|grams?)"
_VOL = r"(?:[mnuµμ]?L|dL|ml|millilit(?:er|re)s?|lit(?:er|re)s?|microlit(?:er|re)s?|decilit(?:er|re))"
_SEP = r"\s*(?:/|per)\s*"
MASS_UNIT_PATTERNS = [
    ("mass_per_volume", re.compile(rf"(?<![A-Za-z]){_MASS}{_SEP}(?:\d+\s*)?{_VOL}(?![A-Za-z])", re.I)),
    ("mass_per_mass", re.compile(rf"(?<![A-Za-z]){_MASS}{_SEP}(?:\d+\s*)?(?:g|mg|kg|grams?|milligrams?|kilograms?|gram of (?:tissue|brain|wet|dry|body)|tissue)(?![A-Za-z])", re.I)),
    ("per_gram_of_x", re.compile(r"\bper (?:gram|g|mg|milligram|kilogram|kg) (?:of )?(?:tissue|brain|wet|dry|body|protein|lysate|feed|diet|chow|food)\b", re.I)),
    ("per_mass_unit_word", re.compile(r"\b(?:nanograms?|micrograms?|milligrams?|picograms?)\s+per\s+(?:milliliter|millilitre|liter|litre|gram|kilogram|deciliter|decilitre)\b", re.I)),
    ("mass_percent_of_diet", re.compile(r"\d+(?:[.,]\d+)?\s*(?:%|percent)\s*(?:w/w|w/v|v/v|of (?:the )?diet|in (?:the )?(?:diet|chow|feed|drinking water))", re.I)),
    ("ppm_ppb", re.compile(r"\b\d+(?:[.,]\d+)?\s*(?:ppm|ppb)\b", re.I)),
    ("mg_percent", re.compile(r"\bmg\s*%|\bmg/dL\b|[uµμ]g/dL\b|\bg/L\b|\bg/dL\b", re.I)),
]


def find_mass_unit_hits(text):
    """Same return shape as find_hits (start, end, kind, masked context), for the ADV-557 unit patterns only."""
    out = []
    for kind, rx in MASS_UNIT_PATTERNS:
        for m in rx.finditer(text):
            a, b = max(0, m.start() - 90), min(len(text), m.end() + 60)
            out.append((m.start(), m.end(), kind, mask(text[a:b]).replace("\n", " ")))
    out.sort()
    merged = []
    for h in out:
        if merged and h[0] < merged[-1][1]:
            continue
        merged.append(h)
    return merged
# ---------------------------------------------------------------------------------------------


# ---------------------------------------------------------------------------------------------
# ADV-557: mass-per-volume and mass-per-mass units. A SEPARATE function; find_hits() above is unchanged
# and does not see these units (its amount_any pattern even excludes a unit followed by /L or /mL).
# A hit is a unit, with or without a number: on a card it can be a measured tissue or fluid level, an
# in-vitro bath or feed concentration, or a dose written in disguise; the classification is done by
# ADV-557/mass_unit_scan.py and by hand, not here.
_MASS = r"(?:ng|[uµμ]g|mcg|pg|mg|kg|g|fg|nanograms?|micrograms?|milligrams?|picograms?|grams?)"
_VOL = r"(?:[mnuµμ]?L|dL|ml|millilit(?:er|re)s?|lit(?:er|re)s?|microlit(?:er|re)s?|decilit(?:er|re))"
_SEP = r"\s*(?:/|per)\s*"
MASS_UNIT_PATTERNS = [
    ("mass_per_volume", re.compile(rf"(?<![A-Za-z]){_MASS}{_SEP}(?:\d+\s*)?{_VOL}(?![A-Za-z])", re.I)),
    ("mass_per_mass", re.compile(rf"(?<![A-Za-z]){_MASS}{_SEP}(?:\d+\s*)?(?:g|mg|kg|grams?|milligrams?|kilograms?|gram of (?:tissue|brain|wet|dry|body)|tissue)(?![A-Za-z])", re.I)),
    ("per_gram_of_x", re.compile(r"\bper (?:gram|g|mg|milligram|kilogram|kg) (?:of )?(?:tissue|brain|wet|dry|body|protein|lysate|feed|diet|chow|food)\b", re.I)),
    ("per_mass_unit_word", re.compile(r"\b(?:nanograms?|micrograms?|milligrams?|picograms?)\s+per\s+(?:milliliter|millilitre|liter|litre|gram|kilogram|deciliter|decilitre)\b", re.I)),
    ("mass_percent_of_diet", re.compile(r"\d+(?:[.,]\d+)?\s*(?:%|percent)\s*(?:w/w|w/v|v/v|of (?:the )?diet|in (?:the )?(?:diet|chow|feed|drinking water))", re.I)),
    ("ppm_ppb", re.compile(r"\b\d+(?:[.,]\d+)?\s*(?:ppm|ppb)\b", re.I)),
    ("mg_percent", re.compile(r"\bmg\s*%|\bmg/dL\b|[uµμ]g/dL\b|\bg/L\b|\bg/dL\b", re.I)),
]


def find_mass_unit_hits(text):
    """Same return shape as find_hits (start, end, kind, masked context), for the ADV-557 unit patterns only."""
    out = []
    for kind, rx in MASS_UNIT_PATTERNS:
        for m in rx.finditer(text):
            a, b = max(0, m.start() - 90), min(len(text), m.end() + 60)
            out.append((m.start(), m.end(), kind, mask(text[a:b]).replace("\n", " ")))
    out.sort()
    merged = []
    for h in out:
        if merged and h[0] < merged[-1][1]:
            continue
        merged.append(h)
    return merged
# ---------------------------------------------------------------------------------------------


def card_spans(raw):
    return [(m.group(1), m.start(), m.end()) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', raw, re.S)]


def scan_html(path):
    raw = Path(path).read_text(encoding="utf-8", errors="replace")
    spans = card_spans(raw)
    res = {"file": str(path), "cards": len(spans), "hits": [], "conc": Counter(), "conc_by_card": {}, "exposure_conc": []}
    # card-level
    covered = []
    for cid, a, b in spans:
        covered.append((a, b))
        txt = strip_tags(raw[a:b])
        for s, e, kind, ctx in find_hits(txt):
            res["hits"].append({"where": f"card:{cid}", "kind": kind, "context": ctx})
        cc = Counter()
        for name, rx in CONC_PATTERNS.items():
            n = len(rx.findall(txt))
            if n:
                cc[name] = n
        if cc:
            res["conc_by_card"][cid] = dict(cc)
    # outside cards
    out_parts, last = [], 0
    for a, b in covered:
        out_parts.append(raw[last:a]); last = b
    out_parts.append(raw[last:])
    outside = "".join(out_parts)
    # embedded JSON/script data: scan raw text as is (entities decoded)
    outtxt = html.unescape(outside)
    for s, e, kind, ctx in find_hits(outtxt):
        # try to find the nearest preceding id-like key
        pre = outtxt[max(0, s - 400):s]
        ids = re.findall(r'"(?:id|slug|compound|name|key|card)"\s*:\s*"([^"]{1,60})"', pre)
        res["hits"].append({"where": "outside_cards", "near": ids[-1] if ids else "", "kind": kind, "context": ctx})
    for name, rx in CONC_PATTERNS.items():
        res["conc"][name] += len(rx.findall(txt_all(raw)))
    return res


def txt_all(raw):
    return html.unescape(raw)


def main():
    import subprocess
    root = Path(sys.argv[1])
    reviewed = []
    if "--reviewed" in sys.argv:
        reviewed = [l.strip() for l in Path(sys.argv[sys.argv.index("--reviewed") + 1]).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    files = sorted([p for p in root.rglob("*") if p.is_file() and p.suffix in (".html", ".json", ".js", ".md", ".pdf", ".jsonl", ".txt")])
    report = []
    for p in files:
        if p.suffix == ".html":
            report.append(scan_html(p))
            continue
        if p.suffix == ".pdf":
            raw = subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True).stdout
        else:
            raw = p.read_text(encoding="utf-8", errors="replace")
        raw = re.sub(r"\s+", " ", html.unescape(raw))
        hits = [{"where": "file", "kind": k, "context": c} for s, e, k, c in find_hits(raw)]
        report.append({"file": str(p), "cards": 0, "hits": hits, "conc": Counter(), "conc_by_card": {}})
    total = rev = 0
    for r in report:
        rel = str(Path(r["file"]).relative_to(root))
        keep, ok = [], []
        for h in r["hits"]:
            (ok if any(x in h["context"] for x in reviewed) else keep).append(h)
        total += len(keep); rev += len(ok)
        if r["hits"]:
            print(f"{rel}: cards={r['cards']} unreviewed_hits={len(keep)} reviewed_nondosing={len(ok)}")
        for h in keep:
            print(f"   [{h['where']}{(' near ' + h['near']) if h.get('near') else ''}] {h['kind']}: ...{h['context']}...")
    print("TOTAL unreviewed dosing hits:", total, "| reviewed non-dosing hits:", rev, "| files scanned:", len(report))
    if "--mass-units" in sys.argv:  # ADV-557: separate pass, separate totals; the dosing totals above are unchanged
        mu_keep = mu_ok = 0
        for p in files:
            if p.suffix == ".pdf":
                raw = subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True).stdout
            else:
                raw = p.read_text(encoding="utf-8", errors="replace")
                if p.suffix == ".html":
                    raw = strip_tags(re.sub(r"<style.*?</style>", " ", raw, flags=re.S))  # scripts stay: embedded card data lives there
            raw = re.sub(r"\s+", " ", html.unescape(raw))
            for s_, e_, kind, ctx in find_mass_unit_hits(raw):
                if any(x in ctx for x in reviewed):
                    mu_ok += 1
                    continue
                mu_keep += 1
                print(f"   [mass-unit {p.relative_to(root)}] {kind}: ...{ctx}...")
        print("TOTAL unreviewed mass-unit hits:", mu_keep, "| reviewed:", mu_ok)


if __name__ == "__main__":
    main()
