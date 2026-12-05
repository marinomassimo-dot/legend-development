"""ADV-538 step 6: word counts per card block against the 242-card medians. usage: length_stats.py <cards dir> slug [slug ...]"""
import re, sys, statistics as st
from pathlib import Path
cards = Path(sys.argv[1]); want = sys.argv[2:]
def w(x): return len(re.sub(r"<[^>]+>", " ", x).split())
rows = {}
for h in sorted(cards.glob("*.html")):
    t = h.read_text()
    facts = re.search(r'<dl class="ca-facts">(.*?)</dl>', t, re.S).group(1)
    det = re.search(r"<details>(.*?)</details>", t, re.S)
    wt = re.findall(r"<dt>What the analysis found</dt><dd>(.*?)</dd>", facts, re.S)
    rows[h.stem] = dict(card=w(t), first=w(facts), wtaf=w(wt[0]) if wt else 0, detail=w(det.group(1)) if det else 0)
for k in ("card", "first", "wtaf", "detail"):
    v = [r[k] for r in rows.values()]
    print("median", k, st.median(v), "mean", round(st.mean(v), 1), "max", max(v), "n", len(v))
for s in want:
    print(s, rows[s])
