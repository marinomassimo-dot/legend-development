import re, json
from pathlib import Path
cards = Path("/home/desktop/.claude/jobs/1f6979bb/tmp/cards")
res = json.load(open("/home/desktop/.claude/jobs/1f6979bb/tmp/s/exclude.json"))
pool = [r for r in res if r[2] == 0]
rows = []
for slug, title, nall, nstrong in pool:
    h = (cards / (slug + ".html")).read_text()
    tag = re.search(r'class="ca-tag">(.*?)</span>', h).group(1)
    dts = re.findall(r"<dt>(.*?)</dt>", h)
    first = re.search(r"<dl class=\"ca-facts\">(.*?)</dl>", h, re.S).group(1)
    ftxt = re.sub(r"<[^>]+>", " ", first)
    txt = (cards / (slug + ".txt")).read_text()
    nums = re.findall(r"\d+(?:\.\d+)?\s?(?:%|-fold|x|mM|µM|uM|nM|mV|ms|Hz|h|days?|mice|rats?|patients?|cells?|n\s?=)", txt)
    rows.append((slug, tag, len(dts), "What the analysis found" in dts, len(ftxt.split()), len(txt.split()), len(nums)))
rows.sort(key=lambda r: (-r[3], -r[6], -r[5]))
print("slug | tag | n_dt | has WTAF | first-block words | card words | numeric-unit tokens")
for r in rows:
    print(*r, sep=" | ")
