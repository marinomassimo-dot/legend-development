"""ADV-538 step 1(b)(c) and the ranking: from pool A (exclusion_scan.py output), drop the ten ADV-537 cards and the four ADV-536 cards,
then rank by NUMERIC CLAIMS in the first block (ca-facts: "What the analysis found" + "What would move it forward").
Numeric claim = a digit token that is not part of an identifier (not preceded/followed by a letter, so IT45, Kv7, P7, CoA-Z do not count)
or a spelled number word (two..twenty, hundred, thousand, half, tenfold-style 'fold'). Reported separately for the WTAF paragraph and the whole first block.
usage: rank_pool.py <exclude.json> <cards dir>"""
import re, json, sys
from pathlib import Path
res = json.load(open(sys.argv[1])); cards = Path(sys.argv[2])
B = {"ascorbic_acid", "oxcarbazepine", "squalene", "valproate", "hydroxocobalamin", "nicotinamide_riboside", "taurine", "carbenoxolone", "ifenprodil", "nbqx"}
C = {"carbenoxolone", "nicotinamide_riboside", "hydroxocobalamin", "d_mannose"}
DIG = re.compile(r"(?<![A-Za-z0-9_.\-/])\d+(?:[.,]\d+)?(?![A-Za-z0-9_])")
WORDS = re.compile(r"\b(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|twenty|hundred|thousand|half|third|quarter|fold|once|twice|both)\b", re.I)
def n(text):
    return len(DIG.findall(text)), len(WORDS.findall(text))
rows = []
for slug, title, tier, hits in res:
    if tier != "A" or slug in B or slug in C:
        continue
    h = (cards / (slug + ".html")).read_text()
    facts = re.search(r'<dl class="ca-facts">(.*?)</dl>', h, re.S).group(1)
    parts = re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", facts, re.S)
    wtaf = " ".join(re.sub(r"<[^>]+>", " ", d) for t, d in parts if t == "What the analysis found")
    first = re.sub(r"<[^>]+>", " ", facts)
    det = re.search(r"<details>(.*?)</details>", h, re.S)
    dtxt = re.sub(r"<[^>]+>", " ", det.group(1)) if det else ""
    d1, w1 = n(wtaf); d2, w2 = n(first)
    npm = len(set(re.findall(r"pubmed\.ncbi\.nlm\.nih\.gov/(\d+)", h)))
    nlinks = len(re.findall(r"<a ", det.group(1))) if det else 0
    rows.append((slug, re.search(r'class="ca-tag">(.*?)</span>', h).group(1), d1, w1, d2, w2, d2 + w2, len(wtaf.split()), len(first.split()), len(dtxt.split()), nlinks, npm))
rows.sort(key=lambda r: (-r[6], -r[4], -r[8]))
print("pool after (b),(c):", len(rows))
print("rank | slug | tag | WTAF digits | WTAF words | block digits | block words | block total | WTAF len | first-block len | detail-block words | detail links | PMIDs")
for i, r in enumerate(rows, 1):
    print(i, *r, sep=" | ")
