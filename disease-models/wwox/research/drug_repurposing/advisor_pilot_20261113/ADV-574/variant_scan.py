"""ADV-574: widened search for amount, concentration, regimen and exposure figures in a Pages build or in source files.

Adds to the ADV-568 scan: spelled-out and unit-variant forms (per kilogram, per millilitre, micromoles, nanograms, exponent
notation, Italian forms), percent-of-dose and diet forms, regimen words, and exposure or potency terms followed by a number.
It also decodes JSON \\uXXXX escapes (the ADV-568 scan reads embedded JSON escaped) and keeps text that a tag stripper would
swallow after a literal '<'.

usage: variant_scan.py <file or dir> [...]  [--show N] [--kinds A,B] [--skip-dir name] [--ratios]
Every digit and number word in a printed context is masked as '#', so a log carries no figure. Exit code 0: this lists, it does not gate.
Not covered: a figure with neither a unit nor an exposure or potency term beside it (ADV-574 found one such bare dose by reading)."""
import argparse
import collections
import html
import re
import subprocess
from pathlib import Path

NUM = r"(?:\d+(?:[.,]\d+)*)"
WNUM = r"(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand)"
RNG = r"(?:\s?(?:[–—\-]|to|and|or|±|×)\s?\d+(?:[.,]\d+)*)?"
SEP = r"(?:\s|-)?"
PFX = r"(?:µ|μ|mc|u|n|m|p|f|k)?"
PER = r"(?:\s?(?:/|·|\s)\s?(?:kg|g|mL|ml|L|l|dL|dl|µL|μL|uL)(?:\s?(?:⁻¹|[−\-]1))?|\s+per\s+\w+)"
LONGPFX = r"(?:micro|nano|milli|pico|femto|kilo|centi)"
LONGUNIT = r"(?:grams?|grammes?|grammi|grammo|moles?|moli|molar|molare|molarity)"

PATTERNS = {
    "symbol": re.compile(rf"(?<![\w.]){NUM}{RNG}{SEP}(?:{PFX}(?:mol|M)|(?:µ|μ|mc|u|n|m|p)g|g(?={PER}))(?:{PER})?(?![\w])"),
    "per_unit": re.compile(rf"(?<![\w.]){NUM}{RNG}{SEP}(?:{PFX}(?:g|mol|IU|U)|{LONGPFX}?{LONGUNIT})\s?(?:/|·|\s|\s+per\s+|\s+al\s+|\s+per\s+ogni\s+)\s?(?:kg|kilo\w*|chilo\w*|millilit\w+|decilit\w+|lit(?:re|er|ro)s?|mL|ml|dL|gram\w*|day|die|giorno)\b"),
    "spelled": re.compile(rf"\b(?:{NUM}{RNG}|{WNUM}){SEP}{LONGPFX}?{LONGUNIT}\b", re.I),
    "percent_dose": re.compile(rf"{NUM}\s?(?:%|per\s?cent|percent)\s?(?:\(?[wv]/[wv]\)?\s?)?(?:of\s+(?:the\s+|an?\s+)?(?:\w+\s+){{0,2}}dose|ID\b|(?:in|of)\s+(?:the\s+)?(?:diet|chow|food|feed|drinking water)|diet\b|[wv]/[wv])|%\s?ID\s?/|\binjected dose\b[^.]{{0,40}}{NUM}|{NUM}\s?ppm\b", re.I),
    "regimen": re.compile(rf"\b(?:once|twice|thrice|{NUM}\s?times|{WNUM}\s?times)\s+(?:a\s+|per\s+|each\s+|al\s+)?(?:day|daily|week|weekly|giorno)\b|\b(?:b\.?i\.?d|t\.?i\.?d|q\.?i\.?d)\.|\bevery\s+{NUM}\s?(?:h|hours?|days?)\b|{NUM}\s?mg\s?/\s?die\b|\b(?:dosed|dosing|treated|given|administered)\b[^.]{{0,40}}\bfor\s+{NUM}\s?(?:days?|weeks?|months?)\b", re.I),
    "other_form": re.compile(rf"(?<![\w.]){NUM}{RNG}{SEP}(?:mpk\b|(?:ng|µg|μg|mg)\s?[·.]?\s?h\s?(?:/|·)\s?m?[Ll]\b)|10\s?(?:\^\s?)?[⁻−\-]\s?[0-9⁰-⁹]+\s?(?:mol|M)\b|\((?:µ|μ|u|n|m|p)(?:M|g|mol)(?:\s?/\s?\w+)?\)"),
    "mass_amount": re.compile(rf"(?<![\w.]){NUM}{RNG}{SEP}(?:g|mg|µg|μg|mcg|ug|IU)(?![\w/])"),
    "exposure_term": re.compile(rf"\b(?:Cmax|C\s?max|AUC(?:0?[–-]\w+)?|Ctrough|trough|steady[- ]state|IC\s?50|IC₅₀|EC\s?50|EC₅₀|ED\s?50|LD\s?50|CC\s?50|GI\s?50|Ki|Kd|Km)\b\s*(?:of|=|:|≈|~|about|around|was|is|<|>|≤|≥)\s*{NUM}"),
}
RATIO = re.compile(r"×|\d\s?x\b|-fold|\bfold\b|\btimes\b|orders? of magnitude|\bmultiple\b", re.I)
VIVO = re.compile(r"\b(?:plasma|serum|CSF|cerebrospinal|brain|blood|exposure|oral|peak|clinical|pediatric|adult|free fraction|unbound|Cmax)\b", re.I)
VITRO = re.compile(r"\b(?:bath|nominal|slice|culture|cultured|in vitro|ex vivo|IC\s?50|IC₅₀|EC\s?50|EC₅₀|Ki|Kd|recombinant|assay)\b", re.I)


def ratio_sentences(text):
    """Candidate in-vitro to in-vivo fold ratios: a sentence with a ratio word, an in-vivo word and an in-vitro word."""
    for s in re.split(r"(?<=[.!?;])\s+|\"\s?,\s?\"", text):
        if len(s) < 700 and RATIO.search(s) and VIVO.search(s) and VITRO.search(s):
            yield s


def mask(s):
    """Hide digits and number words, so a printed context carries no figure."""
    return re.sub(rf"\b{WNUM}\b", "#", re.sub(r"\d", "#", s), flags=re.I)


# 'g' alone is also a centrifugal force and 'M' a mega prefix: they are listed and judged, not filtered.
TEXT_SUFFIX = {".html", ".md", ".json", ".jsonl", ".txt", ".tsv", ".csv", ".js", ".css", ".yaml", ".yml", ".svg", ".xml", ".py"}


def read(path):
    if path.suffix == ".pdf":
        return subprocess.run(["pdftotext", "-q", str(path), "-"], capture_output=True, text=True).stdout
    if path.suffix not in TEXT_SUFFIX:
        return None
    return path.read_text(encoding="utf-8", errors="replace")


def normalise(text, suffix):
    text = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), text)
    text = text.replace("\\n", " ").replace("\\t", " ")
    if suffix in (".html", ".json", ".js", ".jsonl", ".svg", ".xml"):
        # strip only real tags: a literal '<' before a space or digit is a comparison, not markup
        text = re.sub(r"</?[A-Za-z][^<>]{0,2000}>", " ", text)
        text = html.unescape(text)
    return re.sub(r"[\s   ]+", " ", text)


def scan(text):
    """Return [(start, end, kind)] with overlapping matches merged under the first kind listed in PATTERNS."""
    found = []
    for kind, rx in PATTERNS.items():
        for m in rx.finditer(text):
            if not any(m.start() < e and s < m.end() for s, e, _ in found):
                found.append((m.start(), m.end(), kind))
    return sorted(found)


def files_of(paths, skip):
    for p in map(Path, paths):
        if p.is_file():
            yield p, p.name
        else:
            for f in sorted(p.rglob("*")):
                if f.is_file() and not (set(f.relative_to(p).parts[:-1]) & skip):
                    yield f, str(f.relative_to(p))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--show", type=int, default=0, help="masked contexts per file (0: counts only)")
    ap.add_argument("--kinds", default="", help="comma list of kinds to report")
    ap.add_argument("--skip-dir", action="append", default=[])
    ap.add_argument("--ratios", action="store_true", help="list candidate in-vitro to in-vivo ratio sentences instead")
    a = ap.parse_args()
    if a.ratios:
        seen = {}
        for f, rel in files_of(a.paths, set(a.skip_dir)):
            raw = read(f)
            if raw is not None:
                for s in ratio_sentences(normalise(raw, f.suffix)):
                    seen.setdefault(s.strip(), rel)
        for s, rel in seen.items():
            print(rel, "|", mask(s))
        print("TOTAL distinct ratio candidates", len(seen))
        return
    want = set(filter(None, a.kinds.split(",")))
    total, by_kind, nfiles, distinct = 0, collections.Counter(), 0, set()
    for f, rel in files_of(a.paths, set(a.skip_dir)):
        raw = read(f)
        if raw is None:
            continue
        nfiles += 1
        text = normalise(raw, f.suffix)
        hits = [h for h in scan(text) if not want or h[2] in want]
        if not hits:
            continue
        total += len(hits)
        by_kind.update(h[2] for h in hits)
        distinct.update((k, text[max(0, s - 50): e + 30]) for s, e, k in hits)
        print(f"{rel}: {len(hits)} " + " ".join(f"{k}={v}" for k, v in sorted(collections.Counter(h[2] for h in hits).items())))
        for s, e, kind in hits[: a.show]:
            ctx = text[max(0, s - 90): s] + "[[" + text[s:e] + "]]" + text[e: e + 60]
            print("    ", kind, "|", mask(ctx))
    print(f"TOTAL {total} in {nfiles} text files; distinct windows {len(distinct)}; " + " ".join(f"{k}={v}" for k, v in sorted(by_kind.items())))


if __name__ == "__main__":
    main()
