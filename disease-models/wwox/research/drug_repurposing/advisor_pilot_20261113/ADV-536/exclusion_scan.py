import re, json, sys
from pathlib import Path
base = Path("/home/desktop/legend-development/.claude/worktrees/sci-adv536/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113")
cards = Path("/home/desktop/.claude/jobs/1f6979bb/tmp/cards")
files = [p for p in base.glob("ADV-[45][0-9][0-9]*") if p.is_file() and p.suffix in (".md", ".txt", ".tsv", ".html", ".py")]
files += [p for d in base.glob("ADV-[45][0-9][0-9]") if d.is_dir() for p in d.rglob("*") if p.is_file() and p.suffix in (".md", ".txt", ".tsv", ".html", ".py", ".json")]
texts = {p: p.read_text(encoding="utf-8", errors="replace").lower() for p in files}
print("files scanned", len(texts))
strong_pat = re.compile(r"(blind|rendered|predictions_before|changes\.tsv|part_a|part1)", re.I)
res = []
for h in sorted(cards.glob("*.html")):
    slug = h.stem
    title = re.search(r"<h4>(.*?)</h4>", h.read_text(), re.S).group(1)
    terms = {slug.lower(), slug.lower().replace("_", " "), slug.lower().replace("_", "-"), re.sub(r"<[^>]+>", "", title).lower()}
    allf = [p for p, t in texts.items() if any(x in t for x in terms)]
    strong = [p for p in allf if strong_pat.search(str(p.relative_to(base)))]
    res.append((slug, title, len(allf), len(strong)))
json.dump(res, open("/home/desktop/.claude/jobs/1f6979bb/tmp/s/exclude.json", "w"))
zero_strong = [r for r in res if r[3] == 0]
print("cards 242:", len(res), "no strong-file hit:", len(zero_strong), "no hit at all:", len([r for r in res if r[2] == 0]))
for r in res:
    if r[3] == 0:
        print(r)
