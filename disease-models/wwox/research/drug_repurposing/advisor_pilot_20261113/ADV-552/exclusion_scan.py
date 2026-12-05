"""ADV-552 (adapted from ADV-544; own folder ADV-552 excluded from the scan, ADV-544/545/546 now included) step 1(a) [ADV-544 change: every LOG_* file and every .py file is ignored: mechanical lists/scripts, no card reading]; which of the 242 rendered cards have their slug or displayed title in any ADV-4xx/ADV-5xx result file or folder.
Adapted from ADV-538/exclusion_scan.py. Tiers:
  pool A  : no hit in any scanned file (the literal rule);
  tier B  : hit only in files that name >= CENSUS cards (mass disposition lists: a list, not a reading of that card);
  excluded: hit in at least one file that names fewer than CENSUS cards.
Ignored as self-referential pool lists (they enumerate a pool, no card was read from them): ADV-536 LOG_/predictions/result/cards_as_rendered/notes/scripts,
ADV-538 LOG_*, cards_as_rendered, predictions, cold_read_notes, scripts, WRITE_REFUSAL_RECORD (these list the 34-card pool of ADV-538).
usage: exclusion_scan.py <advisor_pilot dir> <cards dir> <out json>"""
import re, json, sys
from pathlib import Path
CENSUS = 25
SELF = ("ADV-548/exclude.json", "ADV-536/LOG_", "ADV-536/predictions_before_reading", "ADV-536/ADV-536_result", "ADV-536/cards_as_rendered", "ADV-536/cold_read_notes",
        "ADV-536/exclusion_scan", "ADV-536/extract_cards", "ADV-536/pool_table",
        "ADV-538/LOG_", "ADV-538/cards_as_rendered", "ADV-538/predictions_before_reading", "ADV-538/cold_read_notes",
        "ADV-538/exclusion_scan", "ADV-538/rank_pool", "ADV-538/length_stats", "ADV-538/WRITE_REFUSAL",
        "ADV-539/LOG_",
        "ADV-541/LOG_", "ADV-544/exclude.json", "ADV-544/ADV-544_result_none", "ADV-541/exclude.json", "ADV-541/exclusion_scan", "ADV-541/rank_pool", "ADV-541/kwic", "ADV-541/render_text")  # ADV-541 pool lists/scripts: enumerate the pool, no card read from them  # ADV-539 LOGs: mechanical old/new comparison of the 64 cards the generator gave a Decision box; no card was read from them (strict run kept in LOG_exclusion_scan_strict.txt)
base, cards, out = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
EXT = (".md", ".txt", ".tsv", ".html", ".py", ".json")
files = [p for p in base.glob("ADV-[45][0-9][0-9]*") if p.is_file() and p.suffix in EXT]
files += [p for d in base.glob("ADV-[45][0-9][0-9]") if d.is_dir() and d.name != "ADV-552" for p in d.rglob("*") if p.is_file() and p.suffix in EXT]
files = [p for p in files if not p.name.startswith("LOG_") and not p.name.endswith(".py") and not p.name.startswith("ADV-552") and not any(str(p.relative_to(base)).startswith(s) for s in SELF)]
texts = {p: p.read_text(encoding="utf-8", errors="replace").lower() for p in files}
print("files scanned (after ignoring self lists)", len(texts))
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
