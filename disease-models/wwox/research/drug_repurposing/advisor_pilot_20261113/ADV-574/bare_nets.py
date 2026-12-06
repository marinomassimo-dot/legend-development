"""ADV-574: nets for figures that carry no unit, for hand reading (high false-positive rate by design; digits and number words
masked). usage: bare_nets.py <package pages dir, without atlante>   Nets: a dose or level word near a bare number; a potency or
exposure term near a bare number; counts of administrations and treatment durations."""
import re
import sys

import variant_scan as v

BARE = r"(?<![A-Za-z\-/.#:_])\d+(?:\.\d+)?(?![\d\-/]|\.\d|\s?(?:%|percent|-fold|fold|times|years?|months?|weeks?|days?|hours?|h\b|min\b|animals|mice|rats|patients|children|adults|subjects))"
N = r"(?:\d+(?:\.\d+)?|one|two|three|four|five|six|seven|eight|nine|ten|twelve|fourteen|twenty)"
DOSE = r"\b(?:dose[ds]?|dosing|dosage|posology|loading|maintenance|titrat\w+|concentrations?|plasma level|serum level|trough|peak|mg|per kg|per day|daily)\b"
POTENCY = r"(?:\bIC\s?50|IC₅₀|\bEC\s?50|EC₅₀|\bKi\b|\bKd\b|\bKm\b|\bCmax\b|\bAUC\b|\bpotency\b|\boccupancy\b)"


def near(word):
    return re.compile(rf"{word}[^.;]{{0,60}}?{BARE}|{BARE}[^.;]{{0,25}}?{word}", re.I)


NETS = {
    "dose_word": near(DOSE),
    "potency_word": near(POTENCY),
    "regimen_count": re.compile(rf"\b{N}[- ](?:consecutive |daily |once[- ]daily |twice[- ]daily )?(?:administrations?|injections?|gavages?|infusions?|oral doses?|doses)\b|\b(?:twice|once|three times)[- ](?:daily|a day|per day|weekly)\b|\b{N}[- ](?:day|week|month)s?\s+(?:\w+\s+){{0,2}}(?:infusion|treatment|dosing|administration|course|exposure|supplementation|diet|gavage)\b|\b(?:treatment|treated|dosed|dosing|given|administered|supplementation|infusion|infused|injected|fed|gavaged)\b[^.;]{{0,50}}\b(?:for|over|during)\s+{N}\s+(?:days?|weeks?|months?|years?)\b", re.I),
}
for name, rx in NETS.items():
    seen = set()
    print("##", name)
    for f, rel in v.files_of([sys.argv[1]], {"atlante"}):
        raw = v.read(f)
        if raw is None:
            continue
        t = v.normalise(raw, f.suffix)
        for m in rx.finditer(t):
            key = t[max(0, m.start() - 20): m.end()]
            if key not in seen:
                seen.add(key)
                print(rel, "|", v.mask(t[max(0, m.start() - 60): m.start()] + "[[" + m.group() + "]]" + t[m.end(): m.end() + 40]))
    print("TOTAL", name, len(seen))
