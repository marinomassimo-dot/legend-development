"""ADV-538 step 1(a): which of the 242 rendered cards have their slug or displayed title in an ADV-4xx/ADV-5xx result file or folder.
Tiers (a first run counting every file found all 242 cards, because ADV-536 lists its own pool in four files):
  ignored  : ADV-536's self-referential lists (its LOG_* files, predictions file, result file) - they name its pool, they read no card;
  pool A   : no hit in any other file (the literal rule; the same notion as ADV-536's "44 never mentioned");
  tier B   : hit only in files that name >= CENSUS cards (ADV-520 mass disposition edit, ADV-486/520 lists): a list, not a reading of that card.
usage: exclusion_scan.py <advisor_pilot dir> <cards dir> <out json>   (cards dir = per-card .html from the Pages build)"""
import re, json, sys
from pathlib import Path
CENSUS = 25
SELF = ("ADV-536/LOG_", "ADV-536/predictions_before_reading", "ADV-536/ADV-536_result")
base, cards, out = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
EXT = (".md", ".txt", ".tsv", ".html", ".py", ".json")
files = [p for p in base.glob("ADV-[45][0-9][0-9]*") if p.is_file() and p.suffix in EXT]
files += [p for d in base.glob("ADV-[45][0-9][0-9]") if d.is_dir() and d.name != "ADV-538" for p in d.rglob("*") if p.is_file() and p.suffix in EXT]
files = [p for p in files if not p.name.startswith("ADV-538") and not any(str(p.relative_to(base)).startswith(s) for s in SELF)]
texts = {p: p.read_text(encoding="utf-8", errors="replace").lower() for p in files}
print("files scanned (after ignoring ADV-536 self lists)", len(texts))
terms = {}
for h in sorted(cards.glob("*.html")):
    slug = h.stem
    title = re.sub(r"<[^>]+>", "", re.search(r"<h4>(.*?)</h4>", h.read_text(), re.S).group(1)).lower()
    terms[slug] = (title, {slug.lower(), slug.lower().replace("_", " "), slug.lower().replace("_", "-"), title})
named = {p: [s for s, (_, tt) in terms.items() if any(x in t for x in tt)] for p, t in texts.items()}
census = {p for p, v in named.items() if len(v) >= CENSUS}
print("census/list files (name >= %d cards):" % CENSUS)
for p in sorted(census, key=lambda q: -len(named[q])):
    print("  ", len(named[p]), str(p.relative_to(base)))
res = []
for s, (title, _) in terms.items():
    allh = sorted(str(p.relative_to(base)) for p, v in named.items() if s in v)
    nonc = [h for h in allh if base / h not in census]
    tier = "A" if not allh else ("B" if not nonc else "excluded")
    res.append((s, title, tier, allh[:6]))
json.dump(res, open(out, "w"))
for t in "AB":
    print("tier", t, sum(1 for r in res if r[2] == t))
print("excluded", sum(1 for r in res if r[2] == "excluded"))
for r in res:
    if r[2] in "AB":
        print("TIER", r[2], r[0], "|", r[1], "|", ",".join(r[3][:3]))
